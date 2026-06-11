---
name: forgejo-api
description: Use when work needs the REST API of a self-hosted Forgejo instance, especially to inspect endpoints from a local Swagger snapshot, map tasks to the right repo, org, user, admin, actions, issue, or package endpoints, and build or validate curl and JSON payloads.
---

# Forgejo API

This skill turns the live Swagger spec into a local, searchable Forgejo API mirror plus a few deterministic helpers.

Use it when a request is about:

- finding the right Forgejo REST endpoint
- generating or checking `curl` requests
- repo, org, user, admin, Actions, issue, or package automation
- understanding auth, pagination, or request body schemas
- refreshing the local mirror from the live Forgejo instance

Do not use this skill for SSH key, Git remote, or host bootstrap work unless the task is mainly API driven.

## Workflow

1. Start with [references/overview.md](references/overview.md) to confirm the live Forgejo version, base path, tag families, and file map.
2. Read the smallest matching reference:
   - intent routing and next file to open: [references/task-router.md](references/task-router.md)
   - scope confusion between user, org, repo, team, and admin: [references/scope-matrix.md](references/scope-matrix.md)
   - auth, pagination, `curl` shapes: [references/http-patterns.md](references/http-patterns.md)
   - status codes and likely causes: [references/failure-modes.md](references/failure-modes.md)
   - compact workflow playbooks: `references/workflows/*.md`
   - example requests: [references/recipes.md](references/recipes.md)
   - exact endpoint family only when still needed: `references/tags/<tag>.md`
3. When exact request fields matter, query the local snapshot instead of reading the whole JSON:

```bash
python3 scripts/query_forgejo_api.py --list-tags
python3 scripts/query_forgejo_api.py --path-prefix /repos/{owner}/{repo}/pulls --limit 20
python3 scripts/query_forgejo_api.py --match actions/secrets --show-schema
python3 scripts/query_forgejo_api.py --tag repository --method POST --match workflow
python3 scripts/query_forgejo_api.py --schema CreateRepoOption
rg -n "CreateRepoOption|updateRepoSecret|/repos/\\{owner\\}/\\{repo\\}" references/swagger/swagger.v1.json
```

4. Prefer `GET` or `HEAD` before write calls. For write calls, state the exact path params, body schema, auth need, and expected 2xx or 4xx responses before acting.
5. If auth is required and no valid token or admin credential is available, stop and ask the user.

## Local Mirror

Refresh the snapshot and generated references:

```bash
python3 scripts/refresh_forgejo_api_docs.py
```

Validate the package and generated files:

```bash
python3 scripts/validate_skill.py
```

Typical live source:

```text
https://<forgejo-host>/swagger.v1.json
```

Key outputs:

- raw spec: `references/swagger/swagger.v1.json`
- snapshot summary: [references/overview.md](references/overview.md)
- auth and pagination patterns: [references/http-patterns.md](references/http-patterns.md)
- common workflows: [references/recipes.md](references/recipes.md)
- per-tag endpoint maps: `references/tags/*.md`
- schema grouping summary: [references/schema-groups.md](references/schema-groups.md)

## Guardrails

- Trust the local snapshot before generic Gitea docs. Refresh it against the target Forgejo host when version differences matter.
- Prefer compact playbooks and the query script before opening very large generated tag files.
- Similar tasks often exist at different scopes: `/user`, `/orgs/{org}`, `/repos/{owner}/{repo}`, and `/admin`. Check the path, not just the summary.
- Repo and org Actions secrets and variables are different endpoints.
- Token auth uses `Authorization: token <PAT>` unless the endpoint or the user explicitly requires another scheme.
- Two-factor with basic auth needs `X-FORGEJO-OTP`.
- Admin impersonation exists via `Sudo` header or `sudo` query param. Use it only when the task explicitly needs admin context.

## High-Value References

- task router: [references/task-router.md](references/task-router.md)
- repo creation, contents, hooks, protection: [references/workflows/repo-and-content.md](references/workflows/repo-and-content.md)
- Actions, secrets, variables, runners, dispatch: [references/workflows/automation-and-actions.md](references/workflows/automation-and-actions.md)
- issues, labels, milestones, pull requests, notifications: [references/workflows/collaboration-and-review.md](references/workflows/collaboration-and-review.md)
- org, team, user, admin, quota work: [references/workflows/admin-and-org.md](references/workflows/admin-and-org.md)
- releases, assets, package linking: [references/workflows/release-and-packages.md](references/workflows/release-and-packages.md)
- raw generated endpoint maps: `references/tags/*.md`
