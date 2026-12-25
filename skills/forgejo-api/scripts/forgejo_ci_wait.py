#!/usr/bin/env python3
"""Block until the Forgejo Actions runs for a commit finish, then exit with their result.

Meant to be started as a background command right after a push, so the agent
harness wakes the agent when CI ends instead of the agent guessing or polling.

Exit codes:
  0  every run succeeded (skipped runs count as success)
  1  at least one run failed or was cancelled; failing job logs are printed
  2  timed out while runs were still pending
  3  no run appeared for the commit within --appear-timeout
  4  usage, git, auth or API error
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from forgejo_request import NoRedirect, api_base, host, load_token  # noqa: E402  # pyright: ignore[reportMissingImports]

TERMINAL_OK = {"success", "skipped"}
TERMINAL_BAD = {"failure", "cancelled"}
TERMINAL = TERMINAL_OK | TERMINAL_BAD


ANSI_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
STAMP_RE = re.compile(r"^\d{4}-\d\d-\d\dT[\d:.]+Z ")
ERROR_RE = re.compile(r"(?i)(^::error|\berror\b|\bfailed\b|\bfatal\b|traceback|exit(ed)? (with )?(code|status))")


def clean(line: str) -> str:
    return STAMP_RE.sub("", ANSI_RE.sub("", line)).rstrip()


class ApiError(RuntimeError):
    def __init__(self, message: str, status: int | None = None) -> None:
        super().__init__(message)
        self.status = status


def log(message: str) -> None:
    print(f"[{time.strftime('%H:%M:%S')}] {message}", flush=True)


def git(*args: str) -> str:
    result = subprocess.run(["git", *args], capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def repo_from_remote(remote: str) -> str:
    url = git("remote", "get-url", remote)
    # ssh-alias:owner/repo.git, git@host:owner/repo.git, ssh://git@host[:port]/owner/repo.git, https://host/owner/repo.git
    if "://" in url:
        path = urllib.parse.urlsplit(url).path
    else:
        path = url.split(":", 1)[1] if ":" in url else url
    parts = [p for p in path.strip("/").removesuffix(".git").split("/") if p]
    if len(parts) < 2:
        raise RuntimeError(f"cannot derive owner/repo from remote {remote!r}: {url}")
    expected = os.environ.get("FORGEJO_REMOTE_HOSTS", "").split(",") + [host().split(":")[0]]
    if not any(name.strip() and name.strip() in url for name in expected):
        log(f"warning: remote {url} does not mention {host()}; using {parts[-2]}/{parts[-1]}")
    return f"{parts[-2]}/{parts[-1]}"


class Client:
    def __init__(self, token: str, timeout: float) -> None:
        self.base = api_base()
        self.headers = {"Authorization": f"token {token}", "User-Agent": "forgejo-ci-wait/1.0"}
        self.opener = urllib.request.build_opener(NoRedirect)
        self.timeout = timeout

    def get(self, path: str, raw: bool = False, retries: int = 3):  # noqa: ANN201
        last: Exception | None = None
        for attempt in range(retries):
            request = urllib.request.Request(self.base + path, headers=self.headers)
            try:
                with self.opener.open(request, timeout=self.timeout) as response:
                    body = response.read()
                    return body if raw else json.loads(body)
            except urllib.error.HTTPError as error:
                if error.code < 500:
                    raise ApiError(f"GET {path}: HTTP {error.code} {error.reason}", error.code) from None
                last = error
            except (urllib.error.URLError, TimeoutError, OSError) as error:
                last = error
            time.sleep(2 * (attempt + 1))
        raise ApiError(f"GET {path}: {last}")


def find_runs(client: Client, repo: str, sha: str, run_number: int | None) -> list[dict]:
    query = {"limit": "50"}
    if run_number is not None:
        query["run_number"] = str(run_number)
    else:
        query["head_sha"] = sha
    data = client.get(f"/repos/{repo}/actions/runs?{urllib.parse.urlencode(query)}")
    runs = data.get("workflow_runs") or []
    if sha and run_number is None:
        # Guard against servers that ignore head_sha.
        runs = [r for r in runs if r.get("commit_sha", "").startswith(sha)]
    return runs


def describe(run: dict) -> str:
    return f"{run.get('workflow_id')} #{run.get('index_in_repo')} ({run.get('event')}) {run.get('status')}"


def failing_job_report(client: Client, repo: str, run: dict, log_lines: int, log_dir: Path) -> None:
    try:
        jobs = client.get(f"/repos/{repo}/actions/runs/{run['id']}/jobs")
    except ApiError as error:
        log(f"  cannot list jobs: {error}")
        return
    for job in jobs:
        status = job.get("status")
        print(f"  job {job.get('name')!r} id={job.get('id')} attempt={job.get('attempt')} status={status}", flush=True)
    for job in jobs:
        if job.get("status") not in TERMINAL_BAD:
            continue
        attempt = job.get("attempt") or 1
        try:
            body = client.get(f"/repos/{repo}/actions/jobs/{job['id']}/logs?attempt={attempt}", raw=True)
        except ApiError as error:
            log(f"  cannot fetch log for job {job.get('id')}: {error}")
            continue
        raw_text = body.decode("utf-8", errors="replace")
        path = log_dir / f"{repo.replace('/', '_')}-job{job['id']}-attempt{attempt}.log"
        path.write_text(raw_text, encoding="utf-8")
        lines = [clean(l) for l in raw_text.splitlines()]
        # act/forgejo-runner marks the failing step with "[runner]: exitcode '<n>': failure".
        end = next((i for i, l in enumerate(lines) if "[runner]: exitcode" in l and "failure" in l), len(lines) - 1)
        step = next((l.split("Run ", 1)[1] for l in reversed(lines[: end + 1]) if l.startswith("⭐ Run ")), None)
        errors = list(dict.fromkeys(l for l in lines[: end + 1] if ERROR_RE.search(l)))
        print(f"\n--- job {job.get('name')!r} failed (last started step: {step!r}) (full log: {path}) ---", flush=True)
        if errors:
            print("error lines:", flush=True)
            for line in errors[:15]:
                print(f"  {line[:300]}", flush=True)
        print(f"last {log_lines} lines up to the failure:", flush=True)
        for line in lines[max(0, end + 1 - log_lines): end + 1]:
            print(f"  {line[:300]}", flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repo", help="owner/repo (default: from the git remote)")
    parser.add_argument("--remote", default="origin", help="git remote used to derive --repo (default: origin)")
    target = parser.add_mutually_exclusive_group()
    target.add_argument("--sha", help="commit SHA (default: git rev-parse HEAD)")
    target.add_argument("--run", type=int, help="repository-local run number as shown in the UI")
    parser.add_argument("--timeout", type=int, default=2700, help="give up after this many seconds (default 2700)")
    parser.add_argument("--appear-timeout", type=int, default=180, help="seconds to wait for the first run (default 180)")
    parser.add_argument("--interval", type=int, default=10, help="poll interval in seconds (default 10)")
    parser.add_argument("--log-lines", type=int, default=60, help="log tail lines per failed job (default 60)")
    args = parser.parse_args()

    try:
        repo = args.repo or repo_from_remote(args.remote)
        sha = ""
        if args.run is None:
            sha = args.sha if args.sha and re.fullmatch(r"[0-9a-f]{40}", args.sha) else git("rev-parse", args.sha or "HEAD")
        client = Client(load_token(), timeout=30)
    except RuntimeError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 4

    target_text = f"run #{args.run}" if args.run is not None else f"commit {sha[:10]}"
    log(f"waiting for Forgejo Actions on {repo} {target_text}")
    log_dir = Path(os.environ.get("FORGEJO_CI_LOG_DIR", Path(tempfile.gettempdir()) / "forgejo-ci"))
    log_dir.mkdir(parents=True, exist_ok=True)

    start = time.monotonic()
    seen: dict[int, str | None] = {}
    settled_once = False
    while True:
        try:
            runs = find_runs(client, repo, sha, args.run)
        except ApiError as error:
            print(f"ERROR: {error}", file=sys.stderr)
            return 4
        elapsed = time.monotonic() - start

        for run in runs:
            if seen.get(run["id"]) != run.get("status"):
                seen[run["id"]] = run.get("status")
                log(f"{describe(run)}  {run.get('html_url')}")

        if not runs:
            if elapsed > args.appear_timeout:
                log(f"RESULT: no-runs - nothing appeared for {target_text} within {args.appear_timeout}s "
                    "(not pushed? no workflow for this event/branch/paths? runner offline?)")
                return 3
        elif all(r.get("status") in TERMINAL for r in runs):
            # One extra poll catches a second workflow that starts a bit later.
            if not settled_once and args.run is None:
                settled_once = True
                time.sleep(args.interval)
                continue
            bad = [r for r in runs if r.get("status") in TERMINAL_BAD]
            if not bad:
                log(f"RESULT: success - {len(runs)} run(s) passed in {int(elapsed)}s")
                return 0
            log(f"RESULT: failure - {len(bad)} of {len(runs)} run(s) did not succeed")
            for run in bad:
                print(f"\n=== {describe(run)}  {run.get('html_url')}", flush=True)
                failing_job_report(client, repo, run, args.log_lines, log_dir)
            return 1
        else:
            settled_once = False

        if elapsed > args.timeout:
            pending = ", ".join(describe(r) for r in runs if r.get("status") not in TERMINAL)
            log(f"RESULT: timeout after {args.timeout}s - still pending: {pending}")
            return 2
        time.sleep(args.interval)


if __name__ == "__main__":
    sys.exit(main())
