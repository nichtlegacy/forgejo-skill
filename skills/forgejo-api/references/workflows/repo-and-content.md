# Repo And Content Workflows

Use this for repository lifecycle, file mutation, hooks, and branch policy.

## Repo Lifecycle

Create repo:

- own repo: `POST /user/repos`
- org repo: `POST /orgs/{org}/repos`
- admin on behalf of user: `POST /admin/users/{username}/repos`

Core body: `CreateRepoOption`

Most useful fields:

- `name`
- `private`
- `description`
- `auto_init`
- `default_branch`
- `gitignores`
- `license`
- `readme`
- `template`

Inspect:

```bash
python3 scripts/query_forgejo_api.py --schema CreateRepoOption
python3 scripts/query_forgejo_api.py --path-prefix /user/repos --show-schema
```

## Repo Avatar

- set: `POST /repos/{owner}/{repo}/avatar` (`UpdateRepoAvatarOption`, `{"image":"<base64>"}`), expect `204`
- remove: `DELETE /repos/{owner}/{repo}/avatar`, expect `204`
- check: `GET /repos/{owner}/{repo}` -> `avatar_url` non-empty

Token needs `write:repository`. Accepted: PNG, JPEG, GIF, WebP. **No SVG, no ICO**: rasterise first (512x512 PNG). The base64 body is large, so send it from a file:

```bash
printf '{"image":"%s"}' "$(base64 -w0 avatar.png)" > avatar.json
python3 scripts/forgejo_request.py POST /repos/owner/repo/avatar --data-file avatar.json --content-type application/json
```

The call bumps `repository.updated_unix`. The body is `{"image": "<base64 PNG>"}`; a square PNG of at least 290 px works best.

## File And Content Mutation

Single file:

- read root or path: `GET /repos/{owner}/{repo}/contents` and `GET /repos/{owner}/{repo}/contents/{filepath}`
- create file: `POST /repos/{owner}/{repo}/contents/{filepath}`
- update file: `PUT /repos/{owner}/{repo}/contents/{filepath}`
- delete file: `DELETE /repos/{owner}/{repo}/contents/{filepath}`

Batch file change:

- `POST /repos/{owner}/{repo}/contents`
- body: `ChangeFilesOptions`

Important truth:

- `CreateFileOptions.content` must be base64 encoded
- branch-sensitive writes often fail with `409`, `422`, or `423`

Inspect:

```bash
python3 scripts/query_forgejo_api.py --schema CreateFileOptions
python3 scripts/query_forgejo_api.py --schema ChangeFilesOptions
python3 scripts/query_forgejo_api.py --path-prefix /repos/{owner}/{repo}/contents --show-schema
```

## Deploy Keys

- list repo deploy keys: `GET /repos/{owner}/{repo}/keys`
- add deploy key: `POST /repos/{owner}/{repo}/keys`

Body: `CreateKeyOption`

Use repo deploy keys for machine access to one repo, not for a person's account access.

## Branch Protection

- list rules: `GET /repos/{owner}/{repo}/branch_protections`
- create rule: `POST /repos/{owner}/{repo}/branch_protections`
- inspect one rule: `GET /repos/{owner}/{repo}/branch_protections/{name}`
- edit rule: `PATCH /repos/{owner}/{repo}/branch_protections/{name}`
- delete rule: `DELETE /repos/{owner}/{repo}/branch_protections/{name}`

Body: `CreateBranchProtectionOption` or `EditBranchProtectionOption`

High-signal fields:

- `rule_name`
- `enable_push`
- `enable_push_whitelist`
- `push_whitelist_usernames`
- `push_whitelist_teams`
- `required_approvals`
- `enable_status_check`
- `status_check_contexts`
- `require_signed_commits`
- `apply_to_admins`

## Webhooks

- list repo hooks: `GET /repos/{owner}/{repo}/hooks`
- create hook: `POST /repos/{owner}/{repo}/hooks`
- inspect or edit one: `GET/PATCH /repos/{owner}/{repo}/hooks/{id}`
- test push webhook: `POST /repos/{owner}/{repo}/hooks/{id}/tests`

Body: `CreateHookOption`

High-signal fields:

- `type`
- `config`
- `events`
- `active`
- `branch_filter`
- `authorization_header`

## Raw File Access

- metadata or content envelope: `GET /repos/{owner}/{repo}/contents/{filepath}`
- raw file: `GET /repos/{owner}/{repo}/raw/{filepath}`
- raw file or LFS object: `GET /repos/{owner}/{repo}/media/{filepath}`
- editorconfig for a path: `GET /repos/{owner}/{repo}/editorconfig/{filepath}`
