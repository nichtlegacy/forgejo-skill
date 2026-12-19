# Tag: miscellaneous

- Operations: `14`

## GET `/actions/run`

- Summary: Get a workflow run associated with a token
- Operation ID: `getActionsRun`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`

## GET `/gitignore/templates`

- Summary: Returns a list of all gitignore templates
- Operation ID: `listGitignoresTemplates`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`

## GET `/gitignore/templates/{name}`

- Summary: Returns information about a gitignore template
- Operation ID: `getGitignoreTemplateInfo`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `name`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/label/templates`

- Summary: Returns a list of all label templates
- Operation ID: `listLabelTemplates`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`

## GET `/label/templates/{name}`

- Summary: Returns all labels in a template
- Operation ID: `getLabelTemplateInfo`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `name`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/licenses`

- Summary: Returns a list of all license templates
- Operation ID: `listLicenseTemplates`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`

## GET `/licenses/{name}`

- Summary: Returns information about a license template
- Operation ID: `getLicenseTemplateInfo`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: `name`
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## POST `/markdown`

- Summary: Render a markdown document as HTML
- Operation ID: `renderMarkdown`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `MarkdownOption`
- Responses: `200`, `422`

## POST `/markdown/raw`

- Summary: Render raw markdown as HTML
- Operation ID: `renderMarkdownRaw`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `string`
- Responses: `200`, `422`

## POST `/markup`

- Summary: Render a markup document as HTML
- Operation ID: `renderMarkup`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: `MarkupOption`
- Responses: `200`, `422`

## GET `/nodeinfo`

- Summary: Returns the nodeinfo of the Forgejo application
- Operation ID: `getNodeInfo`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`

## GET `/signing-key.gpg`

- Summary: Get default signing-key.gpg
- Operation ID: `getSigningKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`

## GET `/signing-key.ssh`

- Summary: Get default signing-key.ssh
- Operation ID: `getSSHSigningKey`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`, `404`

## GET `/version`

- Summary: Returns the version of the running application
- Operation ID: `getVersion`
- Auth: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Path params: none
- Query params: none
- Body schema: none
- Responses: `200`
