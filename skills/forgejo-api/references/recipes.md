# Forgejo API Recipes

Use these as starting points, not as blind copy-paste.

Before any write call:

- confirm the scope: current user, org, repo, or admin
- confirm the auth scheme and token scope
- confirm the request body with `python3 scripts/query_forgejo_api.py --show-schema ...`

Assumed shell variables:

```bash
export FORGEJO_BASE_URL="https://forgejo.example.com"
export FORGEJO_TOKEN="<personal-access-token>"
```

## Inspect The Authenticated User

Read-only truth first:

```bash
curl -sS \
  -H "Authorization: token $FORGEJO_TOKEN" \
  "$FORGEJO_BASE_URL/api/v1/user"
```

List owned repos:

```bash
curl -sS \
  -H "Authorization: token $FORGEJO_TOKEN" \
  "$FORGEJO_BASE_URL/api/v1/user/repos?page=1&limit=50&order_by=recentupdate"
```

## Create A Repo Under The Current User

Endpoint: `POST /user/repos`

Minimum body from `CreateRepoOption`:

```json
{
  "name": "example-repo",
  "private": true,
  "description": "Example repository",
  "auto_init": false
}
```

Useful optional fields in the live schema: `default_branch`, `gitignores`, `issue_labels`, `license`, `object_format_name`, `readme`, `template`, `trust_model`.

```bash
curl -sS \
  -X POST \
  -H "Authorization: token $FORGEJO_TOKEN" \
  -H "Content-Type: application/json" \
  "$FORGEJO_BASE_URL/api/v1/user/repos" \
  -d '{"name":"example-repo","private":true,"description":"Example repository","auto_init":false}'
```

## Create A Repo In An Org

Endpoint: `POST /orgs/{org}/repos`

The body still uses `CreateRepoOption`:

```bash
curl -sS \
  -X POST \
  -H "Authorization: token $FORGEJO_TOKEN" \
  -H "Content-Type: application/json" \
  "$FORGEJO_BASE_URL/api/v1/orgs/my-org/repos" \
  -d '{"name":"example-repo","private":true}'
```

## Add A Deploy Key To A Repo

Endpoint: `POST /repos/{owner}/{repo}/keys`

Body uses `CreateKeyOption`:

```json
{
  "title": "deploy-host",
  "key": "ssh-ed25519 AAAA...",
  "read_only": true
}
```

```bash
curl -sS \
  -X POST \
  -H "Authorization: token $FORGEJO_TOKEN" \
  -H "Content-Type: application/json" \
  "$FORGEJO_BASE_URL/api/v1/repos/my-user/example-repo/keys" \
  -d '{"title":"deploy-host","key":"ssh-ed25519 AAAA...","read_only":true}'
```

## Create A File In A Repo

Endpoint: `POST /repos/{owner}/{repo}/contents/{filepath}`

Body uses `CreateFileOptions`. Important truth: `content` must be base64 encoded.

```bash
printf '%s' '# Hello\n' | base64
```

```bash
curl -sS \
  -X POST \
  -H "Authorization: token $FORGEJO_TOKEN" \
  -H "Content-Type: application/json" \
  "$FORGEJO_BASE_URL/api/v1/repos/my-user/example-repo/contents/README.md" \
  -d '{"content":"IyBIZWxsbwo=","message":"Add README","branch":"main"}'
```

## Set A Repo Actions Secret

Endpoint: `PUT /repos/{owner}/{repo}/actions/secrets/{secretname}`

Body uses `CreateOrUpdateSecretOption`: `{"data": "<value>"}`. Line endings normalize to LF; base64-encode first if exact line endings must survive.

For `REGISTRY_TOKEN` do not use this recipe; run `scripts/forgejo_registry_token.py set owner/repo`.

For other secrets, the value must never appear in argv, chat or logs. Take it from a file (for example from `request_secret` with `delivery: "file"`), build the body in a mode-600 temp file and send it with `--data-file`:

```bash
umask 077; BODY=$(mktemp)
python3 -I -c 'import json,sys; json.dump({"data": open(sys.argv[1]).read().strip()}, open(sys.argv[2], "w"))' "$VALUE_FILE" "$BODY"
python3 scripts/forgejo_request.py PUT /repos/my-user/example-repo/actions/secrets/MY_SECRET \
  --data-file "$BODY" --content-type application/json
rm -f "$BODY"
python3 scripts/forgejo_request.py GET /repos/my-user/example-repo/actions/secrets   # expect the name
```

Expect `201` (created) or `204` (updated). Secret values cannot be read back.

## Set A Repo Actions Variable

Endpoint: `POST /repos/{owner}/{repo}/actions/variables/{variablename}`

Body uses `CreateVariableOption`:

```json
{
  "value": "prod"
}
```

```bash
curl -sS \
  -X POST \
  -H "Authorization: token $FORGEJO_TOKEN" \
  -H "Content-Type: application/json" \
  "$FORGEJO_BASE_URL/api/v1/repos/my-user/example-repo/actions/variables/DEPLOY_ENV" \
  -d '{"value":"prod"}'
```

## Create A Repo Webhook

Endpoint: `POST /repos/{owner}/{repo}/hooks`

Body uses `CreateHookOption`. Exact `config` keys depend on the hook `type`.

```bash
curl -sS \
  -X POST \
  -H "Authorization: token $FORGEJO_TOKEN" \
  -H "Content-Type: application/json" \
  "$FORGEJO_BASE_URL/api/v1/repos/my-user/example-repo/hooks" \
  -d '{"type":"gitea","active":true,"events":["push"],"config":{"url":"https://example.com/webhook","content_type":"json","secret":"topsecret"}}'
```

## Create Branch Protection

Endpoint: `POST /repos/{owner}/{repo}/branch_protections`

Body uses `CreateBranchProtectionOption`.

```bash
curl -sS \
  -X POST \
  -H "Authorization: token $FORGEJO_TOKEN" \
  -H "Content-Type: application/json" \
  "$FORGEJO_BASE_URL/api/v1/repos/my-user/example-repo/branch_protections" \
  -d '{"rule_name":"main","enable_push":false,"required_approvals":1,"enable_status_check":true,"status_check_contexts":["ci"]}'
```

## Create An Issue

Endpoint: `POST /repos/{owner}/{repo}/issues`

Body uses `CreateIssueOption`. Minimum is `title`; common fields are `body`, `assignees`, `labels`, `milestone`, `due_date`, and `ref`.

```bash
curl -sS \
  -X POST \
  -H "Authorization: token $FORGEJO_TOKEN" \
  -H "Content-Type: application/json" \
  "$FORGEJO_BASE_URL/api/v1/repos/my-user/example-repo/issues" \
  -d '{"title":"Bug report","body":"Steps to reproduce..."}'
```

## Create A Pull Request

Endpoint: `POST /repos/{owner}/{repo}/pulls`

Body uses `CreatePullRequestOption`.

```bash
curl -sS \
  -X POST \
  -H "Authorization: token $FORGEJO_TOKEN" \
  -H "Content-Type: application/json" \
  "$FORGEJO_BASE_URL/api/v1/repos/my-user/example-repo/pulls" \
  -d '{"title":"Add feature","head":"feature-branch","base":"main","body":"Please review."}'
```

## Dispatch A Workflow

Endpoint: `POST /repos/{owner}/{repo}/actions/workflows/{workflowfilename}/dispatches`

Body uses `DispatchWorkflowOption`. Required field: `ref`. Optional fields: `inputs`, `return_run_info`.

```bash
curl -sS \
  -X POST \
  -H "Authorization: token $FORGEJO_TOKEN" \
  -H "Content-Type: application/json" \
  "$FORGEJO_BASE_URL/api/v1/repos/my-user/example-repo/actions/workflows/deploy.yml/dispatches" \
  -d '{"ref":"main","inputs":{"environment":"prod"},"return_run_info":true}'
```

## Create A Team

Endpoint: `POST /orgs/{org}/teams`

Body uses `CreateTeamOption`.

```bash
curl -sS \
  -X POST \
  -H "Authorization: token $FORGEJO_TOKEN" \
  -H "Content-Type: application/json" \
  "$FORGEJO_BASE_URL/api/v1/orgs/my-org/teams" \
  -d '{"name":"release-engineering","permission":"write","units":["repo.code","repo.issues"]}'
```

## Create A Release

Endpoint: `POST /repos/{owner}/{repo}/releases`

Body uses `CreateReleaseOption`.

```bash
curl -sS \
  -X POST \
  -H "Authorization: token $FORGEJO_TOKEN" \
  -H "Content-Type: application/json" \
  "$FORGEJO_BASE_URL/api/v1/repos/my-user/example-repo/releases" \
  -d '{"tag_name":"v1.0.0","name":"v1.0.0","body":"First stable release","draft":false,"prerelease":false}'
```

## Link A Package To A Repo

Endpoint: `POST /packages/{owner}/{type}/{name}/-/link/{repo_name}`

No JSON body is required.

```bash
curl -sS \
  -X POST \
  -H "Authorization: token $FORGEJO_TOKEN" \
  "$FORGEJO_BASE_URL/api/v1/packages/my-user/container/example-api/-/link/example-repo"
```
