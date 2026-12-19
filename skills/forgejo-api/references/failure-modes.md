# Failure Modes

These are the status codes that matter most in real Forgejo API work.

## Success Shapes

- `200`: read or mutable operation returned a resource
- `201`: resource created, or some Forgejo write endpoints accepted a create/update
- `204`: mutation succeeded with no body
- `205`: notification state change succeeded

## Common Error Shapes

- `400`: malformed request, missing required query/body piece, or bad enum/value
- `401`: auth missing or invalid; `auth method not allowed` means the endpoint needs basic auth with the password (token create or delete)
- `403`: auth exists but lacks permission
- `404`: wrong owner/repo/path/id, or resource not visible to current auth
- `405`: invalid merge state or unsupported method pattern for that route
- `409`: conflict, often existing repo/tag/file state, stale SHA, or merge conflict
- `412`: precondition failure, common around pull request edit semantics
- `413`: quota or payload too large
- `422`: validation failed
- `423`: repository or branch state blocked the write
- `500`: server-side error; do not assume your request was wrong

## Read-First Checks

Before a risky write:

1. verify repo or org exists with a `GET`
2. verify auth identity with `GET /user`
3. verify current state of the target object
4. verify the body schema with `python3 scripts/query_forgejo_api.py --schema ...`

## Typical Missteps

- using org endpoints for repo-scoped Actions values
- trying to add a personal key when a deploy key was needed
- forgetting `Authorization: token <PAT>`
- forgetting base64 encoding for file content bodies
- using the wrong repo owner in package link endpoints
- creating a PR or merge call against stale branch state and then hitting `409` or `423`

## If The Endpoint Looks Right But Fails

- re-check path params carefully
- inspect expected response codes in the query tool output
- inspect whether the endpoint is admin-only
- inspect whether the same action exists at another scope
- if file writes fail, inspect branch, SHA, and protected branch rules
