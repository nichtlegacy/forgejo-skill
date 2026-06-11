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

Body: `CreateOrUpdateSecretOption`

Important truth:

- the field is `data`
- line endings normalize to LF unless you base64-encode first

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
- list jobs: `GET /repos/{owner}/{repo}/actions/runners/jobs`

Org scope mirrors the same pattern under `/orgs/{org}/actions/runners/...`.

## Workflow Dispatch

- dispatch: `POST /repos/{owner}/{repo}/actions/workflows/{workflowfilename}/dispatches`
- body: `DispatchWorkflowOption`

High-signal fields:

- `ref`
- `inputs`
- `return_run_info`

## Runs And Tasks

- list runs: `GET /repos/{owner}/{repo}/actions/runs`
- inspect one run: `GET /repos/{owner}/{repo}/actions/runs/{run_id}`
- list tasks: `GET /repos/{owner}/{repo}/actions/tasks`

## Good Read-First Sequence

1. verify repo or org exists
2. verify you are at repo scope or org scope
3. list the current secret, variable, runner, or run surface
4. only then mutate
