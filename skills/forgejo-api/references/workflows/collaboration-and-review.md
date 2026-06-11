# Collaboration And Review Workflows

Use this for issues, labels, milestones, pull requests, reviews, and notifications.

## Issues

- list or search across accessible repos: `GET /repos/issues/search`
- repo issue creation: `POST /repos/{owner}/{repo}/issues`
- body: `CreateIssueOption`

High-signal fields:

- `title`
- `body`
- `assignees`
- `labels`
- `milestone`
- `due_date`
- `ref`

## Labels

- list repo labels: `GET /repos/{owner}/{repo}/labels`
- create: `POST /repos/{owner}/{repo}/labels`
- update: `PATCH /repos/{owner}/{repo}/labels/{id}`
- delete: `DELETE /repos/{owner}/{repo}/labels/{id}`

Body: `CreateLabelOption`

Important fields:

- `name`
- `color`
- `description`
- `exclusive`
- `is_archived`

Issue label mutation:

- add labels: `POST /repos/{owner}/{repo}/issues/{index}/labels`
- replace labels: `PUT /repos/{owner}/{repo}/issues/{index}/labels`
- clear labels: `DELETE /repos/{owner}/{repo}/issues/{index}/labels`

## Milestones

- list: `GET /repos/{owner}/{repo}/milestones`
- create: `POST /repos/{owner}/{repo}/milestones`
- get/update/delete one: `GET/PATCH/DELETE /repos/{owner}/{repo}/milestones/{id}`

## Pull Requests

- list: `GET /repos/{owner}/{repo}/pulls`
- create: `POST /repos/{owner}/{repo}/pulls`
- get one: `GET /repos/{owner}/{repo}/pulls/{index}`
- edit: `PATCH /repos/{owner}/{repo}/pulls/{index}`
- list files: `GET /repos/{owner}/{repo}/pulls/{index}/files`
- list commits: `GET /repos/{owner}/{repo}/pulls/{index}/commits`
- merge: `POST /repos/{owner}/{repo}/pulls/{index}/merge`
- check merged: `GET /repos/{owner}/{repo}/pulls/{index}/merge`
- cancel scheduled auto-merge: `DELETE /repos/{owner}/{repo}/pulls/{index}/merge`

Bodies:

- create: `CreatePullRequestOption`
- edit: `EditPullRequestOption`
- merge: `MergePullRequestOption`

High-signal create fields:

- `title`
- `head`
- `base`
- `body`
- `labels`
- `milestone`
- `assignees`

High-signal merge fields:

- `Do`
- `delete_branch_after_merge`
- `force_merge`
- `head_commit_id`
- `merge_when_checks_succeed`

## Reviews And Review Requests

- request reviewers: `POST /repos/{owner}/{repo}/pulls/{index}/requested_reviewers`
- cancel review requests: `DELETE /repos/{owner}/{repo}/pulls/{index}/requested_reviewers`
- list reviews: `GET /repos/{owner}/{repo}/pulls/{index}/reviews`
- create review: `POST /repos/{owner}/{repo}/pulls/{index}/reviews`
- submit pending review: `POST /repos/{owner}/{repo}/pulls/{index}/reviews/{id}`
- dismiss review: `POST /repos/{owner}/{repo}/pulls/{index}/reviews/{id}/dismissals`

## Notifications

- global list: `GET /notifications`
- repo list: `GET /repos/{owner}/{repo}/notifications`
- mark list state: `PUT /notifications` or `PUT /repos/{owner}/{repo}/notifications`
- inspect one thread: `GET /notifications/threads/{id}`
- set one thread state: `PATCH /notifications/threads/{id}`

Notification writes return `205`, not `200` or `204`.
