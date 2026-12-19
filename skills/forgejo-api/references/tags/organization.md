# Tag: organization

- Operations: `69`

## POST `/org/{org}/repos`

- Summary: Create a repository in an organization
- Operation ID: `createOrgRepoDeprecated`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: none
- Body schema: `CreateRepoOption`
- Responses: `201`, `403`, `404`, `422`

## GET `/orgs`

- Summary: List all organizations
- Operation ID: `orgGetAll`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`

## POST `/orgs`

- Summary: Create an organization
- Operation ID: `orgCreate`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `CreateOrgOption`
- Responses: `201`, `403`, `422`

## DELETE `/orgs/{org}`

- Summary: Delete an organization
- Operation ID: `orgDelete`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/orgs/{org}`

- Summary: Get an organization
- Operation ID: `orgGet`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/orgs/{org}`

- Summary: Edit an organization
- Operation ID: `orgEdit`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: none
- Body schema: `EditOrgOption`
- Responses: `200`, `404`, `422`

## GET `/orgs/{org}/actions/runners`

- Summary: Get the organization's runners
- Operation ID: `getOrgRunners`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `visible`, `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `404`

## POST `/orgs/{org}/actions/runners`

- Summary: Register a new organization-level runner
- Operation ID: `registerOrgRunner`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: none
- Body schema: `RegisterRunnerOptions`
- Responses: `201`, `400`, `401`, `404`

## GET `/orgs/{org}/actions/runners/jobs`

- Summary: Search for organization's action jobs according filter conditions
- Operation ID: `orgSearchRunJobs`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `labels`
- Body schema: none
- Responses: `200`, `403`

## GET `/orgs/{org}/actions/runners/registration-token`

- Summary: Get the organization's runner registration token
- Operation ID: `orgGetRunnerRegistrationToken`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: none
- Body schema: none
- Responses: `200`

## DELETE `/orgs/{org}/actions/runners/{runner_id}`

- Summary: Delete a particular runner that belongs to the organization
- Operation ID: `deleteOrgRunner`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `runner_id`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `404`

## GET `/orgs/{org}/actions/runners/{runner_id}`

- Summary: Get a particular runner that belongs to the organization
- Operation ID: `getOrgRunner`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `runner_id`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `404`

## GET `/orgs/{org}/actions/secrets`

- Summary: List actions secrets of an organization
- Operation ID: `orgListActionsSecrets`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## DELETE `/orgs/{org}/actions/secrets/{secretname}`

- Summary: Delete a secret in an organization
- Operation ID: `deleteOrgSecret`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `secretname`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `404`

## PUT `/orgs/{org}/actions/secrets/{secretname}`

- Summary: Create or Update a secret value in an organization
- Operation ID: `updateOrgSecret`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `secretname`
- Query params: none
- Body schema: `CreateOrUpdateSecretOption`
- Responses: `201`, `204`, `400`, `404`

## GET `/orgs/{org}/actions/variables`

- Summary: List variables of an organization
- Operation ID: `getOrgVariablesList`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `404`

## DELETE `/orgs/{org}/actions/variables/{variablename}`

- Summary: Delete organization's variable by name
- Operation ID: `deleteOrgVariable`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `variablename`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `404`

## GET `/orgs/{org}/actions/variables/{variablename}`

- Summary: Get organization's variable by name
- Operation ID: `getOrgVariable`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `variablename`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `404`

## POST `/orgs/{org}/actions/variables/{variablename}`

- Summary: Create a new variable in organization
- Operation ID: `createOrgVariable`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `variablename`
- Query params: none
- Body schema: `CreateVariableOption`
- Responses: `201`, `204`, `400`, `404`

## PUT `/orgs/{org}/actions/variables/{variablename}`

- Summary: Update variable in organization
- Operation ID: `updateOrgVariable`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `variablename`
- Query params: none
- Body schema: `UpdateVariableOption`
- Responses: `201`, `204`, `400`, `404`

## GET `/orgs/{org}/activities/feeds`

- Summary: List an organization's activity feeds
- Operation ID: `orgListActivityFeeds`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `date`, `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## DELETE `/orgs/{org}/avatar`

- Summary: Delete an organization's avatar. It will be replaced by a default one
- Operation ID: `orgDeleteAvatar`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## POST `/orgs/{org}/avatar`

- Summary: Update an organization's avatar
- Operation ID: `orgUpdateAvatar`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: none
- Body schema: `UpdateUserAvatarOption`
- Responses: `204`, `404`

## PUT `/orgs/{org}/block/{username}`

- Summary: Blocks a user from the organization
- Operation ID: `orgBlockUser`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `username`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `422`

## GET `/orgs/{org}/hooks`

- Summary: List an organization's webhooks
- Operation ID: `orgListHooks`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## POST `/orgs/{org}/hooks`

- Summary: Create a hook
- Operation ID: `orgCreateHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: none
- Body schema: `CreateHookOption`
- Responses: `201`, `404`

## DELETE `/orgs/{org}/hooks/{id}`

- Summary: Delete a hook
- Operation ID: `orgDeleteHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `id`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/orgs/{org}/hooks/{id}`

- Summary: Get a hook
- Operation ID: `orgGetHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/orgs/{org}/hooks/{id}`

- Summary: Update a hook
- Operation ID: `orgEditHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `id`
- Query params: none
- Body schema: `EditHookOption`
- Responses: `200`, `404`

## GET `/orgs/{org}/labels`

- Summary: List an organization's labels
- Operation ID: `orgListLabels`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `sort`, `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## POST `/orgs/{org}/labels`

- Summary: Create a label for an organization
- Operation ID: `orgCreateLabel`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: none
- Body schema: `CreateLabelOption`
- Responses: `201`, `404`, `422`

## DELETE `/orgs/{org}/labels/{id}`

- Summary: Delete a label
- Operation ID: `orgDeleteLabel`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `id`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/orgs/{org}/labels/{id}`

- Summary: Get a single label
- Operation ID: `orgGetLabel`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/orgs/{org}/labels/{id}`

- Summary: Update a label
- Operation ID: `orgEditLabel`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `id`
- Query params: none
- Body schema: `EditLabelOption`
- Responses: `200`, `404`, `422`

## GET `/orgs/{org}/list_blocked`

- Summary: List the organization's blocked users
- Operation ID: `orgListBlockedUsers`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`

## GET `/orgs/{org}/members`

- Summary: List an organization's members
- Operation ID: `orgListMembers`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## DELETE `/orgs/{org}/members/{username}`

- Summary: Remove a member from an organization
- Operation ID: `orgDeleteMember`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `username`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/orgs/{org}/members/{username}`

- Summary: Check if a user is a member of an organization
- Operation ID: `orgIsMember`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `username`
- Query params: none
- Body schema: none
- Responses: `204`, `303`, `404`

## GET `/orgs/{org}/public_members`

- Summary: List an organization's public members
- Operation ID: `orgListPublicMembers`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## DELETE `/orgs/{org}/public_members/{username}`

- Summary: Conceal a user's membership
- Operation ID: `orgConcealMember`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `username`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## GET `/orgs/{org}/public_members/{username}`

- Summary: Check if a user is a public member of an organization
- Operation ID: `orgIsPublicMember`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `username`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## PUT `/orgs/{org}/public_members/{username}`

- Summary: Publicize a user's membership
- Operation ID: `orgPublicizeMember`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `username`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## GET `/orgs/{org}/quota`

- Summary: Get quota information for an organization
- Operation ID: `orgGetQuota`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: none
- Body schema: none
- Responses: `200`, `403`, `404`

## GET `/orgs/{org}/quota/artifacts`

- Summary: List the artifacts affecting the organization's quota
- Operation ID: `orgListQuotaArtifacts`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `403`, `404`

## GET `/orgs/{org}/quota/attachments`

- Summary: List the attachments affecting the organization's quota
- Operation ID: `orgListQuotaAttachments`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `403`, `404`

## GET `/orgs/{org}/quota/check`

- Summary: Check if the organization is over quota for a given subject
- Operation ID: `orgCheckQuota`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `subject`
- Body schema: none
- Responses: `200`, `403`, `404`, `422`

## GET `/orgs/{org}/quota/packages`

- Summary: List the packages affecting the organization's quota
- Operation ID: `orgListQuotaPackages`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `403`, `404`

## POST `/orgs/{org}/rename`

- Summary: Rename an organization
- Operation ID: `renameOrg`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: none
- Body schema: `RenameOrgOption`
- Responses: `204`, `403`, `422`

## GET `/orgs/{org}/repos`

- Summary: List an organization's repos
- Operation ID: `orgListRepos`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## POST `/orgs/{org}/repos`

- Summary: Create a repository in an organization
- Operation ID: `createOrgRepo`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: none
- Body schema: `CreateRepoOption`
- Responses: `201`, `400`, `403`, `404`

## GET `/orgs/{org}/teams`

- Summary: List an organization's teams
- Operation ID: `orgListTeams`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## POST `/orgs/{org}/teams`

- Summary: Create a team
- Operation ID: `orgCreateTeam`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: none
- Body schema: `CreateTeamOption`
- Responses: `201`, `404`, `422`

## GET `/orgs/{org}/teams/search`

- Summary: Search for teams within an organization
- Operation ID: `teamSearch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`
- Query params: `q`, `include_desc`, `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## PUT `/orgs/{org}/unblock/{username}`

- Summary: Unblock a user from the organization
- Operation ID: `orgUnblockUser`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `org`, `username`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `422`

## DELETE `/teams/{id}`

- Summary: Delete a team
- Operation ID: `orgDeleteTeam`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/teams/{id}`

- Summary: Get a team
- Operation ID: `orgGetTeam`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/teams/{id}`

- Summary: Edit a team
- Operation ID: `orgEditTeam`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: `EditTeamOption`
- Responses: `200`, `404`

## GET `/teams/{id}/activities/feeds`

- Summary: List a team's activity feeds
- Operation ID: `orgListTeamActivityFeeds`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: `date`, `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## GET `/teams/{id}/members`

- Summary: List a team's members
- Operation ID: `orgListTeamMembers`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## DELETE `/teams/{id}/members/{username}`

- Summary: Remove a team member
- Operation ID: `orgRemoveTeamMember`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`, `username`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/teams/{id}/members/{username}`

- Summary: List a particular member of team
- Operation ID: `orgListTeamMember`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`, `username`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PUT `/teams/{id}/members/{username}`

- Summary: Add a team member
- Operation ID: `orgAddTeamMember`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`, `username`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `409`

## GET `/teams/{id}/repos`

- Summary: List a team's repos
- Operation ID: `orgListTeamRepos`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## DELETE `/teams/{id}/repos/{org}/{repo}`

- Summary: Remove a repository from a team
- Operation ID: `orgRemoveTeamRepository`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`, `org`, `repo`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## GET `/teams/{id}/repos/{org}/{repo}`

- Summary: List a particular repo of team
- Operation ID: `orgListTeamRepo`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`, `org`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PUT `/teams/{id}/repos/{org}/{repo}`

- Summary: Add a repository to a team
- Operation ID: `orgAddTeamRepository`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`, `org`, `repo`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## GET `/user/orgs`

- Summary: List the current user's organizations
- Operation ID: `orgListCurrentUserOrgs`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `401`, `403`, `404`

## GET `/users/{username}/orgs`

- Summary: List a user's organizations
- Operation ID: `orgListUserOrgs`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## GET `/users/{username}/orgs/{org}/permissions`

- Summary: Get user permissions in organization
- Operation ID: `orgGetUserPermissions`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `username`, `org`
- Query params: none
- Body schema: none
- Responses: `200`, `403`, `404`
