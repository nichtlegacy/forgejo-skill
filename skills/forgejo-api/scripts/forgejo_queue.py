#!/usr/bin/env python3
"""Show and control the Forgejo Actions queue: list, cancel, rerun, prioritize.

Runs are addressed the way the UI shows them; the internal run_id is resolved:
  77                                   run #77 of --repo (default: git remote)
  owner/repo#77                        run #77 of another repository
  https://host/owner/repo/actions/runs/77[/jobs/...]

Forgejo hands out waiting jobs by priority, then by the time they were queued,
across all repositories. The API can neither read nor set the priority; only the
"Prioritize run" button in the web UI can. `prioritize` therefore moves the runs
in front of the target to the back of the queue (cancel, then rerun). It is a
preview unless --apply is given.

Exit codes:
  0  done, or nothing to do
  1  the requested change was not possible or only partly applied
  4  usage, git, auth or API error
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from forgejo_ci_wait import TERMINAL, ApiError, Client, repo_from_remote  # noqa: E402  # pyright: ignore[reportMissingImports]
from forgejo_request import load_token, web_url  # noqa: E402  # pyright: ignore[reportMissingImports]

RUN_URL_RE = re.compile(r"/([^/]+/[^/]+)/actions/runs/(\d+)(?:/|$)")
REPO_RE = re.compile(r"[\w.-]+/[\w.-]+")


class QueueClient(Client):
    def __init__(self, token: str, timeout: float) -> None:
        super().__init__(token, timeout)
        self.headers["User-Agent"] = "forgejo-queue/1.0"

    def post(self, path: str) -> None:
        """POST once. A lost response must not trigger a second rerun."""
        request = urllib.request.Request(self.base + path, data=b"", headers=self.headers, method="POST")
        try:
            with self.opener.open(request, timeout=self.timeout) as response:
                response.read()
        except urllib.error.HTTPError as error:
            try:
                detail = json.loads(error.read()).get("message") or error.reason
            except (ValueError, AttributeError):
                detail = error.reason
            raise ApiError(f"POST {path}: HTTP {error.code} {detail}", error.code) from None
        except OSError as error:
            raise ApiError(f"POST {path}: {error}") from None


def parse_target(text: str, default_repo) -> tuple[str, int]:  # noqa: ANN001
    if text.startswith(("http://", "https://")):
        if not text.startswith(web_url() + "/"):
            raise RuntimeError(f"{text} is not on {web_url()}")
        match = RUN_URL_RE.search(urllib.parse.urlsplit(text).path)
        if match:
            return match.group(1), int(match.group(2))
    else:
        repo, separator, number = text.rpartition("#")
        if number.isdigit() and (not repo or REPO_RE.fullmatch(repo)):
            return repo or default_repo(), int(number)
    raise RuntimeError(f"cannot read run {text!r}; use 77, owner/repo#77 or the run URL")


def resolve_run(client: QueueClient, repo: str, number: int) -> dict:
    data = client.get(f"/repos/{repo}/actions/runs?run_number={number}&limit=50")
    # Filter again in case the server ignores run_number.
    runs = [r for r in data.get("workflow_runs") or [] if r.get("index_in_repo") == number]
    if len(runs) != 1:
        raise RuntimeError(f"run {repo}#{number} not found")
    return runs[0] | {"repo": repo}


def get_run(client: QueueClient, repo: str, run_id: int) -> dict:
    return client.get(f"/repos/{repo}/actions/runs/{run_id}") | {"repo": repo}


def first_readable(client: QueueClient, paths: list[str]) -> tuple[str, list[dict]]:
    """Return the first endpoint this token may read. An empty list is sent as null."""
    denied: ApiError | None = None
    for path in paths:
        try:
            return path, client.get(path) or []
        except ApiError as error:
            if error.status not in {401, 403, 404}:
                raise
            denied = error
    raise denied or ApiError("no endpoint to read")


def parse_time(stamp: str) -> datetime:
    return datetime.fromisoformat(stamp.replace("Z", "+00:00"))  # Python < 3.11 rejects "Z"


def queued_at(run: dict, job: dict) -> str:
    # The job's own queue time is not in the API. A rerun, or a job released by its
    # `needs`, entered the queue after the run was created, so `updated` is closer.
    late = (job.get("attempt") or 1) > 1 or job.get("needs")
    return run["updated"] if late else run["created"]


def load_queue(client: QueueClient, repo: str | None) -> dict:
    if repo:
        job_paths = [f"/repos/{repo}/actions/runners/jobs"]
        runner_paths = [f"/repos/{repo}/actions/runners?visible=true&limit=50"]
    else:
        job_paths = ["/admin/actions/runners/jobs", "/admin/runners/jobs", "/user/actions/runners/jobs"]
        runner_paths = ["/admin/actions/runners?limit=50"]
    source, jobs = first_readable(client, job_paths)
    try:
        runners = first_readable(client, runner_paths)[1]
    except ApiError:
        runners = None  # Needs more rights than reading jobs; the queue is still useful.

    keys: dict[int, str] = {}
    for job in jobs:
        match = RUN_URL_RE.search(urllib.parse.urlsplit(job["html_url"]).path)
        if not match:
            raise ApiError(f"unexpected job URL {job['html_url']}")
        job["repo"], job["run_number"] = match.group(1), int(match.group(2))
        keys[job["run_id"]] = job["repo"]
    with ThreadPoolExecutor(max_workers=8) as pool:
        runs = dict(zip(keys, pool.map(lambda item: get_run(client, item[1], item[0]), keys.items())))

    for job in jobs:
        job["queued_at"] = queued_at(runs[job["run_id"]], job)
    jobs.sort(key=lambda j: (parse_time(j["queued_at"]), j["id"]))
    scope = repo or ("instance" if source.startswith("/admin") else "own repositories")
    return {"scope": scope, "jobs": jobs, "runs": runs, "runners": runners}


def fitting_runners(job: dict, runners: list[dict]) -> set[int]:
    wanted = set(job.get("runs_on") or [])
    return {r["id"] for r in runners if wanted <= set(r.get("labels") or [])}


def compete(a: dict, b: dict, runners: list[dict] | None) -> bool:
    """Whether some runner could take either job."""
    if runners:
        return bool(fitting_runners(a, runners) & fitting_runners(b, runners))
    return bool(set(a.get("runs_on") or []) & set(b.get("runs_on") or []))


def age(stamp: str | None) -> str:
    if not stamp:
        return "?"
    minutes = int((datetime.now(timezone.utc) - parse_time(stamp)).total_seconds() // 60)
    return f"{minutes} min" if minutes < 120 else f"{minutes // 60} h" if minutes < 2880 else f"{minutes // 1440} d"


def describe(run: dict) -> str:
    user = (run.get("trigger_user") or {}).get("login") or "?"
    title = (run.get("title") or "").splitlines()[:1]
    return (f"{run['repo']}#{run['index_in_repo']} {run['workflow_id']} "
            f"({run.get('trigger_event') or run.get('event')} {run.get('prettyref')}, by {user}) "
            f"{(title or [''])[0][:70]!r}")


def print_queue(queue: dict) -> None:
    jobs, runs, runners = queue["jobs"], queue["runs"], queue["runners"]
    running = [j for j in jobs if j["status"] == "running"]
    waiting = [j for j in jobs if j["status"] != "running"]
    print(f"scope: {queue['scope']} - {len(running)} running, {len(waiting)} waiting job(s)")
    if runners is not None:
        for runner in runners:
            print(f"runner {runner['name']!r}: {runner['status']}, labels {', '.join(runner.get('labels') or [])}")
    for job in running:
        run = runs[job["run_id"]]
        print(f"\nRUN  {describe(run)}\n     job {job['name']!r} on {', '.join(job.get('runs_on') or [])}, "
              f"run started {age(run.get('started'))} ago")
    for position, job in enumerate(waiting, 1):
        print(f"\n{position:>3}. {describe(runs[job['run_id']])}\n     job {job['name']!r} "
              f"on {', '.join(job.get('runs_on') or [])}, queued {age(job['queued_at'])} ago")
        if runners is not None:
            online = [r for r in runners if r["status"] != "offline"]
            if not fitting_runners(job, online):
                print("     ! no online runner has these labels")
    if waiting:
        print("\nOrder is approximate: runs prioritized in the web UI go first, and the API does not show them.\n"
              "Jobs still blocked by `needs` are not listed.")


def cancel(client: QueueClient, run: dict) -> dict:
    client.post(f"/repos/{run['repo']}/actions/runs/{run['id']}/cancel")
    for _ in range(10):
        run = get_run(client, run["repo"], run["id"])
        if run["status"] in TERMINAL:
            return run
        time.sleep(1)
    raise ApiError(f"{run['repo']}#{run['index_in_repo']} is still {run['status']} after cancel")


def rerun(client: QueueClient, run: dict) -> None:
    client.post(f"/repos/{run['repo']}/actions/runs/{run['id']}/rerun")


def command_cancel(client: QueueClient, targets: list[dict], dry_run: bool) -> int:
    code = 0
    for run in targets:
        if run["status"] in TERMINAL:
            print(f"unchanged, already {run['status']}: {describe(run)}")
        elif dry_run:
            print(f"would cancel ({run['status']}): {describe(run)}")
        else:
            try:
                status = cancel(client, run)["status"]
            except ApiError as error:
                print(f"FAILED: {describe(run)}: {error}")
                code = 1
                continue
            print(f"{status}: {describe(run)}")
            if status != "cancelled":
                code = 1  # It finished by itself first.
    return code


def command_rerun(client: QueueClient, targets: list[dict], dry_run: bool) -> int:
    code = 0
    for run in targets:
        if run["status"] not in TERMINAL:
            print(f"FAILED: still {run['status']}, cannot rerun: {describe(run)}")
            code = 1
        elif dry_run:
            print(f"would rerun ({run['status']}): {describe(run)}")
        else:
            try:
                rerun(client, run)
            except ApiError as error:
                print(f"FAILED: {describe(run)}: {error}")
                code = 1
                continue
            print(f"requeued: {describe(run)}\n  {run['html_url']}")
    return code


def started(client: QueueClient, run: dict) -> bool:
    """Whether any job already ran, so that a rerun would repeat work."""
    jobs = client.get(f"/repos/{run['repo']}/actions/runs/{run['id']}/jobs") or []
    return (run.get("started") is not None or run["status"] == "running"
            or any(j["status"] not in {"waiting", "blocked"} for j in jobs))


def plan(client: QueueClient, target: dict, queue: dict) -> tuple[list[dict], list[dict]]:
    """Runs in front of the target: (only queued, already started)."""
    mine = [i for i, j in enumerate(queue["jobs"]) if j["run_id"] == target["id"] and j["status"] == "waiting"]
    own = [queue["jobs"][i] for i in mine]
    ahead: dict[int, dict] = {}
    for index, job in enumerate(queue["jobs"]):
        if job["run_id"] == target["id"] or (job["status"] == "waiting" and index > mine[0]):
            continue
        if any(compete(job, other, queue["runners"]) for other in own):
            ahead[job["run_id"]] = queue["runs"][job["run_id"]]
    queued: list[dict] = []
    busy: list[dict] = []
    for run in ahead.values():
        (busy if started(client, run) else queued).append(run)
    return queued, busy


def command_prioritize(client: QueueClient, target: dict, apply: bool, include_running: bool) -> int:
    print(f"target: {describe(target)}, {target['status']}")
    if target["status"] in TERMINAL:
        print("It is finished, not queued. Use `rerun` to queue it again.")
        return 1
    queue = load_queue(client, None)
    if not any(j["run_id"] == target["id"] and j["status"] == "waiting" for j in queue["jobs"]):
        print("It has no job waiting for a runner (already running, or blocked by `needs` or an approval).")
        return 0 if target["status"] == "running" else 1

    ui = f"{web_url()}/{target['repo']}/actions"
    print(f"Better, if someone can click: open {ui}, menu of run #{target['index_in_repo']}, "
          "'Prioritize run'. It cancels nothing.")
    if queue["scope"] != "instance":
        print("note: this token only sees your own repositories; other jobs may be in front.")
    queued, busy = plan(client, target, queue)
    move = queued + (busy if include_running else [])  # Running last, so a freed runner reaches the target.
    for run in queued:
        print(f"  move to the back: {describe(run)}")
    for run in busy:
        action = "ABORT and restart from zero" if include_running else "keep, already started"
        print(f"  {action}: {describe(run)}")
    if not move:
        print("Nothing to move: no queued run is in front of it.")
        return 0
    if not apply:
        print(f"PREVIEW: {len(move)} run(s) would be cancelled and requeued behind everything now waiting. "
              "Add --apply to do it.")
        return 0

    failed = 0
    for run in move:
        current = get_run(client, run["repo"], run["id"])
        if current["status"] in TERMINAL or (not include_running and started(client, current)):
            print(f"skipped, changed to {current['status']} meanwhile: {describe(run)}")
            continue
        requeued = False
        try:
            stopped = cancel(client, current)
            if stopped["status"] != "cancelled":
                print(f"skipped, finished as {stopped['status']} meanwhile: {describe(run)}")
                requeued = True
                continue
            rerun(client, stopped)
            requeued = True
            print(f"moved to the back: {describe(run)}")
        except ApiError as error:
            print(f"FAILED: {error}")
            failed += 1
        finally:
            if not requeued:
                print(f"CHECK: {describe(run)} may be cancelled but not requeued. If so, run:\n"
                      f"  forgejo_queue.py rerun '{run['repo']}#{run['index_in_repo']}'", flush=True)

    after = load_queue(client, None)
    left = [j for j in after["jobs"] if j["status"] == "waiting"]
    position = next((i for i, j in enumerate(left, 1) if j["run_id"] == target["id"]), None)
    if position:
        print(f"RESULT: {target['repo']}#{target['index_in_repo']} is at position {position} of {len(left)} waiting job(s)")
    else:
        print(f"RESULT: {target['repo']}#{target['index_in_repo']} is "
              f"{get_run(client, target['repo'], target['id'])['status']}, no longer waiting")
    return 1 if failed else 0


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = result.add_subparsers(dest="command", required=True)

    listing = commands.add_parser("list", help="running and waiting jobs, by default of every readable repository")
    listing.add_argument("--repo", help="only this owner/repo")
    listing.add_argument("--json", action="store_true", help="machine-readable output")

    for name, text in (("cancel", "cancel waiting or running runs"), ("rerun", "queue finished runs again")):
        command = commands.add_parser(name, help=text)
        command.add_argument("runs", nargs="+", metavar="RUN")
        command.add_argument("--repo", help="owner/repo for bare run numbers (default: from the git remote)")
        command.add_argument("--dry-run", action="store_true", help="only show what would happen")

    prioritize = commands.add_parser("prioritize", help="move the runs in front of RUN to the back (preview by default)")
    prioritize.add_argument("run", metavar="RUN")
    prioritize.add_argument("--repo", help="owner/repo for a bare run number (default: from the git remote)")
    prioritize.add_argument("--apply", action="store_true", help="really cancel and requeue the listed runs")
    prioritize.add_argument("--include-running", action="store_true",
                            help="also abort started runs; their progress and artifacts are lost")
    return result


def main() -> int:
    args = parser().parse_args()
    try:
        if args.repo and not REPO_RE.fullmatch(args.repo):
            raise RuntimeError(f"--repo must be owner/repo, got {args.repo!r}")
        client = QueueClient(load_token(), timeout=30)
        if args.command == "list":
            queue = load_queue(client, args.repo)
            if args.json:
                for run in queue["runs"].values():
                    run.pop("event_payload", None)
                    run.pop("repository", None)
                print(json.dumps(queue, indent=2, ensure_ascii=False))
            else:
                print_queue(queue)
            return 0

        names = args.runs if args.command != "prioritize" else [args.run]
        parsed = dict.fromkeys(parse_target(n, lambda: args.repo or repo_from_remote("origin")) for n in names)
        # Resolve everything first, so a typo stops the command before the first change.
        targets = [resolve_run(client, repo, number) for repo, number in parsed]
        if args.command == "cancel":
            return command_cancel(client, targets, args.dry_run)
        if args.command == "rerun":
            return command_rerun(client, targets, args.dry_run)
        return command_prioritize(client, targets[0], args.apply, args.include_running)
    except RuntimeError as error:  # includes ApiError
        print(f"ERROR: {error}", file=sys.stderr)
        return 4


if __name__ == "__main__":
    sys.exit(main())
