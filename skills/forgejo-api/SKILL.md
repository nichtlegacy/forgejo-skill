---
name: forgejo-api
description: Use after every git push to a Forgejo instance to wait for and check the Forgejo Actions CI result, to inspect or control the Actions queue (list, cancel, rerun, prioritize runs), and whenever work needs the Forgejo REST API, especially to inspect endpoints from a local Swagger snapshot, map tasks to the right repo, org, user, admin, actions, issue, or package endpoints, and build or validate curl and JSON payloads.
---

# Forgejo API

This skill combines an optional Forgejo MCP server with a local, searchable Forgejo API mirror and deterministic helpers.

Use it when a request is about:

- finding the right Forgejo REST endpoint
- generating or checking `curl` requests
- repo, org, user, admin, Actions, issue, or package automation
- understanding auth, pagination, or request body schemas
- refreshing the local mirror from the live Forgejo instance

Do not use this skill for SSH key, Git remote, or host bootstrap work unless the task is mainly API driven.

## Configuration

The helpers read the instance from `FORGEJO_URL` (for example `https://git.example.com`) and the personal access token from `FORGEJO_PAT`. Both can come from the environment or from the user-level file `~/.config/forgejo-api/.env` (owned by the user, mode `600`). On macOS the token can also live in the Keychain under service `forgejo-api` with the instance host as account; `scripts/store_forgejo_token.sh` stores it there. `scripts/store_forgejo_env.sh` writes the env file without echoing the token.

## After a push: wait for CI

A push to Forgejo is not finished until its Forgejo Actions runs are. Do not report "CI is running", end the turn, or claim success before the result is known. Do not poll `list_workflow_runs` in a loop or `sleep` between checks: start one blocking waiter that exits when CI ends.

```bash
# from the repository, right after `git push`
python3 <skill-dir>/scripts/forgejo_ci_wait.py
```

It derives `owner/repo` from `origin` and the commit from `HEAD`, waits for every workflow run of that commit, and prints one line per status change. Options: `--sha <sha>`, `--run <ui run number>`, `--repo owner/repo`, `--timeout <s>` (default 2700), `--appear-timeout <s>` (default 180).

How to run it so you are woken when it ends:

- Claude Code: Bash with `run_in_background: true` (timeout above the expected CI time). In T3 Code also call `t3_background_wait` with the task ID, then end the turn; the harness re-invokes you on exit. Keep working on other things meanwhile if there are any.
- Codex: run it in the foreground with a command timeout above the expected CI time (for example `timeout_ms` 2 700 000).

| Exit | Meaning | Next step |
| --- | --- | --- |
| 0 | every run succeeded | report success with the run URL |
| 1 | a run failed or was cancelled | the output already contains the failing jobs, error lines and the log tail up to the failure; the full log is saved under `/tmp/forgejo-ci/`. Fix, push, wait again |
| 2 | timeout, runs still pending | report which runs are pending and their URLs; if they never started, run `forgejo_queue.py list` |
| 3 | no run appeared for the commit | check that the commit was pushed and that a workflow matches the event, branch and paths |
| 4 | git, auth or API error | read the message; fall back to the diagnostics playbook |

For an older or user-linked run, follow [references/workflows/actions-diagnostics.md](references/workflows/actions-diagnostics.md).

## Inspect and control the Actions queue

`python3 <skill-dir>/scripts/forgejo_queue.py list` shows running and waiting jobs of all readable repositories; `cancel <run>`, `rerun <run>` and `prioritize <run>` change the queue. Only cancel, rerun or displace runs the user named or that you started yourself; for anything else show the preview and ask. Details: [Queue control](references/workflows/automation-and-actions.md#queue-control).

## Registry token for CI image pushes

`REGISTRY_TOKEN` (repo secret for image pushes from Actions) is always set with `python3 <skill-dir>/scripts/forgejo_registry_token.py set [owner/repo]`. It generates a dedicated `write:package` token, verifies it and writes the secret without showing the value. It is idempotent and supports `--rotate`, `--from-file`, `create` (pull token) and `audit`. Never copy the agent's own PAT into a secret. Details and fallbacks: [references/workflows/registry-token.md](references/workflows/registry-token.md).

## Workflow

1. If a `forgejo` MCP server is exposed, prefer it for supported read operations. Read [references/mcp.md](references/mcp.md) for routing, the enabled tools, safety boundaries, and fallback rules. Do not call its launcher or raw MCP protocol to bypass the client allowlist.
2. For writes, unsupported reads, or an unavailable MCP, use `scripts/forgejo_request.py`. It reads the PAT from `FORGEJO_PAT`, then macOS Keychain, then the env file. If a non-interactive agent process cannot access the Keychain, use `scripts/store_forgejo_env.sh --from-keychain` in an interactive Terminal; it copies the PAT directly into the user-level `~/.config/forgejo-api/.env` with mode `600` without displaying it. Alternatively, the script accepts a hidden manual prompt. Never put the PAT in a repository `.env`, command arguments, chat, or logs.
3. Start with [references/overview.md](references/overview.md) when the task needs endpoint discovery, exact schemas, or a fallback from MCP.
4. Read the smallest matching reference:
   - intent routing and next file to open: [references/task-router.md](references/task-router.md)
   - scope confusion between user, org, repo, team, and admin: [references/scope-matrix.md](references/scope-matrix.md)
   - auth, pagination, `curl` shapes: [references/http-patterns.md](references/http-patterns.md)
   - status codes and likely causes: [references/failure-modes.md](references/failure-modes.md)
   - compact workflow playbooks: `references/workflows/*.md`
   - Actions runs, jobs, attempts, and logs: [references/workflows/actions-diagnostics.md](references/workflows/actions-diagnostics.md); to wait for a run use `scripts/forgejo_ci_wait.py`
   - example requests: [references/recipes.md](references/recipes.md)
   - exact endpoint family only when still needed: `references/tags/<tag>.md`
5. When exact request fields matter, query the local snapshot instead of reading the whole JSON:

```bash
python3 scripts/query_forgejo_api.py --list-tags
python3 scripts/query_forgejo_api.py --path-prefix /repos/{owner}/{repo}/pulls --limit 20
python3 scripts/query_forgejo_api.py --tag repository --method POST --match workflow
python3 scripts/query_forgejo_api.py --schema CreateRepoOption
rg -n "CreateRepoOption|updateRepoSecret|/repos/\\{owner\\}/\\{repo\\}" references/swagger/swagger.v1.json
```

6. Prefer `GET` or `HEAD` before write calls. For write calls, state the exact path params, body schema, auth need, and expected 2xx or 4xx responses before acting.
7. If auth is required and no valid token or admin credential is available, stop and ask the user.

Authenticated examples:

```bash
python3 scripts/forgejo_request.py GET /user
python3 scripts/forgejo_request.py POST /user/repos --json '{"name":"example"}'
python3 scripts/forgejo_request.py POST '/repos/owner/repo/releases/1/assets?name=file.zip' --data-file file.zip
python3 scripts/forgejo_request.py GET '/repos/owner/repo/actions/jobs/123/logs?attempt=1' --output job-123-attempt-1.log
```

## Local Mirror

Refresh the snapshot and generated references from `https://<forgejo-host>/swagger.v1.json` (`FORGEJO_SWAGGER_URL`):

```bash
python3 scripts/refresh_forgejo_api_docs.py
```

Validate the package and generated files:

```bash
python3 scripts/validate_skill.py
python3 scripts/check_forgejo_mcp.py
```

Key outputs:

- raw spec: `references/swagger/swagger.v1.json`
- machine-readable MCP allowlist: `references/mcp-tools.json`
- request helper (env, Keychain or env file): `scripts/forgejo_request.py`
- blocking CI waiter with exit codes: `scripts/forgejo_ci_wait.py`; queue control: `scripts/forgejo_queue.py`
- User-level env fallback: `scripts/store_forgejo_env.sh`
- schema grouping summary: [references/schema-groups.md](references/schema-groups.md)

## Guardrails

- Trust the local snapshot before generic Gitea docs. Refresh it against the target Forgejo host when version differences matter.
- MCP availability does not expand user authorization. Use only tools exposed by the client, and keep writes on the skill's normal approval path.
- Prefer compact playbooks and the query script before opening very large generated tag files.
- Similar tasks often exist at different scopes: `/user`, `/orgs/{org}`, `/repos/{owner}/{repo}`, and `/admin`. Check the path, not just the summary.
- Repo, org and user Actions secrets and variables are different endpoints. A repo secret overrides a user secret with the same name. Secret values go in a body read from a file or memory, never in command arguments.
- Token auth uses `Authorization: token <PAT>` unless the endpoint or the user explicitly requires another scheme.
- The env fallback is only accepted from the user-level file `~/.config/forgejo-api/.env`; reject missing ownership or mode `600`.
- Two-factor with basic auth needs `X-FORGEJO-OTP`.
- Admin impersonation exists via `Sudo` header or `sudo` query param. Use it only when the task explicitly needs admin context.
- The PAT has the permissions of its Forgejo account and selected token scopes. A full-scope PAT is not an admin token unless its account is an instance admin.

## High-Value References

- task router: [references/task-router.md](references/task-router.md)
- repo creation, contents, hooks, protection: [references/workflows/repo-and-content.md](references/workflows/repo-and-content.md)
- Actions, secrets, variables, runners, dispatch, queue: [references/workflows/automation-and-actions.md](references/workflows/automation-and-actions.md)
- issues, labels, milestones, pull requests, notifications: [references/workflows/collaboration-and-review.md](references/workflows/collaboration-and-review.md)
- org, team, user, admin, quota work: [references/workflows/admin-and-org.md](references/workflows/admin-and-org.md)
- releases, assets, package linking: [references/workflows/release-and-packages.md](references/workflows/release-and-packages.md)
- raw generated endpoint maps: `references/tags/*.md`
