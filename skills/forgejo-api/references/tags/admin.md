# Tag: admin

- Operations: `51`

## GET `/admin/actions/runners`

- Summary: Get all runners, no matter whether they are global runners or scoped to an organization, user, or repository
- Operation ID: `getAdminRunners`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `visible`, `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `404`

## POST `/admin/actions/runners`

- Summary: Register a new global runner
- Operation ID: `registerAdminRunner`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `RegisterRunnerOptions`
- Responses: `201`, `400`, `401`, `404`

## GET `/admin/actions/runners/jobs`

- Summary: Get action run jobs
- Operation ID: `adminGetActionRunJobs`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `labels`
- Body schema: none
- Responses: `200`, `403`

## GET `/admin/actions/runners/registration-token`

- Summary: Get a runner registration token for registering global runners
- Operation ID: `adminGetRunnerRegistrationToken`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`

## DELETE `/admin/actions/runners/{runner_id}`

- Summary: Delete a particular runner, no matter whether it is a global runner or scoped to an organization, user, or repository
- Operation ID: `deleteAdminRunner`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `runner_id`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `404`

## GET `/admin/actions/runners/{runner_id}`

- Summary: Get a particular runner, no matter whether it is a global runner or scoped to an organization, user, or repository
- Operation ID: `getAdminRunner`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `runner_id`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `404`

## GET `/admin/cron`

- Summary: List cron tasks
- Operation ID: `adminCronList`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `403`

## POST `/admin/cron/{task}`

- Summary: Run cron task
- Operation ID: `adminCronRun`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `task`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/admin/emails`

- Summary: List all users' email addresses
- Operation ID: `adminGetAllEmails`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `403`

## GET `/admin/emails/search`

- Summary: Search users' email addresses
- Operation ID: `adminSearchEmails`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `q`, `page`, `limit`
- Body schema: none
- Responses: `200`, `403`

## GET `/admin/hooks`

- Summary: List global (system) webhooks
- Operation ID: `adminListHooks`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`

## POST `/admin/hooks`

- Summary: Create a hook
- Operation ID: `adminCreateHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `CreateHookOption`
- Responses: `201`

## DELETE `/admin/hooks/{id}`

- Summary: Delete a hook
- Operation ID: `adminDeleteHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: none
- Responses: `204`

## GET `/admin/hooks/{id}`

- Summary: Get a hook
- Operation ID: `adminGetHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: none
- Responses: `200`

## PATCH `/admin/hooks/{id}`

- Summary: Update a hook
- Operation ID: `adminEditHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: `EditHookOption`
- Responses: `200`

## GET `/admin/orgs`

- Summary: List all organizations
- Operation ID: `adminGetAllOrgs`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `403`

## GET `/admin/quota/groups`

- Summary: List the available quota groups
- Operation ID: `adminListQuotaGroups`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`, `403`

## POST `/admin/quota/groups`

- Summary: Create a new quota group
- Operation ID: `adminCreateQuotaGroup`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `CreateQuotaGroupOptions`
- Responses: `201`, `400`, `403`, `409`, `422`

## DELETE `/admin/quota/groups/{quotagroup}`

- Summary: Delete a quota group
- Operation ID: `adminDeleteQuotaGroup`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `quotagroup`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `403`, `404`

## GET `/admin/quota/groups/{quotagroup}`

- Summary: Get information about the quota group
- Operation ID: `adminGetQuotaGroup`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `quotagroup`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `403`, `404`

## DELETE `/admin/quota/groups/{quotagroup}/rules/{quotarule}`

- Summary: Removes a rule from a quota group
- Operation ID: `adminRemoveRuleFromQuotaGroup`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `quotagroup`, `quotarule`
- Query params: none
- Body schema: none
- Responses: `201`, `400`, `403`, `404`

## PUT `/admin/quota/groups/{quotagroup}/rules/{quotarule}`

- Summary: Adds a rule to a quota group
- Operation ID: `adminAddRuleToQuotaGroup`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `quotagroup`, `quotarule`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `403`, `404`, `409`, `422`

## GET `/admin/quota/groups/{quotagroup}/users`

- Summary: List users in a quota group
- Operation ID: `adminListUsersInQuotaGroup`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `quotagroup`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `403`, `404`

## DELETE `/admin/quota/groups/{quotagroup}/users/{username}`

- Summary: Remove a user from a quota group
- Operation ID: `adminRemoveUserFromQuotaGroup`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `quotagroup`, `username`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `403`, `404`

## PUT `/admin/quota/groups/{quotagroup}/users/{username}`

- Summary: Add a user to a quota group
- Operation ID: `adminAddUserToQuotaGroup`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `quotagroup`, `username`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `403`, `404`, `409`, `422`

## GET `/admin/quota/rules`

- Summary: List the available quota rules
- Operation ID: `adminListQuotaRules`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`, `403`

## POST `/admin/quota/rules`

- Summary: Create a new quota rule
- Operation ID: `adminCreateQuotaRule`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `CreateQuotaRuleOptions`
- Responses: `201`, `400`, `403`, `409`, `422`

## DELETE `/admin/quota/rules/{quotarule}`

- Summary: Deletes a quota rule
- Operation ID: `adminDeleteQuotaRule`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `quotarule`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `403`, `404`

## GET `/admin/quota/rules/{quotarule}`

- Summary: Get information about a quota rule
- Operation ID: `adminGetQuotaRule`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `quotarule`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `403`, `404`

## PATCH `/admin/quota/rules/{quotarule}`

- Summary: Change an existing quota rule
- Operation ID: `adminEditQuotaRule`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `quotarule`
- Query params: none
- Body schema: `EditQuotaRuleOptions`
- Responses: `200`, `400`, `403`, `404`, `422`

## GET `/admin/runners/jobs`

- Summary: Search action jobs according to filter conditions
- Operation ID: `adminSearchRunJobs`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `labels`
- Body schema: none
- Responses: `200`, `403`

## GET `/admin/runners/registration-token`

- Summary: Get a runner registration token for registering global runners
- Operation ID: `adminGetRegistrationToken`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`

## GET `/admin/unadopted`

- Summary: List unadopted repositories
- Operation ID: `adminUnadoptedList`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`, `pattern`
- Body schema: none
- Responses: `200`, `403`

## DELETE `/admin/unadopted/{owner}/{repo}`

- Summary: Delete unadopted files
- Operation ID: `adminDeleteUnadoptedRepository`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `204`, `403`

## POST `/admin/unadopted/{owner}/{repo}`

- Summary: Adopt unadopted files as a repository
- Operation ID: `adminAdoptRepository`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## GET `/admin/users`

- Summary: Search users according filter conditions
- Operation ID: `adminSearchUsers`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `source_id`, `login_name`, `is_2fa_enabled`, `sort`, `page`, `limit`
- Body schema: none
- Responses: `200`, `403`

## POST `/admin/users`

- Summary: Create a user account
- Operation ID: `adminCreateUser`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `CreateUserOption`
- Responses: `201`, `400`, `403`, `422`

## DELETE `/admin/users/{username}`

- Summary: Delete user account
- Operation ID: `adminDeleteUser`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: `purge`
- Body schema: none
- Responses: `204`, `403`, `404`, `422`

## PATCH `/admin/users/{username}`

- Summary: Edit an existing user
- Operation ID: `adminEditUser`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: `EditUserOption`
- Responses: `200`, `400`, `403`, `422`

## DELETE `/admin/users/{username}/emails`

- Summary: Delete email addresses from a user's account
- Operation ID: `adminDeleteUserEmails`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: `DeleteEmailOption`
- Responses: `204`, `403`, `422`

## GET `/admin/users/{username}/emails`

- Summary: List all email addresses for a user
- Operation ID: `adminListUserEmails`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: none
- Responses: `200`, `403`, `404`

## POST `/admin/users/{username}/keys`

- Summary: Add an SSH public key to user's account
- Operation ID: `adminCreatePublicKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: `CreateKeyOption`
- Responses: `201`, `403`, `422`

## DELETE `/admin/users/{username}/keys/{id}`

- Summary: Remove a public key from user's account
- Operation ID: `adminDeleteUserPublicKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`, `id`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## POST `/admin/users/{username}/orgs`

- Summary: Create an organization
- Operation ID: `adminCreateOrg`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: `CreateOrgOption`
- Responses: `201`, `403`, `422`

## GET `/admin/users/{username}/quota`

- Summary: Get the user's quota info
- Operation ID: `adminGetUserQuota`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `403`, `404`, `422`

## POST `/admin/users/{username}/quota/groups`

- Summary: Set the user's quota groups to a given list.
- Operation ID: `adminSetUserQuotaGroups`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: `SetUserQuotaGroupsOptions`
- Responses: `204`, `400`, `403`, `404`, `422`

## POST `/admin/users/{username}/rename`

- Summary: Rename a user
- Operation ID: `adminRenameUser`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: `RenameUserOption`
- Responses: `204`, `403`, `422`

## POST `/admin/users/{username}/repos`

- Summary: Create a repository on behalf of a user
- Operation ID: `adminCreateRepo`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: `CreateRepoOption`
- Responses: `201`, `400`, `403`, `404`, `409`, `422`

## GET `/admin/users/{username}/tokens`

- Summary: List the specified user's access tokens
- Operation ID: `adminListUserAccessTokens`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `403`, `404`

## POST `/admin/users/{username}/tokens`

- Summary: Create an access token for the specified user
- Operation ID: `adminCreateUserAccessToken`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: `CreateAccessTokenOption`
- Responses: `201`, `400`, `403`, `404`

## DELETE `/admin/users/{username}/tokens/{token}`

- Summary: Delete an access token for the specified user
- Operation ID: `adminDeleteUserAccessToken`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`, `token`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`, `422`
