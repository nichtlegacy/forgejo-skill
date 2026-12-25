# Task Router

Use this file first when the user intent is clear but the endpoint family is not.

## Repo Lifecycle

Use [workflows/repo-and-content.md](workflows/repo-and-content.md) when the task is about:

- create, inspect, edit, archive, or delete repos
- create or update files through the API
- deploy keys
- repo avatar (icon)
- branch protection
- repo webhooks
- raw file or contents lookup

Fast query shortcuts:

```bash
python3 scripts/query_forgejo_api.py --path-prefix /user/repos --show-schema
python3 scripts/query_forgejo_api.py --path-prefix /repos/{owner}/{repo}/contents --show-schema
python3 scripts/query_forgejo_api.py --match branch_protection --show-schema
python3 scripts/query_forgejo_api.py --match /hooks --show-schema
```

## Actions And Automation

Use [workflows/automation-and-actions.md](workflows/automation-and-actions.md) for Actions configuration and use [workflows/actions-diagnostics.md](workflows/actions-diagnostics.md) when the task is about:

- Actions secrets or variables (`REGISTRY_TOKEN` for image pushes: `scripts/forgejo_registry_token.py`)
- runner registration or listing
- workflow dispatch
- the Actions queue: list, cancel, rerun or prioritize runs (`scripts/forgejo_queue.py`)
- action run numbers, run IDs, jobs, attempts, or logs
- finding the reason for a failed or skipped job

Fast query shortcuts:

```bash
python3 scripts/query_forgejo_api.py --match actions/secrets --show-schema
python3 scripts/query_forgejo_api.py --match actions/variables --show-schema
python3 scripts/query_forgejo_api.py --match actions/runners --show-schema
python3 scripts/query_forgejo_api.py --match actions/runs --show-schema
python3 scripts/query_forgejo_api.py --path-prefix /repos/{owner}/{repo}/actions/runs/{run_id}/jobs --show-schema
python3 scripts/query_forgejo_api.py --path-prefix /repos/{owner}/{repo}/actions/jobs/{job_id}/logs --show-schema
python3 scripts/query_forgejo_api.py --path-prefix /repos/{owner}/{repo}/actions/runs/{run_id}/logs --show-schema
python3 scripts/query_forgejo_api.py --match actions/tasks --show-schema
```

## Collaboration And Review

Use [workflows/collaboration-and-review.md](workflows/collaboration-and-review.md) when the task is about:

- issues, comments, labels, milestones
- pull requests, reviews, reviewers, merge
- notifications

Fast query shortcuts:

```bash
python3 scripts/query_forgejo_api.py --tag issue --limit 40
python3 scripts/query_forgejo_api.py --path-prefix /repos/{owner}/{repo}/pulls --show-schema
python3 scripts/query_forgejo_api.py --tag notification --limit 20
```

## Admin, Org, Team, User

Use [workflows/admin-and-org.md](workflows/admin-and-org.md) when the task is about:

- user creation or editing
- org creation or management
- team membership or repo assignment
- quotas
- sudo or admin-only flows

Fast query shortcuts:

```bash
python3 scripts/query_forgejo_api.py --tag admin --limit 50
python3 scripts/query_forgejo_api.py --match /orgs/ --show-schema
python3 scripts/query_forgejo_api.py --match /teams/ --show-schema
```

## Releases And Packages

Use [workflows/release-and-packages.md](workflows/release-and-packages.md) when the task is about:

- releases or release assets
- package listing
- package linking or unlinking
- package cleanup

Fast query shortcuts:

```bash
python3 scripts/query_forgejo_api.py --match /releases --show-schema
python3 scripts/query_forgejo_api.py --tag package --limit 20
```

## Instance Introspection Or Rendering

Use the generated tag files directly when the task is about:

- instance settings
- version, nodeinfo, signing keys
- markdown or markup rendering
- gitignore, label, or license templates
- ActivityPub-specific endpoints

Fast query shortcuts:

```bash
python3 scripts/query_forgejo_api.py --tag settings
python3 scripts/query_forgejo_api.py --tag miscellaneous
python3 scripts/query_forgejo_api.py --tag activitypub
```
