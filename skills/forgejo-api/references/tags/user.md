# Tag: user

- Operations: `81`

## GET `/user`

- Summary: Get the authenticated user
- Operation ID: `userGetCurrent`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`, `401`, `403`

## GET `/user/actions/runners`

- Summary: Get the user's runners
- Operation ID: `getUserRunners`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `visible`, `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `401`, `404`

## POST `/user/actions/runners`

- Summary: Register a new user-level runner
- Operation ID: `registerUserRunner`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `RegisterRunnerOptions`
- Responses: `201`, `400`, `401`, `404`

## GET `/user/actions/runners/jobs`

- Summary: Search for user's action jobs according filter conditions
- Operation ID: `userSearchRunJobs`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `labels`
- Body schema: none
- Responses: `200`, `401`, `403`

## GET `/user/actions/runners/registration-token`

- Summary: Get the user's runner registration token
- Operation ID: `userGetRunnerRegistrationToken`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`, `401`, `403`

## DELETE `/user/actions/runners/{runner_id}`

- Summary: Delete a particular user-level runner
- Operation ID: `deleteUserRunner`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `runner_id`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `401`, `404`

## GET `/user/actions/runners/{runner_id}`

- Summary: Get a particular runner that belongs to the user
- Operation ID: `getUserRunner`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `runner_id`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `401`, `404`

## GET `/user/actions/secrets`

- Summary: List actions secrets of the current user
- Operation ID: `userListActionsSecrets`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `404`

## DELETE `/user/actions/secrets/{secretname}`

- Summary: Delete a secret in a user scope
- Operation ID: `deleteUserSecret`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `secretname`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `401`, `403`, `404`

## PUT `/user/actions/secrets/{secretname}`

- Summary: Create or Update a secret value in a user scope
- Operation ID: `updateUserSecret`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `secretname`
- Query params: none
- Body schema: `CreateOrUpdateSecretOption`
- Responses: `201`, `204`, `400`, `401`, `403`, `404`

## GET `/user/actions/variables`

- Summary: Get the user-level list of variables which is created by current doer
- Operation ID: `getUserVariablesList`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `401`, `403`, `404`

## DELETE `/user/actions/variables/{variablename}`

- Summary: Delete a user-level variable which is created by current doer
- Operation ID: `deleteUserVariable`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `variablename`
- Query params: none
- Body schema: none
- Responses: `201`, `204`, `400`, `401`, `403`, `404`

## GET `/user/actions/variables/{variablename}`

- Summary: Get a user-level variable which is created by current doer
- Operation ID: `getUserVariable`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `variablename`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `401`, `403`, `404`

## POST `/user/actions/variables/{variablename}`

- Summary: Create a user-level variable
- Operation ID: `createUserVariable`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `variablename`
- Query params: none
- Body schema: `CreateVariableOption`
- Responses: `201`, `204`, `400`, `401`, `403`, `404`

## PUT `/user/actions/variables/{variablename}`

- Summary: Update a user-level variable which is created by current doer
- Operation ID: `updateUserVariable`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `variablename`
- Query params: none
- Body schema: `UpdateVariableOption`
- Responses: `201`, `204`, `400`, `401`, `403`, `404`

## POST `/user/activitypub/follow`

- Summary: Follow a remote activitypub account
- Operation ID: `userCurrentActivityPubFollow`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `APRemoteFollowOption`
- Responses: `204`, `401`, `403`, `404`

## GET `/user/applications/oauth2`

- Summary: List the authenticated user's oauth2 applications
- Operation ID: `userGetOAuth2Applications`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`

## POST `/user/applications/oauth2`

- Summary: Creates a new OAuth2 application
- Operation ID: `userCreateOAuth2Application`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `CreateOAuth2ApplicationOptions`
- Responses: `201`, `400`, `401`, `403`

## DELETE `/user/applications/oauth2/{id}`

- Summary: Delete an OAuth2 application
- Operation ID: `userDeleteOAuth2Application`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: none
- Responses: `204`, `401`, `403`, `404`

## GET `/user/applications/oauth2/{id}`

- Summary: Get an OAuth2 application
- Operation ID: `userGetOAuth2Application`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: none
- Responses: `200`, `401`, `403`, `404`

## PATCH `/user/applications/oauth2/{id}`

- Summary: Update an OAuth2 application, this includes regenerating the client secret
- Operation ID: `userUpdateOAuth2Application`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: `CreateOAuth2ApplicationOptions`
- Responses: `200`, `401`, `403`, `404`

## DELETE `/user/avatar`

- Summary: Delete avatar of the current user. It will be replaced by a default one
- Operation ID: `userDeleteAvatar`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `204`, `401`, `403`

## POST `/user/avatar`

- Summary: Update avatar of the current user
- Operation ID: `userUpdateAvatar`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `UpdateUserAvatarOption`
- Responses: `204`, `401`, `403`

## PUT `/user/block/{username}`

- Summary: Blocks a user from the doer
- Operation ID: `userBlockUser`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: none
- Responses: `204`, `401`, `403`, `404`, `422`

## DELETE `/user/emails`

- Summary: Delete email addresses from the current user's account
- Operation ID: `userDeleteEmail`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `DeleteEmailOption`
- Responses: `204`, `401`, `403`, `404`

## GET `/user/emails`

- Summary: List all email addresses of the current user
- Operation ID: `userListEmails`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`, `401`, `403`

## POST `/user/emails`

- Summary: Add an email addresses to the current user's account
- Operation ID: `userAddEmail`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `CreateEmailOption`
- Responses: `201`, `401`, `403`, `422`

## GET `/user/followers`

- Summary: List the authenticated user's followers
- Operation ID: `userCurrentListFollowers`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`

## GET `/user/following`

- Summary: List the users that the authenticated user is following
- Operation ID: `userCurrentListFollowing`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`

## DELETE `/user/following/{username}`

- Summary: Unfollow a user
- Operation ID: `userCurrentDeleteFollow`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: none
- Responses: `204`, `401`, `403`, `404`

## GET `/user/following/{username}`

- Summary: Check whether a user is followed by the authenticated user
- Operation ID: `userCurrentCheckFollowing`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: none
- Responses: `204`, `401`, `403`, `404`

## PUT `/user/following/{username}`

- Summary: Follow a user
- Operation ID: `userCurrentPutFollow`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: none
- Responses: `204`, `401`, `403`, `404`

## GET `/user/gpg_key_token`

- Summary: Get a Token to verify
- Operation ID: `getVerificationToken`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`, `401`, `403`, `404`

## POST `/user/gpg_key_verify`

- Summary: Verify a GPG key
- Operation ID: `userVerifyGPGKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `VerifyGPGKeyOption`
- Responses: `201`, `401`, `403`, `404`, `422`

## GET `/user/gpg_keys`

- Summary: List the authenticated user's GPG keys
- Operation ID: `userCurrentListGPGKeys`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`

## POST `/user/gpg_keys`

- Summary: Add a GPG public key to current user's account
- Operation ID: `userCurrentPostGPGKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `CreateGPGKeyOption`
- Responses: `201`, `401`, `403`, `404`, `422`

## DELETE `/user/gpg_keys/{id}`

- Summary: Remove a GPG public key from current user's account
- Operation ID: `userCurrentDeleteGPGKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: none
- Responses: `204`, `401`, `403`, `404`

## GET `/user/gpg_keys/{id}`

- Summary: Get a GPG key
- Operation ID: `userCurrentGetGPGKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: none
- Responses: `200`, `401`, `403`, `404`

## GET `/user/hooks`

- Summary: List the authenticated user's webhooks
- Operation ID: `userListHooks`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`

## POST `/user/hooks`

- Summary: Create a hook
- Operation ID: `userCreateHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `CreateHookOption`
- Responses: `201`, `401`, `403`

## DELETE `/user/hooks/{id}`

- Summary: Delete a hook
- Operation ID: `userDeleteHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: none
- Responses: `204`, `401`, `403`

## GET `/user/hooks/{id}`

- Summary: Get a hook
- Operation ID: `userGetHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: none
- Responses: `200`, `401`, `403`

## PATCH `/user/hooks/{id}`

- Summary: Update a hook
- Operation ID: `userEditHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: `EditHookOption`
- Responses: `200`, `401`, `403`

## GET `/user/keys`

- Summary: List the authenticated user's public keys
- Operation ID: `userCurrentListKeys`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `fingerprint`, `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`

## POST `/user/keys`

- Summary: Create a public key
- Operation ID: `userCurrentPostKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `CreateKeyOption`
- Responses: `201`, `401`, `403`, `422`

## DELETE `/user/keys/{id}`

- Summary: Delete a public key
- Operation ID: `userCurrentDeleteKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: none
- Responses: `204`, `401`, `403`, `404`

## GET `/user/keys/{id}`

- Summary: Get a public key
- Operation ID: `userCurrentGetKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: none
- Responses: `200`, `401`, `403`, `404`

## GET `/user/list_blocked`

- Summary: List the authenticated user's blocked users
- Operation ID: `userListBlockedUsers`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`

## GET `/user/quota`

- Summary: Get quota information for the authenticated user
- Operation ID: `userGetQuota`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`, `401`, `403`

## GET `/user/quota/artifacts`

- Summary: List the artifacts affecting the authenticated user's quota
- Operation ID: `userListQuotaArtifacts`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`

## GET `/user/quota/attachments`

- Summary: List the attachments affecting the authenticated user's quota
- Operation ID: `userListQuotaAttachments`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`

## GET `/user/quota/check`

- Summary: Check if the authenticated user is over quota for a given subject
- Operation ID: `userCheckQuota`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `subject`
- Body schema: none
- Responses: `200`, `401`, `403`, `422`

## GET `/user/quota/packages`

- Summary: List the packages affecting the authenticated user's quota
- Operation ID: `userListQuotaPackages`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`

## GET `/user/repos`

- Summary: List the repos that the authenticated user owns
- Operation ID: `userCurrentListRepos`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`, `order_by`
- Body schema: none
- Responses: `200`, `401`, `403`, `422`

## POST `/user/repos`

- Summary: Create a repository
- Operation ID: `createCurrentUserRepo`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `CreateRepoOption`
- Responses: `201`, `400`, `401`, `403`, `409`, `413`, `422`

## GET `/user/settings`

- Summary: Get current user's account settings
- Operation ID: `getUserSettings`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`, `401`, `403`

## PATCH `/user/settings`

- Summary: Update settings in current user's account
- Operation ID: `updateUserSettings`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `UserSettingsOptions`
- Responses: `200`, `401`, `403`

## GET `/user/starred`

- Summary: The repos that the authenticated user has starred
- Operation ID: `userCurrentListStarred`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`

## DELETE `/user/starred/{owner}/{repo}`

- Summary: Unstar the given repo
- Operation ID: `userCurrentDeleteStar`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `204`, `401`, `403`, `404`

## GET `/user/starred/{owner}/{repo}`

- Summary: Whether the authenticated is starring the repo
- Operation ID: `userCurrentCheckStarring`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `204`, `401`, `403`, `404`

## PUT `/user/starred/{owner}/{repo}`

- Summary: Star the given repo
- Operation ID: `userCurrentPutStar`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `204`, `401`, `403`, `404`

## GET `/user/stopwatches`

- Summary: Get list of all existing stopwatches
- Operation ID: `userGetStopWatches`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`

## GET `/user/subscriptions`

- Summary: List repositories watched by the authenticated user
- Operation ID: `userCurrentListSubscriptions`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`

## GET `/user/teams`

- Summary: List all the teams a user belongs to
- Operation ID: `userListTeams`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`

## GET `/user/times`

- Summary: List the current user's tracked times
- Operation ID: `userCurrentTrackedTimes`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`, `since`, `before`
- Body schema: none
- Responses: `200`, `401`, `403`

## PUT `/user/unblock/{username}`

- Summary: Unblocks a user from the doer
- Operation ID: `userUnblockUser`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: none
- Responses: `204`, `401`, `403`, `404`, `422`

## GET `/users/search`

- Summary: Search for users
- Operation ID: `userSearch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `q`, `uid`, `sort`, `page`, `limit`
- Body schema: none
- Responses: `200`

## GET `/users/{username}`

- Summary: Get a user
- Operation ID: `userGet`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/users/{username}/activities/feeds`

- Summary: List a user's activity feeds
- Operation ID: `userListActivityFeeds`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: `only-performed-by`, `date`, `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## GET `/users/{username}/followers`

- Summary: List the given user's followers
- Operation ID: `userListFollowers`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## GET `/users/{username}/following`

- Summary: List the users that the given user is following
- Operation ID: `userListFollowing`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## GET `/users/{username}/following/{target}`

- Summary: Check if one user is following another user
- Operation ID: `userCheckFollowing`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`, `target`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/users/{username}/gpg_keys`

- Summary: List the given user's GPG keys
- Operation ID: `userListGPGKeys`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## GET `/users/{username}/heatmap`

- Summary: Get a user's heatmap
- Operation ID: `userGetHeatmapData`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/users/{username}/keys`

- Summary: List the given user's public keys
- Operation ID: `userListKeys`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: `fingerprint`, `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## GET `/users/{username}/repos`

- Summary: List the repos owned by the given user
- Operation ID: `userListRepos`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## GET `/users/{username}/starred`

- Summary: The repos that the given user has starred
- Operation ID: `userListStarred`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## GET `/users/{username}/subscriptions`

- Summary: List the repositories watched by a user
- Operation ID: `userListSubscriptions`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## GET `/users/{username}/tokens`

- Summary: List the specified user's access tokens
- Operation ID: `userGetTokens`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `403`, `404`

## POST `/users/{username}/tokens`

- Summary: Generate an access token for the specified user
- Operation ID: `userCreateToken`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: none
- Body schema: `CreateAccessTokenOption`
- Responses: `201`, `400`, `403`, `404`

## DELETE `/users/{username}/tokens/{token}`

- Summary: Delete an access token from the specified user's account
- Operation ID: `userDeleteAccessToken`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`, `token`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`, `422`
