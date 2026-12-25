# Actions Run Diagnostics

Use this when a user gives an Actions page, a failed workflow, a job, an attempt, or a log and you need to find the exact API object and failure.

To wait for a fresh run after a push, use `scripts/forgejo_ci_wait.py` (see `SKILL.md`) instead of this manual sequence.

The current target snapshot is Forgejo `17.0.3+gitea-1.22.0`. Refresh the snapshot before relying on these routes against another Forgejo version.

## UI identifiers versus API identifiers

The browser URL and the REST API do not use the same identifiers:

| UI or API value | Meaning | Where to get it |
| --- | --- | --- |
| `3` in `/actions/runs/3` | Repository-local run number (`index_in_repo`) shown in the UI | `GET /repos/{owner}/{repo}/actions/runs` or its `run_number` filter |
| `run_id` | Internal numeric ID required by run detail, jobs, logs, artifacts, and cancel routes | `ActionRun.id` from the run list |
| `0` in `/jobs/0` | UI job position, not an API job ID | Select a job from `GET .../actions/runs/{run_id}/jobs` |
| `job_id` | Internal job ID required by the per-job log route | `ActionRunJob.id` |
| `attempt=1` | The job attempt whose log should be returned | `ActionRunJob.attempt` and the UI URL |
| `task_id` | Actions task/runner bookkeeping ID; not a `run_id` or `job_id` | `ActionRunJob.task_id` or `ActionTask.id` |

Therefore this UI URL:

```text
https://git.example.com/owner/repo/actions/runs/3/jobs/0/attempt/1
```

must be resolved in this order:

```text
run_number=3 -> ActionRun.id -> ActionRunJob.id -> attempt=1
```

Calling `GET /repos/owner/repo/actions/runs/3` directly can return `404`: `3` is the UI's repository-local number, not necessarily the REST `run_id`.

## Route map

| Need | Method and route | Response |
| --- | --- | --- |
| List or filter runs | `GET /repos/{owner}/{repo}/actions/runs` | object with `workflow_runs` and `total_count` |
| Inspect run metadata | `GET /repos/{owner}/{repo}/actions/runs/{run_id}` | `ActionRun` |
| List jobs in one run | `GET /repos/{owner}/{repo}/actions/runs/{run_id}/jobs` | array of `ActionRunJob`, without `steps` |
| Inspect one job with its steps | `GET /repos/{owner}/{repo}/actions/jobs/{job_id}` | `ActionRunJob` with `steps` |
| Download one job's plaintext log | `GET /repos/{owner}/{repo}/actions/jobs/{job_id}/logs?attempt={attempt}` | plaintext; `200` or `206` |
| Download one step's log | `GET /repos/{owner}/{repo}/actions/jobs/{job_id}/logs?step={number}` | plaintext of that step |
| Download every job log in a run | `GET /repos/{owner}/{repo}/actions/runs/{run_id}/logs` | ZIP of plaintext logs |
| List task summaries | `GET /repos/{owner}/{repo}/actions/tasks` | object with `workflow_runs` and `total_count` |

`GET /repos/{owner}/{repo}/actions/runners/jobs` is the live queue of waiting and running jobs, not the historical job list for a completed run. Do not use it to diagnose a failed run. To see why a run does not start, use `scripts/forgejo_queue.py list` ([Queue Control](automation-and-actions.md#queue-control)).

Step names, status and times are in `steps` of the single-job route; a job no
runner has picked up yet has no `steps`. Command output, error text, and the
final exit code are only in the plaintext job log.

## Read-only investigation

Use the authenticated helper so the PAT stays out of command arguments and shell history:

```bash
owner=owner
repo=repo
ui_run_number=3
workflow_id=ci.yml

python3 scripts/forgejo_request.py GET \
  "/repos/${owner}/${repo}/actions/runs?run_number=${ui_run_number}&workflow_id=${workflow_id}&limit=50"
```

The run list is the source of truth for the internal ID. If more than one workflow or result matches the UI number, inspect `workflow_id`, `commit_sha`, `status`, `created`, `started`, and `stopped` before choosing one. A deterministic selector for a single workflow is:

```bash
run_id="$(
  python3 scripts/forgejo_request.py GET \
    "/repos/${owner}/${repo}/actions/runs?run_number=${ui_run_number}&workflow_id=${workflow_id}&limit=50" |
  python3 -c '
import json
import sys

runs = json.load(sys.stdin).get("workflow_runs", [])
if len(runs) != 1:
    raise SystemExit(f"expected exactly one run, got {len(runs)}")
print(runs[0]["id"])
')"
```

Then inspect the selected run:

```bash
python3 scripts/forgejo_request.py GET \
  "/repos/${owner}/${repo}/actions/runs/${run_id}"
```

Do not silently choose the first result when the list contains multiple workflows or retries. Keep the selected `run_id` and the selection fields in the diagnostic output.

## Inspect jobs and attempts

List the jobs belonging to the selected run and retain `id`, `name`, `status`, `attempt`, `needs`, `runs_on`, and `task_id`:

```bash
python3 scripts/forgejo_request.py GET \
  "/repos/${owner}/${repo}/actions/runs/${run_id}/jobs" |
python3 -c '
import json
import sys

for job in json.load(sys.stdin):
    print({key: job.get(key) for key in (
        "id", "name", "status", "attempt", "needs", "runs_on", "task_id"
    )})
'
```

The job list is where the UI's job position is translated into `job_id`. A typical response contains one entry per job, for example `validate` and `publish`; a skipped job can still be present because another job failed and its `needs` was not satisfied.

For a single job attempt, download the plaintext log. `--output` is important: it preserves response bytes exactly and avoids adding a newline to binary responses.

```bash
job_id=453
# Replace this example with the `ActionRunJob.id` for the selected UI job.
attempt=1
log_file="${repo}-${job_id}-attempt-${attempt}.log"

python3 scripts/forgejo_request.py GET \
  "/repos/${owner}/${repo}/actions/jobs/${job_id}/logs?attempt=${attempt}" \
  --output "${log_file}"
```

`206 Partial Content` is a valid log response from this endpoint. A `404` usually means the `job_id` came from the UI position or the attempt does not exist; re-read the run's job list and use its `id`/`attempt` fields.

## Find the actual error

Run status alone only says that the workflow result failed. Job status identifies the failing or skipped job, and its `steps` identify the failing step:

```bash
python3 scripts/forgejo_request.py GET "/repos/${owner}/${repo}/actions/jobs/${job_id}" |
python3 -c '
import json
import sys

for step in json.load(sys.stdin).get("steps") or []:
    print(step["number"], step["status"], step["name"])
'
```

Pass the step's `number` as `?step=` to the log route to read only that step. The reason itself is in the plaintext log:

```bash
rg -n -i \
  'error|failed|failure|fatal|traceback|exit code|permission denied|not found' \
  "${log_file}"

tail -n 80 "${log_file}"
```

For a complete run, download the ZIP and inspect all jobs:

```bash
zip_file="run-${run_id}-logs.zip"
log_dir="run-${run_id}-logs"

python3 scripts/forgejo_request.py GET \
  "/repos/${owner}/${repo}/actions/runs/${run_id}/logs" \
  --output "${zip_file}"
unzip -l "${zip_file}"
unzip -q "${zip_file}" -d "${log_dir}"
rg -n -i 'error|failed|failure|fatal|traceback|exit code' "${log_dir}"
```

Observed ZIP names follow the useful pattern `<job-name>-<job-id>-attempt-<n>.log`, but use the archive listing rather than constructing names by assumption.

## Triage order

1. Compare `ActionRun.status` with each `ActionRunJob.status`.
2. If a job is `skipped`, inspect its `needs` before calling it the root cause.
3. If `attempt` is greater than one, fetch the requested attempt explicitly; the latest attempt is not always the failed one shown in an older UI link.
4. Search the failing job's plaintext log for the first actionable error and the final exit code.
5. Use `head_sha`, `prettyref`, `event`, `trigger_event`, and `event_payload` from the run to verify that the failure belongs to the expected commit and trigger.
6. Use `GET /repos/{owner}/{repo}/actions/tasks` only for task/run overview; do not substitute `ActionTask.id` for `ActionRun.id`.

## Common API failures

- `GET .../actions/runs/{ui-number}` returns `404`: resolve `ActionRun.id` from the run list first.
- `GET .../actions/runs/{run_id}/jobs` returns `404`: check owner/repo visibility and that the ID is a run ID, not a task ID.
- Job logs return `404`: check `ActionRunJob.id` and `attempt`.
- Run logs return `403`: the token can see the repository but lacks permission for Action logs.
- A successful run with a failed-looking log line may contain a handled command or retry; use the job/run status and final exit code as the result, not the first matching word alone.
