# Tag: activitypub

- Operations: `11`

## GET `/activitypub/actor`

- Summary: Returns the instance's Actor
- Operation ID: `activitypubInstanceActor`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`

## POST `/activitypub/actor/inbox`

- Summary: Send to the inbox
- Operation ID: `activitypubInstanceActorInbox`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `204`

## POST `/activitypub/actor/outbox`

- Summary: Display the outbox (always empty)
- Operation ID: `activitypubInstanceActorOutbox`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`

## GET `/activitypub/repository-id/{repository-id}`

- Summary: Returns the Repository actor for a repo
- Operation ID: `activitypubRepository`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `repository-id`
- Query params: none
- Body schema: none
- Responses: `200`

## POST `/activitypub/repository-id/{repository-id}/inbox`

- Summary: Send to the inbox
- Operation ID: `activitypubRepositoryInbox`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `repository-id`
- Query params: none
- Body schema: `ForgeLike`
- Responses: `204`

## POST `/activitypub/repository-id/{repository-id}/outbox`

- Summary: Display the outbox
- Operation ID: `activitypubRepositoryOutbox`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `repository-id`
- Query params: none
- Body schema: none
- Responses: `200`

## GET `/activitypub/user-id/{user-id}`

- Summary: Returns the Person actor for a user
- Operation ID: `activitypubPerson`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `user-id`
- Query params: none
- Body schema: none
- Responses: `200`

## GET `/activitypub/user-id/{user-id}/activities/{activity-id}`

- Summary: Get a specific activity object of the user
- Operation ID: `activitypubPersonActivityNote`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `user-id`, `activity-id`
- Query params: none
- Body schema: none
- Responses: `200`

## GET `/activitypub/user-id/{user-id}/activities/{activity-id}/activity`

- Summary: Get a specific activity of the user
- Operation ID: `activitypubPersonActivity`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `user-id`, `activity-id`
- Query params: none
- Body schema: none
- Responses: `200`

## POST `/activitypub/user-id/{user-id}/inbox`

- Summary: Send to the inbox
- Operation ID: `activitypubPersonInbox`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `user-id`
- Query params: none
- Body schema: none
- Responses: `202`

## GET `/activitypub/user-id/{user-id}/outbox`

- Summary: List the user's recorded activity
- Operation ID: `activitypubPersonFeed`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `user-id`
- Query params: none
- Body schema: none
- Responses: `200`, `403`
