# Tag: notification

- Operations: `7`

## GET `/notifications`

- Summary: List users's notification threads
- Operation ID: `notifyGetList`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `all`, `status-types`, `subject-type`, `since`, `before`, `page`, `limit`
- Body schema: none
- Responses: `200`

## PUT `/notifications`

- Summary: Mark notification threads as read, pinned or unread
- Operation ID: `notifyReadList`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `last_read_at`, `all`, `status-types`, `to-status`
- Body schema: none
- Responses: `205`

## GET `/notifications/new`

- Summary: Check if unread notifications exist
- Operation ID: `notifyNewAvailable`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`

## GET `/notifications/threads/{id}`

- Summary: Get notification thread by ID
- Operation ID: `notifyGetThread`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: none
- Responses: `200`, `403`, `404`

## PATCH `/notifications/threads/{id}`

- Summary: Mark notification thread as read by ID
- Operation ID: `notifyReadThread`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: `to-status`
- Body schema: none
- Responses: `205`, `403`, `404`

## GET `/repos/{owner}/{repo}/notifications`

- Summary: List users's notification threads on a specific repo
- Operation ID: `notifyGetRepoList`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `all`, `status-types`, `subject-type`, `since`, `before`, `page`, `limit`
- Body schema: none
- Responses: `200`

## PUT `/repos/{owner}/{repo}/notifications`

- Summary: Mark notification threads as read, pinned or unread on a specific repo
- Operation ID: `notifyReadRepoList`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `all`, `status-types`, `to-status`, `last_read_at`
- Body schema: none
- Responses: `205`
