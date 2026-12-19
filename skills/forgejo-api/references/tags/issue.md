# Tag: issue

- Operations: `69`

## GET `/repos/issues/search`

- Summary: Search for issues across the repositories that the user has access to
- Operation ID: `issueSearchIssues`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `state`, `labels`, `milestones`, `q`, `priority_repo_id`, `type`, `since`, `before`, `assigned`, `created`, `mentioned`, `review_requested`, `reviewed`, `owner`, `team`, `page`, `limit`, `sort`
- Body schema: none
- Responses: `200`, `400`, `422`

## GET `/repos/{owner}/{repo}/issues`

- Summary: List a repository's issues
- Operation ID: `issueListIssues`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `state`, `labels`, `q`, `type`, `milestones`, `since`, `before`, `created_by`, `assigned_by`, `mentioned_by`, `page`, `limit`, `sort`
- Body schema: none
- Responses: `200`, `404`, `422`

## POST `/repos/{owner}/{repo}/issues`

- Summary: Create an issue. If using deadline only the date will be taken into account, and time of day ignored.
- Operation ID: `issueCreateIssue`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `CreateIssueOption`
- Responses: `201`, `403`, `404`, `412`, `422`, `423`

## GET `/repos/{owner}/{repo}/issues/comments`

- Summary: List all comments in a repository
- Operation ID: `issueGetRepoComments`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `since`, `before`, `page`, `limit`
- Body schema: none
- Responses: `200`, `404`, `422`, `500`

## DELETE `/repos/{owner}/{repo}/issues/comments/{id}`

- Summary: Delete a comment
- Operation ID: `issueDeleteComment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `500`

## GET `/repos/{owner}/{repo}/issues/comments/{id}`

- Summary: Get a comment
- Operation ID: `issueGetComment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `204`, `403`, `404`, `500`

## PATCH `/repos/{owner}/{repo}/issues/comments/{id}`

- Summary: Edit a comment
- Operation ID: `issueEditComment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: `EditIssueCommentOption`
- Responses: `200`, `204`, `403`, `404`, `423`, `500`

## GET `/repos/{owner}/{repo}/issues/comments/{id}/assets`

- Summary: List comment's attachments
- Operation ID: `issueListIssueCommentAttachments`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/issues/comments/{id}/assets`

- Summary: Create a comment attachment
- Operation ID: `issueCreateIssueCommentAttachment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: `name`, `updated_at`
- Body schema: none
- Responses: `201`, `400`, `404`, `413`, `422`, `423`

## DELETE `/repos/{owner}/{repo}/issues/comments/{id}/assets/{attachment_id}`

- Summary: Delete a comment attachment
- Operation ID: `issueDeleteIssueCommentAttachment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`, `attachment_id`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `423`

## GET `/repos/{owner}/{repo}/issues/comments/{id}/assets/{attachment_id}`

- Summary: Get a comment attachment
- Operation ID: `issueGetIssueCommentAttachment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`, `attachment_id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}/issues/comments/{id}/assets/{attachment_id}`

- Summary: Edit a comment attachment
- Operation ID: `issueEditIssueCommentAttachment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`, `attachment_id`
- Query params: none
- Body schema: `EditAttachmentOptions`
- Responses: `201`, `404`, `413`, `423`

## DELETE `/repos/{owner}/{repo}/issues/comments/{id}/reactions`

- Summary: Remove a reaction from a comment of an issue
- Operation ID: `issueDeleteCommentReaction`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: `EditReactionOption`
- Responses: `200`, `403`, `404`

## GET `/repos/{owner}/{repo}/issues/comments/{id}/reactions`

- Summary: Get a list of reactions from a comment of an issue
- Operation ID: `issueGetCommentReactions`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `403`, `404`

## POST `/repos/{owner}/{repo}/issues/comments/{id}/reactions`

- Summary: Add a reaction to a comment of an issue
- Operation ID: `issuePostCommentReaction`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: `EditReactionOption`
- Responses: `200`, `201`, `403`, `404`

## DELETE `/repos/{owner}/{repo}/issues/{index}`

- Summary: Delete an issue
- Operation ID: `issueDelete`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## GET `/repos/{owner}/{repo}/issues/{index}`

- Summary: Get an issue
- Operation ID: `issueGetIssue`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}/issues/{index}`

- Summary: Edit an issue. If using deadline only the date will be taken into account, and time of day ignored.
- Operation ID: `issueEditIssue`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `EditIssueOption`
- Responses: `201`, `403`, `404`, `412`

## GET `/repos/{owner}/{repo}/issues/{index}/assets`

- Summary: List issue's attachments
- Operation ID: `issueListIssueAttachments`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/issues/{index}/assets`

- Summary: Create an issue attachment
- Operation ID: `issueCreateIssueAttachment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: `name`, `updated_at`
- Body schema: none
- Responses: `201`, `400`, `404`, `413`, `422`, `423`

## DELETE `/repos/{owner}/{repo}/issues/{index}/assets/{attachment_id}`

- Summary: Delete an issue attachment
- Operation ID: `issueDeleteIssueAttachment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `attachment_id`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `423`

## GET `/repos/{owner}/{repo}/issues/{index}/assets/{attachment_id}`

- Summary: Get an issue attachment
- Operation ID: `issueGetIssueAttachment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `attachment_id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}/issues/{index}/assets/{attachment_id}`

- Summary: Edit an issue attachment
- Operation ID: `issueEditIssueAttachment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `attachment_id`
- Query params: none
- Body schema: `EditAttachmentOptions`
- Responses: `201`, `404`, `413`, `423`

## DELETE `/repos/{owner}/{repo}/issues/{index}/blocks`

- Summary: Unblock the issue given in the body by the issue in path
- Operation ID: `issueRemoveIssueBlocking`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `IssueMeta`
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/issues/{index}/blocks`

- Summary: List issues that are blocked by this issue
- Operation ID: `issueListBlocks`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/issues/{index}/blocks`

- Summary: Block the issue given in the body by the issue in path
- Operation ID: `issueCreateIssueBlocking`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `IssueMeta`
- Responses: `201`, `404`

## GET `/repos/{owner}/{repo}/issues/{index}/comments`

- Summary: List all comments on an issue
- Operation ID: `issueGetComments`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: `since`, `before`
- Body schema: none
- Responses: `200`, `404`, `422`, `500`

## POST `/repos/{owner}/{repo}/issues/{index}/comments`

- Summary: Add a comment to an issue
- Operation ID: `issueCreateComment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `CreateIssueCommentOption`
- Responses: `201`, `403`, `404`, `423`, `500`

## DELETE `/repos/{owner}/{repo}/issues/{index}/comments/{id}`

- Summary: Delete a comment
- Operation ID: `issueDeleteCommentDeprecated`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `id`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `500`

## PATCH `/repos/{owner}/{repo}/issues/{index}/comments/{id}`

- Summary: Edit a comment
- Operation ID: `issueEditCommentDeprecated`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `id`
- Query params: none
- Body schema: `EditIssueCommentOption`
- Responses: `200`, `204`, `403`, `404`, `500`

## POST `/repos/{owner}/{repo}/issues/{index}/deadline`

- Summary: Set an issue deadline. If set to null, the deadline is deleted. If using deadline only the date will be taken into account, and time of day ignored.
- Operation ID: `issueEditIssueDeadline`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `EditDeadlineOption`
- Responses: `201`, `403`, `404`

## DELETE `/repos/{owner}/{repo}/issues/{index}/dependencies`

- Summary: Remove an issue dependency
- Operation ID: `issueRemoveIssueDependencies`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `IssueMeta`
- Responses: `200`, `404`, `423`

## GET `/repos/{owner}/{repo}/issues/{index}/dependencies`

- Summary: List an issue's dependencies, i.e all issues that block this issue.
- Operation ID: `issueListIssueDependencies`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/issues/{index}/dependencies`

- Summary: Make the issue in the url depend on the issue in the form.
- Operation ID: `issueCreateIssueDependencies`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `IssueMeta`
- Responses: `201`, `404`, `423`

## DELETE `/repos/{owner}/{repo}/issues/{index}/labels`

- Summary: Remove all labels from an issue
- Operation ID: `issueClearLabels`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `DeleteLabelsOption`
- Responses: `204`, `403`, `404`

## GET `/repos/{owner}/{repo}/issues/{index}/labels`

- Summary: Get an issue's labels
- Operation ID: `issueGetLabels`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/issues/{index}/labels`

- Summary: Add a label to an issue
- Operation ID: `issueAddLabel`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `IssueLabelsOption`
- Responses: `200`, `403`, `404`

## PUT `/repos/{owner}/{repo}/issues/{index}/labels`

- Summary: Replace an issue's labels
- Operation ID: `issueReplaceLabels`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `IssueLabelsOption`
- Responses: `200`, `403`, `404`

## DELETE `/repos/{owner}/{repo}/issues/{index}/labels/{identifier}`

- Summary: Remove a label from an issue
- Operation ID: `issueRemoveLabel`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `identifier`
- Query params: none
- Body schema: `DeleteLabelsOption`
- Responses: `204`, `403`, `404`, `422`

## DELETE `/repos/{owner}/{repo}/issues/{index}/lock`

- Summary: Unlock an issue
- Operation ID: `unlockIssue`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`, `409`

## PUT `/repos/{owner}/{repo}/issues/{index}/lock`

- Summary: Lock an issue
- Operation ID: `lockIssue`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `IssueLockOption`
- Responses: `204`, `403`, `404`, `409`

## DELETE `/repos/{owner}/{repo}/issues/{index}/pin`

- Summary: Unpin an Issue
- Operation ID: `unpinIssue`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## POST `/repos/{owner}/{repo}/issues/{index}/pin`

- Summary: Pin an Issue
- Operation ID: `pinIssue`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## PATCH `/repos/{owner}/{repo}/issues/{index}/pin/{position}`

- Summary: Moves the Pin to the given Position
- Operation ID: `moveIssuePin`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `position`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## DELETE `/repos/{owner}/{repo}/issues/{index}/reactions`

- Summary: Remove a reaction from an issue
- Operation ID: `issueDeleteIssueReaction`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `EditReactionOption`
- Responses: `200`, `403`, `404`

## GET `/repos/{owner}/{repo}/issues/{index}/reactions`

- Summary: Get a list reactions of an issue
- Operation ID: `issueGetIssueReactions`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `403`, `404`

## POST `/repos/{owner}/{repo}/issues/{index}/reactions`

- Summary: Add a reaction to an issue
- Operation ID: `issuePostIssueReaction`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `EditReactionOption`
- Responses: `200`, `201`, `403`, `404`

## DELETE `/repos/{owner}/{repo}/issues/{index}/stopwatch/delete`

- Summary: Delete an issue's existing stopwatch.
- Operation ID: `issueDeleteStopWatch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`, `409`

## POST `/repos/{owner}/{repo}/issues/{index}/stopwatch/start`

- Summary: Start stopwatch on an issue.
- Operation ID: `issueStartStopWatch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `201`, `403`, `404`, `409`

## POST `/repos/{owner}/{repo}/issues/{index}/stopwatch/stop`

- Summary: Stop an issue's existing stopwatch.
- Operation ID: `issueStopStopWatch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `201`, `403`, `404`, `409`

## GET `/repos/{owner}/{repo}/issues/{index}/subscriptions`

- Summary: Get users who subscribed on an issue.
- Operation ID: `issueSubscriptions`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/issues/{index}/subscriptions/check`

- Summary: Check if user is subscribed to an issue
- Operation ID: `issueCheckSubscription`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## DELETE `/repos/{owner}/{repo}/issues/{index}/subscriptions/{user}`

- Summary: Unsubscribe user from issue
- Operation ID: `issueDeleteSubscription`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `user`
- Query params: none
- Body schema: none
- Responses: `200`, `201`, `304`, `404`

## PUT `/repos/{owner}/{repo}/issues/{index}/subscriptions/{user}`

- Summary: Subscribe user to issue
- Operation ID: `issueAddSubscription`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `user`
- Query params: none
- Body schema: none
- Responses: `200`, `201`, `304`, `404`

## GET `/repos/{owner}/{repo}/issues/{index}/timeline`

- Summary: List all comments and events on an issue
- Operation ID: `issueGetCommentsAndTimeline`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: `since`, `page`, `limit`, `before`
- Body schema: none
- Responses: `200`, `404`, `422`, `500`

## DELETE `/repos/{owner}/{repo}/issues/{index}/times`

- Summary: Reset a tracked time of an issue
- Operation ID: `issueResetTime`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `403`, `404`

## GET `/repos/{owner}/{repo}/issues/{index}/times`

- Summary: List an issue's tracked times
- Operation ID: `issueTrackedTimes`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: `user`, `since`, `before`, `page`, `limit`
- Body schema: none
- Responses: `200`, `403`, `404`, `422`

## POST `/repos/{owner}/{repo}/issues/{index}/times`

- Summary: Add tracked time to a issue
- Operation ID: `issueAddTime`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `AddTimeOption`
- Responses: `200`, `400`, `403`, `404`

## DELETE `/repos/{owner}/{repo}/issues/{index}/times/{id}`

- Summary: Delete specific tracked time
- Operation ID: `issueDeleteTime`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `id`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `403`, `404`

## GET `/repos/{owner}/{repo}/labels`

- Summary: Get all of a repository's labels
- Operation ID: `issueListLabels`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `sort`, `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/labels`

- Summary: Create a label
- Operation ID: `issueCreateLabel`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `CreateLabelOption`
- Responses: `201`, `404`, `422`

## DELETE `/repos/{owner}/{repo}/labels/{id}`

- Summary: Delete a label
- Operation ID: `issueDeleteLabel`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/repos/{owner}/{repo}/labels/{id}`

- Summary: Get a single label
- Operation ID: `issueGetLabel`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}/labels/{id}`

- Summary: Update a label
- Operation ID: `issueEditLabel`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: `EditLabelOption`
- Responses: `200`, `404`, `422`

## GET `/repos/{owner}/{repo}/milestones`

- Summary: Get all of a repository's opened milestones
- Operation ID: `issueGetMilestonesList`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `state`, `name`, `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/milestones`

- Summary: Create a milestone
- Operation ID: `issueCreateMilestone`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `CreateMilestoneOption`
- Responses: `201`, `404`

## DELETE `/repos/{owner}/{repo}/milestones/{id}`

- Summary: Delete a milestone
- Operation ID: `issueDeleteMilestone`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/repos/{owner}/{repo}/milestones/{id}`

- Summary: Get a milestone
- Operation ID: `issueGetMilestone`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}/milestones/{id}`

- Summary: Update a milestone
- Operation ID: `issueEditMilestone`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: `EditMilestoneOption`
- Responses: `200`, `404`
