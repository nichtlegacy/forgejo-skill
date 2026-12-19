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

The runner-job search is for runner scheduling/queue state. It is not the
historical job list for a completed workflow run. For run jobs and their logs,
use [Actions Run Diagnostics](actions-diagnostics.md).

Org scope mirrors the same pattern under `/orgs/{org}/actions/runners/...`.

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
