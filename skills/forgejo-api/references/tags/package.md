# Tag: package

- Operations: `6`

## GET `/packages/{owner}`

- Summary: Gets all packages of an owner
- Operation ID: `listPackages`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`
- Query params: `page`, `limit`, `type`, `q`
- Body schema: none
- Responses: `200`, `404`

## POST `/packages/{owner}/{type}/{name}/-/link/{repo_name}`

- Summary: Link a package to a repository
- Operation ID: `linkPackage`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `type`, `name`, `repo_name`
- Query params: none
- Body schema: none
- Responses: `201`, `404`

## POST `/packages/{owner}/{type}/{name}/-/unlink`

- Summary: Unlink a package from a repository
- Operation ID: `unlinkPackage`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `type`, `name`
- Query params: none
- Body schema: none
- Responses: `201`, `404`

## DELETE `/packages/{owner}/{type}/{name}/{version}`

- Summary: Delete a package
- Operation ID: `deletePackage`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `type`, `name`, `version`
- Query params: none
- Body schema: none
- Responses: `204`, `404`

## GET `/packages/{owner}/{type}/{name}/{version}`

- Summary: Gets a package
- Operation ID: `getPackage`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `type`, `name`, `version`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/packages/{owner}/{type}/{name}/{version}/files`

- Summary: Gets all files of a package
- Operation ID: `listPackageFiles`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `owner`, `type`, `name`, `version`
- Query params: none
- Body schema: none
- Responses: `200`, `404`
