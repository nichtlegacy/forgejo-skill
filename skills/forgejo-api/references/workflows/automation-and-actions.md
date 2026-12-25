# Automation And Actions Workflows

Use this for repo or org automation state.

## Actions Secrets

Repo scope:

- list: `GET /repos/{owner}/{repo}/actions/secrets`
- create or update: `PUT /repos/{owner}/{repo}/actions/secrets/{secretname}`
- delete: `DELETE /repos/{owner}/{repo}/actions/secrets/{secretname}`

Org scope:

- list: `GET /orgs/{org}/actions/secrets`
- create or update: `PUT /orgs/{org}/actions/secrets/{secretname}`
- delete: `DELETE /orgs/{org}/actions/secrets/{secretname}`

User scope (applies to every repo of the user, a repo secret with the same name wins):

- list: `GET /user/actions/secrets`
- create or update: `PUT /user/actions/secrets/{secretname}`
- delete: `DELETE /user/actions/secrets/{secretname}`

Body: `CreateOrUpdateSecretOption`

Important truth:

- the field is `data`
- line endings normalize to LF unless you base64-encode first
- values are write-only; the list shows names and `created_at` only
- send the body from a file or memory, never as a command argument (see the recipe)
- `REGISTRY_TOKEN` for image pushes: `scripts/forgejo_registry_token.py set` (dedicated `write:package` token, idempotent, `--rotate`, `audit`)

## Access Tokens

- list: `GET /users/{username}/tokens` works with token auth
- create (`POST`) and delete (`DELETE /users/{username}/tokens/{id}`) need basic auth with the password and return `401 auth method not allowed` with a PAT
- create without a password: Forgejo admin CLI on the server (`FORGEJO_ADMIN_CMD`), wrapped by `scripts/forgejo_registry_token.py`
- revoke: only in the UI under `/user/settings/applications`

## Actions Variables

Repo scope:

- list: `GET /repos/{owner}/{repo}/actions/variables`
- get one: `GET /repos/{owner}/{repo}/actions/variables/{variablename}`
- create: `POST /repos/{owner}/{repo}/actions/variables/{variablename}`
- update: `PUT /repos/{owner}/{repo}/actions/variables/{variablename}`
- delete: `DELETE /repos/{owner}/{repo}/actions/variables/{variablename}`

Org scope mirrors the same pattern under `/orgs/{org}/actions/variables/...`.

Body:

- create: `CreateVariableOption`
- update: `UpdateVariableOption`

## Runners

Repo scope:

- list runners: `GET /repos/{owner}/{repo}/actions/runners`
- register runner: `POST /repos/{owner}/{repo}/actions/runners`
- registration token: `GET /repos/{owner}/{repo}/actions/runners/registration-token`
- search runner jobs: `GET /repos/{owner}/{repo}/actions/runners/jobs`

The runner-job search returns the waiting and running jobs, so it is the queue
(see [Queue Control](#queue-control)). It is not the historical job list for a
completed workflow run. For run jobs and their logs, use [Actions Run Diagnostics](actions-diagnostics.md).

Org scope mirrors the same pattern under `/orgs/{org}/actions/runners/...`.

## Queue Control

Use `scripts/forgejo_queue.py`. A run is given as the UI shows it: `77` (repository from the git remote or `--repo`), `owner/repo#77`, or the run URL.

```bash
python3 scripts/forgejo_queue.py list                       # whole instance with an admin token, else own repositories
python3 scripts/forgejo_queue.py list --repo owner/repo     # --json for machine-readable output
python3 scripts/forgejo_queue.py cancel 77 --dry-run        # without --dry-run it cancels
python3 scripts/forgejo_queue.py rerun owner/repo#77
python3 scripts/forgejo_queue.py prioritize owner/repo#77   # preview; --apply changes the queue
```

Exit codes: `0` done or nothing to do, `1` not possible or only partly applied, `4` usage, auth or API error.

How the order works (checked in the Forgejo 17.0.5 source):

- A runner takes the first waiting job that matches its labels, ordered by run priority, then by queue time. This order is global, not per repository.
- The only way to raise a priority is the "Prioritize run" button in the run's menu on the repository's Actions page. It puts the run in front of every other one and cancels nothing. It needs a browser session: there is no API route, a PAT does not work, and the API does not show the priority. Offer this button to the user first.
- A rerun keeps the run number, enters the queue at the back, and resets the priority.

`prioritize --apply` uses that last point: it cancels the queued runs in front of the target and reruns each one immediately, so they line up again behind everything waiting. Consequences:

- Runs that already started stay untouched. `--include-running` aborts them too; they restart from zero and lose their artifacts.
- Displaced runs also end up behind runs that were queued after the target.
- Each displaced run is `cancelled` for a moment. This can send notifications, and a `forgejo_ci_wait.py` watching it can exit with `1`.
- If a rerun fails after its cancel, the output says `CHECK` and gives the command to queue it again. Do not leave such a run cancelled.

The queue is shared with other people and agents. Cancel, rerun or displace only runs the user named or that you started yourself. Otherwise show the preview and ask.

Raw routes:

- queue: `GET /repos/{owner}/{repo}/actions/runners/jobs`, also under `/orgs/{org}`, `/user` and `/admin`; no jobs is `null`, jobs blocked by `needs` are missing
- cancel: `POST /repos/{owner}/{repo}/actions/runs/{run_id}/cancel`; a finished run stays unchanged and also returns `204`
- rerun a run: `POST /repos/{owner}/{repo}/actions/runs/{run_id}/rerun`; `400` while it is still active or when its workflow is disabled
- rerun one job and its dependents: `POST /repos/{owner}/{repo}/actions/jobs/{job_id}/rerun`
- delete a finished run with its logs and artifacts: `DELETE /repos/{owner}/{repo}/actions/runs/{run_id}`; not reversible

If the queue is often too long, change the workflow or the runners instead of reordering: `concurrency` with `cancel-in-progress: true` drops outdated runs of the same group (already the default for `push` and pull request updates on the same branch), a dedicated runner label keeps urgent jobs away from slow ones, and more runner capacity shortens the wait.

## Workflow Dispatch

- dispatch: `POST /repos/{owner}/{repo}/actions/workflows/{workflowfilename}/dispatches`
- body: `DispatchWorkflowOption`

High-signal fields:

- `ref`
- `inputs`
- `return_run_info`

## Runs, Jobs, And Tasks

- list runs: `GET /repos/{owner}/{repo}/actions/runs`
- inspect one run: `GET /repos/{owner}/{repo}/actions/runs/{run_id}`
- list jobs in a run: `GET /repos/{owner}/{repo}/actions/runs/{run_id}/jobs`
- download one job attempt: `GET /repos/{owner}/{repo}/actions/jobs/{job_id}/logs?attempt={attempt}`
- download all run logs: `GET /repos/{owner}/{repo}/actions/runs/{run_id}/logs`
- list tasks: `GET /repos/{owner}/{repo}/actions/tasks`

Use [Actions Run Diagnostics](actions-diagnostics.md) for the required
`run_number` -> `run_id` -> `job_id` -> `attempt` resolution and failure triage.

## Good Read-First Sequence

1. verify repo or org exists
2. verify you are at repo scope or org scope
3. list the current secret, variable, runner, or run surface
4. only then mutate
