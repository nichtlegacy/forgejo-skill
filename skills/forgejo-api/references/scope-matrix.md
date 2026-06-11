# Scope Matrix

Many Forgejo tasks exist at more than one scope. Pick the right scope before picking the endpoint.

## Repo Creation

- current authenticated user creates own repo: `POST /user/repos`
- organization creates repo: `POST /orgs/{org}/repos`
- admin creates repo on behalf of a user: `POST /admin/users/{username}/repos`

## Secrets

- repo Actions secrets: `/repos/{owner}/{repo}/actions/secrets`
- org Actions secrets: `/orgs/{org}/actions/secrets`

Rule:

- use repo scope for one repository
- use org scope for shared org-wide automation values

## Variables

- repo Actions variables: `/repos/{owner}/{repo}/actions/variables`
- org Actions variables: `/orgs/{org}/actions/variables`

## Runners

- repo-level runners: `/repos/{owner}/{repo}/actions/runners`
- org-level runners: `/orgs/{org}/actions/runners`

## Access And Membership

- org members: `/orgs/{org}/members`
- team members: `/teams/{id}/members`
- team repos: `/teams/{id}/repos/{org}/{repo}`

Rule:

- if the question is “is user in org?” use org members
- if the question is “what can this subgroup access?” use team endpoints

## SSH Keys

- authenticated user's personal keys: look in `user` tag endpoints
- admin adds a public key to a user's account: `/admin/users/{username}/keys`
- repo deploy keys: `/repos/{owner}/{repo}/keys`

Rule:

- human login key -> user scope
- machine access to one repo -> repo deploy key

## Collaboration

- repo issues and labels live under `/repos/{owner}/{repo}/...`
- cross-repo issue search lives under `/repos/issues/search`
- notifications can be global `/notifications` or repo-scoped `/repos/{owner}/{repo}/notifications`

## Admin Override

Global security supports:

- `Sudo` header
- `sudo` query param

Use only when the task explicitly needs admin impersonation. Do not use it as the default path.
