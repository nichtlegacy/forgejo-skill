# Tag: repository

- Operations: `201`

## POST `/repos/migrate`

- Summary: Migrate a remote git repository
- Operation ID: `repoMigrate`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `MigrateRepoOptions`
- Responses: `201`, `403`, `409`, `413`, `422`

## GET `/repos/search`

- Summary: Search for repositories
- Operation ID: `repoSearch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `q`, `topic`, `includeDesc`, `uid`, `priority_owner_id`, `team_id`, `starredBy`, `private`, `is_private`, `template`, `archived`, `mode`, `exclusive`, `sort`, `order`, `page`, `limit`
- Body schema: none
- Responses: `200`, `422`

## DELETE `/repos/{owner}/{repo}`

- Summary: Delete a repository
- Operation ID: `repoDelete`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## GET `/repos/{owner}/{repo}`

- Summary: Get a repository
- Operation ID: `repoGet`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}`

- Summary: Edit a repository's properties. Only fields that are set will be changed.
- Operation ID: `repoEdit`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `EditRepoOption`
- Responses: `200`, `403`, `404`, `422`

## GET `/repos/{owner}/{repo}/actions/artifacts`

- Summary: List a repository's artifacts
- Operation ID: `ListActionArtifacts`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `name`, `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `403`

## DELETE `/repos/{owner}/{repo}/actions/artifacts/{artifact_id}`

- Summary: Mark an artifact for deletion
- Operation ID: `DeleteActionArtifact`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `artifact_id`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `403`, `404`

## GET `/repos/{owner}/{repo}/actions/artifacts/{artifact_id}`

- Summary: Get an artifact by ID
- Operation ID: `GetActionArtifact`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `artifact_id`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `403`, `404`

## GET `/repos/{owner}/{repo}/actions/artifacts/{artifact_id}/zip`

- Summary: Download an artifact
- Operation ID: `DownloadActionArtifact`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `artifact_id`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `403`, `404`

## GET `/repos/{owner}/{repo}/actions/jobs/{job_id}`

- Summary: Get a single workflow run job, including its step list
- Operation ID: `repoGetActionJob`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `job_id`
- Query params: none
- Body schema: none
- Responses: `200`, `401`, `403`, `404`

## GET `/repos/{owner}/{repo}/actions/jobs/{job_id}/logs`

- Summary: Download the plaintext logs of an action job
- Operation ID: `repoGetActionJobLogs`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `job_id`
- Query params: `attempt`, `step`, `q`, `qi`, `format`
- Body schema: none
- Responses: `200`, `206`, `401`, `403`, `404`

## POST `/repos/{owner}/{repo}/actions/jobs/{job_id}/rerun`

- Summary: Rerun a completed workflow job and its dependent jobs
- Operation ID: `repoRerunActionJob`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `job_id`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `403`, `404`

## GET `/repos/{owner}/{repo}/actions/runners`

- Summary: Get runners belonging to the repository
- Operation ID: `getRepoRunners`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `visible`, `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `404`

## POST `/repos/{owner}/{repo}/actions/runners`

- Summary: Register a new repository-level runner
- Operation ID: `registerRepoRunner`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `RegisterRunnerOptions`
- Responses: `201`, `400`, `401`, `404`

## GET `/repos/{owner}/{repo}/actions/runners/jobs`

- Summary: Search for repository's action jobs according filter conditions
- Operation ID: `repoSearchRunJobs`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `labels`
- Body schema: none
- Responses: `200`, `403`

## GET `/repos/{owner}/{repo}/actions/runners/registration-token`

- Summary: Get a repository's runner registration token
- Operation ID: `repoGetRunnerRegistrationToken`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`

## DELETE `/repos/{owner}/{repo}/actions/runners/{runner_id}`

- Summary: Delete a particular runner that belongs to a repository
- Operation ID: `deleteRepoRunner`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `runner_id`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `404`

## GET `/repos/{owner}/{repo}/actions/runners/{runner_id}`

- Summary: Get a particular runner that belongs to the repository
- Operation ID: `getRepoRunner`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `runner_id`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `404`

## GET `/repos/{owner}/{repo}/actions/runs`

- Summary: List a repository's action runs
- Operation ID: `ListActionRuns`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `page`, `limit`, `event`, `status`, `run_number`, `head_sha`, `ref`, `workflow_id`
- Body schema: none
- Responses: `200`, `400`, `403`

## DELETE `/repos/{owner}/{repo}/actions/runs/{run_id}`

- Summary: Delete a completed workflow run.
- Operation ID: `DeleteActionRun`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `run_id`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `403`, `404`

## GET `/repos/{owner}/{repo}/actions/runs/{run_id}`

- Summary: Get an action run
- Operation ID: `ActionRun`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `run_id`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `403`, `404`

## GET `/repos/{owner}/{repo}/actions/runs/{run_id}/artifacts`

- Summary: List artifacts of a workflow run
- Operation ID: `ListActionRunArtifacts`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `run_id`
- Query params: `name`, `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `403`, `404`

## POST `/repos/{owner}/{repo}/actions/runs/{run_id}/cancel`

- Summary: Cancel a pending or running workflow run.
- Operation ID: `CancelActionRun`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `run_id`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## GET `/repos/{owner}/{repo}/actions/runs/{run_id}/jobs`

- Summary: List jobs of a workflow run
- Operation ID: `ListActionRunJobs`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `run_id`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `403`, `404`

## GET `/repos/{owner}/{repo}/actions/runs/{run_id}/logs`

- Summary: Download a ZIP of plaintext logs for every job in an action run
- Operation ID: `repoGetActionRunLogs`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `run_id`
- Query params: none
- Body schema: none
- Responses: `200`, `401`, `403`, `404`

## POST `/repos/{owner}/{repo}/actions/runs/{run_id}/rerun`

- Summary: Rerun a finished (succeeded, failed, cancelled or skipped) workflow run.
- Operation ID: `RerunActionRun`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `run_id`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `403`, `404`

## GET `/repos/{owner}/{repo}/actions/secrets`

- Summary: List an repo's actions secrets
- Operation ID: `repoListActionsSecrets`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## DELETE `/repos/{owner}/{repo}/actions/secrets/{secretname}`

- Summary: Delete a secret in a repository
- Operation ID: `deleteRepoSecret`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `secretname`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `404`

## PUT `/repos/{owner}/{repo}/actions/secrets/{secretname}`

- Summary: Create or Update a secret value in a repository
- Operation ID: `updateRepoSecret`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `secretname`
- Query params: none
- Body schema: `CreateOrUpdateSecretOption`
- Responses: `201`, `204`, `400`, `404`

## GET `/repos/{owner}/{repo}/actions/tasks`

- Summary: List a repository's action tasks
- Operation ID: `ListActionTasks`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `page`, `limit`, `status`
- Body schema: none
- Responses: `200`, `400`, `403`, `404`, `409`, `422`

## GET `/repos/{owner}/{repo}/actions/variables`

- Summary: Get repo-level variables list
- Operation ID: `getRepoVariablesList`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `404`

## DELETE `/repos/{owner}/{repo}/actions/variables/{variablename}`

- Summary: Delete a repo-level variable
- Operation ID: `deleteRepoVariable`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `variablename`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `404`

## GET `/repos/{owner}/{repo}/actions/variables/{variablename}`

- Summary: Get a repo-level variable
- Operation ID: `getRepoVariable`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `variablename`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `404`

## POST `/repos/{owner}/{repo}/actions/variables/{variablename}`

- Summary: Create a repo-level variable
- Operation ID: `createRepoVariable`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `variablename`
- Query params: none
- Body schema: `CreateVariableOption`
- Responses: `201`, `204`, `400`, `404`

## PUT `/repos/{owner}/{repo}/actions/variables/{variablename}`

- Summary: Update a repo-level variable
- Operation ID: `updateRepoVariable`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `variablename`
- Query params: none
- Body schema: `UpdateVariableOption`
- Responses: `201`, `204`, `400`, `404`

## POST `/repos/{owner}/{repo}/actions/workflows/{workflowfilename}/dispatches`

- Summary: Dispatches a workflow
- Operation ID: `DispatchWorkflow`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `workflowfilename`
- Query params: none
- Body schema: `DispatchWorkflowOption`
- Responses: `201`, `204`, `400`, `404`

## GET `/repos/{owner}/{repo}/activities/feeds`

- Summary: List a repository's activity feeds
- Operation ID: `repoListActivityFeeds`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `date`, `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/archive/{archive}`

- Summary: Get an archive of a repository
- Operation ID: `repoGetArchive`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `archive`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/assignees`

- Summary: Return all users that have write access and can be assigned to issues
- Operation ID: `repoGetAssignees`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## DELETE `/repos/{owner}/{repo}/avatar`

- Summary: Delete a repository's avatar
- Operation ID: `repoDeleteAvatar`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## POST `/repos/{owner}/{repo}/avatar`

- Summary: Update a repository's avatar
- Operation ID: `repoUpdateAvatar`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `UpdateRepoAvatarOption`
- Responses: `204`, `404`

## GET `/repos/{owner}/{repo}/branch_protections`

- Summary: List branch protections for a repository
- Operation ID: `repoListBranchProtection`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`

## POST `/repos/{owner}/{repo}/branch_protections`

- Summary: Create a branch protections for a repository
- Operation ID: `repoCreateBranchProtection`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `CreateBranchProtectionOption`
- Responses: `201`, `403`, `404`, `422`, `423`

## DELETE `/repos/{owner}/{repo}/branch_protections/{name}`

- Summary: Delete a specific branch protection for the repository
- Operation ID: `repoDeleteBranchProtection`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `name`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/repos/{owner}/{repo}/branch_protections/{name}`

- Summary: Get a specific branch protection for the repository
- Operation ID: `repoGetBranchProtection`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `name`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}/branch_protections/{name}`

- Summary: Edit a branch protections for a repository. Only fields that are set will be changed
- Operation ID: `repoEditBranchProtection`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `name`
- Query params: none
- Body schema: `EditBranchProtectionOption`
- Responses: `200`, `404`, `422`, `423`

## GET `/repos/{owner}/{repo}/branches`

- Summary: List a repository's branches
- Operation ID: `repoListBranches`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`

## POST `/repos/{owner}/{repo}/branches`

- Summary: Create a branch
- Operation ID: `repoCreateBranch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `CreateBranchRepoOption`
- Responses: `201`, `403`, `404`, `409`, `413`, `423`

## DELETE `/repos/{owner}/{repo}/branches/{branch}`

- Summary: Delete a specific branch from a repository
- Operation ID: `repoDeleteBranch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `branch`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`, `423`

## GET `/repos/{owner}/{repo}/branches/{branch}`

- Summary: Retrieve a specific branch from a repository, including its effective branch protection
- Operation ID: `repoGetBranch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `branch`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}/branches/{branch}`

- Summary: Update a branch
- Operation ID: `repoUpdateBranch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `branch`
- Query params: none
- Body schema: `UpdateBranchRepoOption`
- Responses: `204`, `403`, `404`, `422`

## GET `/repos/{owner}/{repo}/collaborators`

- Summary: List a repository's collaborators
- Operation ID: `repoListCollaborators`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## DELETE `/repos/{owner}/{repo}/collaborators/{collaborator}`

- Summary: Delete a collaborator from a repository
- Operation ID: `repoDeleteCollaborator`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `collaborator`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `422`

## GET `/repos/{owner}/{repo}/collaborators/{collaborator}`

- Summary: Check if a user is a collaborator of a repository
- Operation ID: `repoCheckCollaborator`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `collaborator`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `422`

## PUT `/repos/{owner}/{repo}/collaborators/{collaborator}`

- Summary: Add a collaborator to a repository
- Operation ID: `repoAddCollaborator`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `collaborator`
- Query params: none
- Body schema: `AddCollaboratorOption`
- Responses: `204`, `403`, `404`, `422`

## GET `/repos/{owner}/{repo}/collaborators/{collaborator}/permission`

- Summary: Get repository permissions for a user
- Operation ID: `repoGetRepoPermissions`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `collaborator`
- Query params: none
- Body schema: none
- Responses: `200`, `403`, `404`

## GET `/repos/{owner}/{repo}/commits`

- Summary: Get a list of all commits from a repository
- Operation ID: `repoGetAllCommits`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `sha`, `path`, `stat`, `verification`, `files`, `page`, `limit`, `not`
- Body schema: none
- Responses: `200`, `404`, `409`

## GET `/repos/{owner}/{repo}/commits/{ref}/status`

- Summary: Get a commit's combined status, by branch/tag/commit reference
- Operation ID: `repoGetCombinedStatusByRef`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `ref`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `404`

## GET `/repos/{owner}/{repo}/commits/{ref}/statuses`

- Summary: Get a commit's statuses, by branch/tag/commit reference
- Operation ID: `repoListStatusesByRef`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `ref`
- Query params: `sort`, `state`, `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `404`

## GET `/repos/{owner}/{repo}/commits/{sha}/pull`

- Summary: Get the pull request of the commit
- Operation ID: `repoGetCommitPullRequest`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `sha`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/compare/{basehead}`

- Summary: Get commit comparison information
- Operation ID: `repoCompareDiff`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `basehead`
- Query params: `verification`, `files`
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/contents`

- Summary: Gets the metadata of all the entries of the root dir
- Operation ID: `repoGetContentsList`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `ref`
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/contents`

- Summary: Modify multiple files in a repository
- Operation ID: `repoChangeFiles`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `ChangeFilesOptions`
- Responses: `201`, `403`, `404`, `409`, `413`, `422`, `423`

## DELETE `/repos/{owner}/{repo}/contents/{filepath}`

- Summary: Delete a file in a repository
- Operation ID: `repoDeleteFile`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `filepath`
- Query params: none
- Body schema: `DeleteFileOptions`
- Responses: `200`, `400`, `403`, `404`, `413`, `423`

## GET `/repos/{owner}/{repo}/contents/{filepath}`

- Summary: Gets the metadata and contents (if a file) of an entry in a repository, or a list of entries if a dir
- Operation ID: `repoGetContents`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `filepath`
- Query params: `ref`
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/contents/{filepath}`

- Summary: Create a file in a repository
- Operation ID: `repoCreateFile`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `filepath`
- Query params: none
- Body schema: `CreateFileOptions`
- Responses: `201`, `403`, `404`, `409`, `413`, `422`, `423`

## PUT `/repos/{owner}/{repo}/contents/{filepath}`

- Summary: Update a file in a repository
- Operation ID: `repoUpdateFile`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `filepath`
- Query params: none
- Body schema: `UpdateFileOptions`
- Responses: `200`, `403`, `404`, `409`, `413`, `422`, `423`

## POST `/repos/{owner}/{repo}/convert`

- Summary: Convert a mirror repo to a normal repo.
- Operation ID: `repoConvert`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `403`, `404`, `422`

## POST `/repos/{owner}/{repo}/diffpatch`

- Summary: Apply diff patch to repository
- Operation ID: `repoApplyDiffPatch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `UpdateFileOptions`
- Responses: `200`, `404`, `413`, `423`

## GET `/repos/{owner}/{repo}/editorconfig/{filepath}`

- Summary: Get the EditorConfig definitions of a file in a repository
- Operation ID: `repoGetEditorConfig`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `filepath`
- Query params: `ref`
- Body schema: none
- Responses: `200`, `404`

## DELETE `/repos/{owner}/{repo}/flags`

- Summary: Remove all flags from a repository
- Operation ID: `repoDeleteAllFlags`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## GET `/repos/{owner}/{repo}/flags`

- Summary: List a repository's flags
- Operation ID: `repoListFlags`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `403`, `404`

## PUT `/repos/{owner}/{repo}/flags`

- Summary: Replace all flags of a repository
- Operation ID: `repoReplaceAllFlags`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `ReplaceFlagsOption`
- Responses: `204`, `403`, `404`

## DELETE `/repos/{owner}/{repo}/flags/{flag}`

- Summary: Remove a flag from a repository
- Operation ID: `repoDeleteFlag`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `flag`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## GET `/repos/{owner}/{repo}/flags/{flag}`

- Summary: Check if a repository has a given flag
- Operation ID: `repoCheckFlag`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `flag`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## PUT `/repos/{owner}/{repo}/flags/{flag}`

- Summary: Add a flag to a repository
- Operation ID: `repoAddFlag`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `flag`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## GET `/repos/{owner}/{repo}/forks`

- Summary: List a repository's forks
- Operation ID: `listForks`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/forks`

- Summary: Fork a repository
- Operation ID: `createFork`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `CreateForkOption`
- Responses: `202`, `403`, `404`, `409`, `413`, `422`

## GET `/repos/{owner}/{repo}/git/blobs`

- Summary: Gets multiple blobs of a repository.
- Operation ID: `GetBlobs`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `shas`
- Body schema: none
- Responses: `200`, `400`

## GET `/repos/{owner}/{repo}/git/blobs/{sha}`

- Summary: Gets the blob of a repository.
- Operation ID: `GetBlob`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `sha`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `404`

## GET `/repos/{owner}/{repo}/git/commits/{sha}`

- Summary: Get a single commit from a repository
- Operation ID: `repoGetSingleCommit`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `sha`
- Query params: `stat`, `verification`, `files`
- Body schema: none
- Responses: `200`, `404`, `422`

## GET `/repos/{owner}/{repo}/git/commits/{sha}.{diffType}`

- Summary: Get a commit's diff or patch
- Operation ID: `repoDownloadCommitDiffOrPatch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `sha`, `diffType`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## DELETE `/repos/{owner}/{repo}/git/notes/{sha}`

- Summary: Removes a note corresponding to a single commit from a repository
- Operation ID: `repoRemoveNote`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `sha`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `422`

## GET `/repos/{owner}/{repo}/git/notes/{sha}`

- Summary: Get a note corresponding to a single commit from a repository
- Operation ID: `repoGetNote`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `sha`
- Query params: `verification`, `files`
- Body schema: none
- Responses: `200`, `404`, `422`

## POST `/repos/{owner}/{repo}/git/notes/{sha}`

- Summary: Set a note corresponding to a single commit from a repository
- Operation ID: `repoSetNote`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `sha`
- Query params: none
- Body schema: `NoteOptions`
- Responses: `200`, `404`, `422`

## GET `/repos/{owner}/{repo}/git/refs`

- Summary: Get specified ref or filtered repository's refs
- Operation ID: `repoListAllGitRefs`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/git/refs/{ref}`

- Summary: Get specified ref or filtered repository's refs
- Operation ID: `repoListGitRefs`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `ref`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/git/tags/{sha}`

- Summary: Gets the tag object of an annotated tag (not lightweight tags)
- Operation ID: `GetAnnotatedTag`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `sha`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `404`

## GET `/repos/{owner}/{repo}/git/trees/{sha}`

- Summary: Gets the tree of a repository.
- Operation ID: `GetTree`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `sha`
- Query params: `recursive`, `page`, `per_page`
- Body schema: none
- Responses: `200`, `400`, `404`

## GET `/repos/{owner}/{repo}/hooks`

- Summary: List the hooks in a repository
- Operation ID: `repoListHooks`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/hooks`

- Summary: Create a hook
- Operation ID: `repoCreateHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `CreateHookOption`
- Responses: `201`, `404`

## GET `/repos/{owner}/{repo}/hooks/git`

- Summary: List the Git hooks in a repository
- Operation ID: `repoListGitHooks`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## DELETE `/repos/{owner}/{repo}/hooks/git/{id}`

- Summary: Delete a Git hook in a repository
- Operation ID: `repoDeleteGitHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/repos/{owner}/{repo}/hooks/git/{id}`

- Summary: Get a Git hook
- Operation ID: `repoGetGitHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}/hooks/git/{id}`

- Summary: Edit a Git hook in a repository
- Operation ID: `repoEditGitHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: `EditGitHookOption`
- Responses: `200`, `404`

## DELETE `/repos/{owner}/{repo}/hooks/{id}`

- Summary: Delete a hook in a repository
- Operation ID: `repoDeleteHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/repos/{owner}/{repo}/hooks/{id}`

- Summary: Get a hook
- Operation ID: `repoGetHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}/hooks/{id}`

- Summary: Edit a hook in a repository
- Operation ID: `repoEditHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: `EditHookOption`
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/hooks/{id}/tests`

- Summary: Test a push webhook
- Operation ID: `repoTestHook`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: `ref`
- Body schema: none
- Responses: `204`, `404`

## GET `/repos/{owner}/{repo}/issue_config`

- Summary: Returns the issue config for a repo
- Operation ID: `repoGetIssueConfig`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/issue_config/validate`

- Summary: Returns the validation information for a issue config
- Operation ID: `repoValidateIssueConfig`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/issue_templates`

- Summary: Get available issue templates for a repository
- Operation ID: `repoGetIssueTemplates`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/issues/pinned`

- Summary: List a repo's pinned issues
- Operation ID: `repoListPinnedIssues`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/keys`

- Summary: List a repository's keys
- Operation ID: `repoListKeys`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `key_id`, `fingerprint`, `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/keys`

- Summary: Add a key to a repository
- Operation ID: `repoCreateKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `CreateKeyOption`
- Responses: `201`, `404`, `422`

## DELETE `/repos/{owner}/{repo}/keys/{id}`

- Summary: Delete a key from a repository
- Operation ID: `repoDeleteKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## GET `/repos/{owner}/{repo}/keys/{id}`

- Summary: Get a repository's key by id
- Operation ID: `repoGetKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/languages`

- Summary: Get languages and number of bytes of code written
- Operation ID: `repoGetLanguages`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/media/{filepath}`

- Summary: Get a file or it's LFS object from a repository
- Operation ID: `repoGetRawFileOrLFS`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `filepath`
- Query params: `ref`
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/mirror-sync`

- Summary: Sync a mirrored repository
- Operation ID: `repoMirrorSync`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `403`, `404`, `413`

## GET `/repos/{owner}/{repo}/new_pin_allowed`

- Summary: Returns if new Issue Pins are allowed
- Operation ID: `repoNewPinAllowed`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/pulls`

- Summary: List a repo's pull requests. If a pull request is selected but fails to be retrieved for any reason, it will be a null value in the list of results.
- Operation ID: `repoListPullRequests`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `state`, `sort`, `milestone`, `labels`, `poster`, `base`, `head`, `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `404`, `500`

## POST `/repos/{owner}/{repo}/pulls`

- Summary: Create a pull request
- Operation ID: `repoCreatePullRequest`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `CreatePullRequestOption`
- Responses: `201`, `404`, `409`, `413`, `422`, `423`

## GET `/repos/{owner}/{repo}/pulls/pinned`

- Summary: List a repo's pinned pull requests
- Operation ID: `repoListPinnedPullRequests`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/pulls/{base}/{head}`

- Summary: Get a pull request by base and head
- Operation ID: `repoGetPullRequestByBaseHead`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `base`, `head`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/pulls/{index}`

- Summary: Get a pull request
- Operation ID: `repoGetPullRequest`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}/pulls/{index}`

- Summary: Update a pull request. If using deadline only the date will be taken into account, and time of day ignored.
- Operation ID: `repoEditPullRequest`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `EditPullRequestOption`
- Responses: `201`, `403`, `404`, `409`, `412`, `422`

## GET `/repos/{owner}/{repo}/pulls/{index}.{diffType}`

- Summary: Get a pull request diff or patch
- Operation ID: `repoDownloadPullDiffOrPatch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `diffType`
- Query params: `binary`
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/pulls/{index}/commits`

- Summary: Get commits for a pull request
- Operation ID: `repoGetPullRequestCommits`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: `page`, `limit`, `verification`, `files`
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/pulls/{index}/files`

- Summary: Get changed files for a pull request
- Operation ID: `repoGetPullRequestFiles`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: `skip-to`, `whitespace`, `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## DELETE `/repos/{owner}/{repo}/pulls/{index}/merge`

- Summary: Cancel the scheduled auto merge for the given pull request
- Operation ID: `repoCancelScheduledAutoMerge`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`, `423`

## GET `/repos/{owner}/{repo}/pulls/{index}/merge`

- Summary: Check if a pull request has been merged
- Operation ID: `repoPullRequestIsMerged`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## POST `/repos/{owner}/{repo}/pulls/{index}/merge`

- Summary: Merge a pull request
- Operation ID: `repoMergePullRequest`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `MergePullRequestOption`
- Responses: `200`, `404`, `405`, `409`, `413`, `423`

## DELETE `/repos/{owner}/{repo}/pulls/{index}/requested_reviewers`

- Summary: Cancel review requests for a pull request
- Operation ID: `repoDeletePullReviewRequests`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `PullReviewRequestOptions`
- Responses: `204`, `403`, `404`, `422`

## POST `/repos/{owner}/{repo}/pulls/{index}/requested_reviewers`

- Summary: Create review requests for a pull request
- Operation ID: `repoCreatePullReviewRequests`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `PullReviewRequestOptions`
- Responses: `201`, `403`, `404`, `422`

## GET `/repos/{owner}/{repo}/pulls/{index}/reviews`

- Summary: List all reviews for a pull request
- Operation ID: `repoListPullReviews`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/pulls/{index}/reviews`

- Summary: Create a review to an pull request
- Operation ID: `repoCreatePullReview`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: none
- Body schema: `CreatePullReviewOptions`
- Responses: `200`, `404`, `422`

## DELETE `/repos/{owner}/{repo}/pulls/{index}/reviews/{id}`

- Summary: Delete a specific review from a pull request
- Operation ID: `repoDeletePullReview`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `id`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## GET `/repos/{owner}/{repo}/pulls/{index}/reviews/{id}`

- Summary: Get a specific review for a pull request
- Operation ID: `repoGetPullReview`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/pulls/{index}/reviews/{id}`

- Summary: Submit a pending review to an pull request
- Operation ID: `repoSubmitPullReview`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `id`
- Query params: none
- Body schema: `SubmitPullReviewOptions`
- Responses: `200`, `404`, `422`

## GET `/repos/{owner}/{repo}/pulls/{index}/reviews/{id}/comments`

- Summary: Get a specific review for a pull request
- Operation ID: `repoGetPullReviewComments`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/pulls/{index}/reviews/{id}/comments`

- Summary: Add a new comment to a pull request review
- Operation ID: `repoCreatePullReviewComment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `id`
- Query params: none
- Body schema: `CreatePullReviewCommentOptions`
- Responses: `200`, `404`, `422`

## DELETE `/repos/{owner}/{repo}/pulls/{index}/reviews/{id}/comments/{comment}`

- Summary: Delete a pull review comment
- Operation ID: `repoDeletePullReviewComment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `id`, `comment`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`

## GET `/repos/{owner}/{repo}/pulls/{index}/reviews/{id}/comments/{comment}`

- Summary: Get a pull review comment
- Operation ID: `repoGetPullReviewComment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `id`, `comment`
- Query params: none
- Body schema: none
- Responses: `200`, `403`, `404`

## POST `/repos/{owner}/{repo}/pulls/{index}/reviews/{id}/dismissals`

- Summary: Dismiss a review for a pull request
- Operation ID: `repoDismissPullReview`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `id`
- Query params: none
- Body schema: `DismissPullReviewOptions`
- Responses: `200`, `403`, `404`, `422`

## POST `/repos/{owner}/{repo}/pulls/{index}/reviews/{id}/undismissals`

- Summary: Cancel to dismiss a review for a pull request
- Operation ID: `repoUnDismissPullReview`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `403`, `404`, `422`

## POST `/repos/{owner}/{repo}/pulls/{index}/update`

- Summary: Merge PR's baseBranch into headBranch
- Operation ID: `repoUpdatePullRequest`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `index`
- Query params: `style`
- Body schema: none
- Responses: `200`, `403`, `404`, `409`, `413`, `422`

## GET `/repos/{owner}/{repo}/push_mirrors`

- Summary: Get all push mirrors of the repository
- Operation ID: `repoListPushMirrors`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `403`, `404`

## POST `/repos/{owner}/{repo}/push_mirrors`

- Summary: Set up a new push mirror in a repository
- Operation ID: `repoAddPushMirror`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `CreatePushMirrorOption`
- Responses: `200`, `400`, `403`, `404`, `413`

## POST `/repos/{owner}/{repo}/push_mirrors-sync`

- Summary: Sync all push mirrored repository
- Operation ID: `repoPushMirrorSync`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `403`, `404`, `413`

## DELETE `/repos/{owner}/{repo}/push_mirrors/{name}`

- Summary: Remove a push mirror from a repository by remoteName
- Operation ID: `repoDeletePushMirror`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `name`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `404`

## GET `/repos/{owner}/{repo}/push_mirrors/{name}`

- Summary: Get push mirror of the repository by remoteName
- Operation ID: `repoGetPushMirrorByRemoteName`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `name`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `403`, `404`

## GET `/repos/{owner}/{repo}/raw/{filepath}`

- Summary: Get a file from a repository
- Operation ID: `repoGetRawFile`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `filepath`
- Query params: `ref`
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/releases`

- Summary: List a repo's releases
- Operation ID: `repoListReleases`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `draft`, `pre-release`, `q`, `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/releases`

- Summary: Create a release
- Operation ID: `repoCreateRelease`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `CreateReleaseOption`
- Responses: `201`, `404`, `409`, `422`

## GET `/repos/{owner}/{repo}/releases/latest`

- Summary: Gets the most recent non-prerelease, non-draft release of a repository, sorted by created_at
- Operation ID: `repoGetLatestRelease`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## DELETE `/repos/{owner}/{repo}/releases/tags/{tag}`

- Summary: Delete a release by tag name
- Operation ID: `repoDeleteReleaseByTag`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `tag`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `422`

## GET `/repos/{owner}/{repo}/releases/tags/{tag}`

- Summary: Get a release by tag name
- Operation ID: `repoGetReleaseByTag`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `tag`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## DELETE `/repos/{owner}/{repo}/releases/{id}`

- Summary: Delete a release
- Operation ID: `repoDeleteRelease`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `422`

## GET `/repos/{owner}/{repo}/releases/{id}`

- Summary: Get a release
- Operation ID: `repoGetRelease`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}/releases/{id}`

- Summary: Update a release
- Operation ID: `repoEditRelease`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: `EditReleaseOption`
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/releases/{id}/assets`

- Summary: List release's attachments
- Operation ID: `repoListReleaseAttachments`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/releases/{id}/assets`

- Summary: Create a release attachment
- Operation ID: `repoCreateReleaseAttachment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: `name`
- Body schema: none
- Responses: `201`, `400`, `404`, `413`

## DELETE `/repos/{owner}/{repo}/releases/{id}/assets/{attachment_id}`

- Summary: Delete a release attachment
- Operation ID: `repoDeleteReleaseAttachment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`, `attachment_id`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/repos/{owner}/{repo}/releases/{id}/assets/{attachment_id}`

- Summary: Get a release attachment
- Operation ID: `repoGetReleaseAttachment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`, `attachment_id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}/releases/{id}/assets/{attachment_id}`

- Summary: Edit a release attachment
- Operation ID: `repoEditReleaseAttachment`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`, `attachment_id`
- Query params: none
- Body schema: `EditAttachmentOptions`
- Responses: `201`, `404`, `413`

## GET `/repos/{owner}/{repo}/reviewers`

- Summary: Return all users that can be requested to review in this repo
- Operation ID: `repoGetReviewers`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/signing-key.gpg`

- Summary: Get signing-key.gpg for given repository
- Operation ID: `repoSigningKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`

## GET `/repos/{owner}/{repo}/stargazers`

- Summary: List a repo's stargazers
- Operation ID: `repoListStargazers`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/statuses/{sha}`

- Summary: Get a commit's statuses
- Operation ID: `repoListStatuses`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `sha`
- Query params: `sort`, `state`, `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `404`

## POST `/repos/{owner}/{repo}/statuses/{sha}`

- Summary: Create a commit status
- Operation ID: `repoCreateStatus`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `sha`
- Query params: none
- Body schema: `CreateStatusOption`
- Responses: `201`, `400`, `404`

## GET `/repos/{owner}/{repo}/subscribers`

- Summary: List a repo's watchers
- Operation ID: `repoListSubscribers`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## DELETE `/repos/{owner}/{repo}/subscription`

- Summary: Unwatch a repo
- Operation ID: `userCurrentDeleteSubscription`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/repos/{owner}/{repo}/subscription`

- Summary: Check if the current user is watching a repo
- Operation ID: `userCurrentCheckSubscription`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PUT `/repos/{owner}/{repo}/subscription`

- Summary: Watch a repo
- Operation ID: `userCurrentPutSubscription`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/sync_fork`

- Summary: Gets information about syncing the fork default branch with the base branch
- Operation ID: `repoSyncForkDefaultInfo`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `404`

## POST `/repos/{owner}/{repo}/sync_fork`

- Summary: Syncs the default branch of a fork with the base branch
- Operation ID: `repoSyncForkDefault`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `404`

## GET `/repos/{owner}/{repo}/sync_fork/{branch}`

- Summary: Gets information about syncing a fork branch with the base branch
- Operation ID: `repoSyncForkBranchInfo`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `branch`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `404`

## POST `/repos/{owner}/{repo}/sync_fork/{branch}`

- Summary: Syncs a fork branch with the base branch
- Operation ID: `repoSyncForkBranch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `branch`
- Query params: none
- Body schema: none
- Responses: `204`, `400`, `404`

## GET `/repos/{owner}/{repo}/tag_protections`

- Summary: List tag protections for a repository
- Operation ID: `repoListTagProtection`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`

## POST `/repos/{owner}/{repo}/tag_protections`

- Summary: Create a tag protections for a repository
- Operation ID: `repoCreateTagProtection`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `CreateTagProtectionOption`
- Responses: `201`, `403`, `404`, `422`, `423`

## DELETE `/repos/{owner}/{repo}/tag_protections/{id}`

- Summary: Delete a specific tag protection for the repository
- Operation ID: `repoDeleteTagProtection`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/repos/{owner}/{repo}/tag_protections/{id}`

- Summary: Get a specific tag protection for the repository
- Operation ID: `repoGetTagProtection`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}/tag_protections/{id}`

- Summary: Edit a tag protections for a repository. Only fields that are set will be changed
- Operation ID: `repoEditTagProtection`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `id`
- Query params: none
- Body schema: `EditTagProtectionOption`
- Responses: `200`, `404`, `422`, `423`

## GET `/repos/{owner}/{repo}/tags`

- Summary: List a repository's tags
- Operation ID: `repoListTags`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{owner}/{repo}/tags`

- Summary: Create a new git tag in a repository
- Operation ID: `repoCreateTag`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `CreateTagOption`
- Responses: `201`, `404`, `405`, `409`, `413`, `422`, `423`

## DELETE `/repos/{owner}/{repo}/tags/{tag}`

- Summary: Delete a repository's tag by name
- Operation ID: `repoDeleteTag`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `tag`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `405`, `409`, `422`, `423`

## GET `/repos/{owner}/{repo}/tags/{tag}`

- Summary: Get the tag of a repository by tag name
- Operation ID: `repoGetTag`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `tag`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/teams`

- Summary: List a repository's teams
- Operation ID: `repoListTeams`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `404`, `405`

## DELETE `/repos/{owner}/{repo}/teams/{team}`

- Summary: Delete a team from a repository
- Operation ID: `repoDeleteTeam`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `team`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `405`, `422`

## GET `/repos/{owner}/{repo}/teams/{team}`

- Summary: Check if a team is assigned to a repository
- Operation ID: `repoCheckTeam`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `team`
- Query params: none
- Body schema: none
- Responses: `200`, `404`, `405`

## PUT `/repos/{owner}/{repo}/teams/{team}`

- Summary: Add a team to a repository
- Operation ID: `repoAddTeam`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `team`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `405`, `422`

## GET `/repos/{owner}/{repo}/times`

- Summary: List a repo's tracked times
- Operation ID: `repoTrackedTimes`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `user`, `since`, `before`, `page`, `limit`
- Body schema: none
- Responses: `200`, `400`, `403`, `404`, `422`

## GET `/repos/{owner}/{repo}/times/{user}`

- Summary: List a user's tracked times in a repo
- Operation ID: `userTrackedTimes`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `user`
- Query params: none
- Body schema: none
- Responses: `200`, `400`, `403`, `404`

## GET `/repos/{owner}/{repo}/topics`

- Summary: Get list of topics that a repository has
- Operation ID: `repoListTopics`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## PUT `/repos/{owner}/{repo}/topics`

- Summary: Replace list of topics for a repository
- Operation ID: `repoUpdateTopics`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `RepoTopicOptions`
- Responses: `204`, `404`, `422`

## DELETE `/repos/{owner}/{repo}/topics/{topic}`

- Summary: Delete a topic from a repository
- Operation ID: `repoDeleteTopic`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `topic`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `422`

## PUT `/repos/{owner}/{repo}/topics/{topic}`

- Summary: Add a topic to a repository
- Operation ID: `repoAddTopic`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `topic`
- Query params: none
- Body schema: none
- Responses: `204`, `404`, `422`

## POST `/repos/{owner}/{repo}/transfer`

- Summary: Transfer a repo ownership
- Operation ID: `repoTransfer`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `TransferRepoOption`
- Responses: `202`, `403`, `404`, `413`, `422`

## POST `/repos/{owner}/{repo}/transfer/accept`

- Summary: Accept a repo transfer
- Operation ID: `acceptRepoTransfer`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `202`, `403`, `404`, `413`

## POST `/repos/{owner}/{repo}/transfer/reject`

- Summary: Reject a repo transfer
- Operation ID: `rejectRepoTransfer`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: none
- Responses: `200`, `403`, `404`

## POST `/repos/{owner}/{repo}/wiki/new`

- Summary: Create a wiki page
- Operation ID: `repoCreateWikiPage`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: none
- Body schema: `CreateWikiPageOptions`
- Responses: `201`, `400`, `403`, `404`, `413`, `423`

## DELETE `/repos/{owner}/{repo}/wiki/page/{pageName}`

- Summary: Delete a wiki page
- Operation ID: `repoDeleteWikiPage`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `pageName`
- Query params: none
- Body schema: none
- Responses: `204`, `403`, `404`, `423`

## GET `/repos/{owner}/{repo}/wiki/page/{pageName}`

- Summary: Get a wiki page
- Operation ID: `repoGetWikiPage`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `pageName`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## PATCH `/repos/{owner}/{repo}/wiki/page/{pageName}`

- Summary: Edit a wiki page
- Operation ID: `repoEditWikiPage`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `pageName`
- Query params: none
- Body schema: `CreateWikiPageOptions`
- Responses: `200`, `400`, `403`, `404`, `413`, `423`

## GET `/repos/{owner}/{repo}/wiki/pages`

- Summary: Get all wiki pages
- Operation ID: `repoGetWikiPages`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`
- Query params: `page`, `limit`
- Body schema: none
- Responses: `200`, `404`

## GET `/repos/{owner}/{repo}/wiki/revisions/{pageName}`

- Summary: Get revisions of a wiki page
- Operation ID: `repoGetWikiPageRevisions`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `repo`, `pageName`
- Query params: `page`
- Body schema: none
- Responses: `200`, `404`

## POST `/repos/{template_owner}/{template_repo}/generate`

- Summary: Create a repository using a template
- Operation ID: `generateRepo`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `template_owner`, `template_repo`
- Query params: none
- Body schema: `GenerateRepoOption`
- Responses: `201`, `403`, `404`, `409`, `413`, `422`

## GET `/repositories/{id}`

- Summary: Get a repository by id
- Operation ID: `repoGetByID`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `id`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/topics/search`

- Summary: Search for topics by keyword
- Operation ID: `topicSearch`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: `q`, `page`, `limit`
- Body schema: none
- Responses: `200`, `403`, `404`

## POST `/user/repos`

- Summary: Create a repository
- Operation ID: `createCurrentUserRepo`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `CreateRepoOption`
- Responses: `201`, `400`, `401`, `403`, `409`, `413`, `422`
