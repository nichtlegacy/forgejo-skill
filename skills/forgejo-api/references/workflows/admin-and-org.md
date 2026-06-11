# Admin And Org Workflows

Use this for provisioning and access control.

## Admin Users

- search users: `GET /admin/users`
- create user: `POST /admin/users`
- edit user: `PATCH /admin/users/{username}`
- delete user: `DELETE /admin/users/{username}`
- rename user: `POST /admin/users/{username}/rename`
- list emails: `GET /admin/users/{username}/emails`
- add public key to user: `POST /admin/users/{username}/keys`

Important:

- these are admin routes
- sudo exists, but true admin endpoints are still distinct

## Organizations

- list orgs: `GET /orgs` or admin-wide `GET /admin/orgs`
- create org as authenticated user: `POST /orgs`
- create org on behalf of a user: `POST /admin/users/{username}/orgs`
- inspect or edit: `GET/PATCH /orgs/{org}`
- delete: `DELETE /orgs/{org}`
- rename: `POST /orgs/{org}/rename`

## Org Members

- list members: `GET /orgs/{org}/members`
- check one member: `GET /orgs/{org}/members/{username}`
- remove member: `DELETE /orgs/{org}/members/{username}`
- public membership lives under `/orgs/{org}/public_members/...`

## Teams

- list teams: `GET /orgs/{org}/teams`
- create team: `POST /orgs/{org}/teams`
- search teams: `GET /orgs/{org}/teams/search`
- inspect or edit team: `GET/PATCH /teams/{id}`
- delete team: `DELETE /teams/{id}`
- members: `/teams/{id}/members/...`
- repos: `/teams/{id}/repos/{org}/{repo}`

Body: `CreateTeamOption`

High-signal fields:

- `name`
- `description`
- `permission`
- `units`
- `can_create_org_repo`
- `includes_all_repositories`

## Quotas

Important surfaces:

- user quota: `/admin/users/{username}/quota`
- user quota groups: `/admin/users/{username}/quota/groups`
- org quota: `/orgs/{org}/quota`
- org quota checks: `/orgs/{org}/quota/check`
- org quota artifacts, attachments, packages: related `/quota/...` routes

## Good Read-First Sequence

1. inspect the user or org first
2. confirm whether the task is org-member or team-member scope
3. inspect current team or quota state
4. mutate only after the scope is proven
