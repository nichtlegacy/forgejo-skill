# Release And Package Workflows

Use this for shipping artifacts and package hygiene.

## Releases

- list releases: `GET /repos/{owner}/{repo}/releases`
- create release: `POST /repos/{owner}/{repo}/releases`
- latest release: `GET /repos/{owner}/{repo}/releases/latest`
- get or delete by tag: `GET/DELETE /repos/{owner}/{repo}/releases/tags/{tag}`
- get, edit, or delete by id: `GET/PATCH/DELETE /repos/{owner}/{repo}/releases/{id}`

Body: `CreateReleaseOption`

High-signal fields:

- `tag_name`
- `name`
- `body`
- `draft`
- `prerelease`
- `target_commitish`
- `hide_archive_links`

## Release Assets

- list assets: `GET /repos/{owner}/{repo}/releases/{id}/assets`
- create asset: `POST /repos/{owner}/{repo}/releases/{id}/assets?name=...`
- get, edit, or delete asset: `GET/PATCH/DELETE /repos/{owner}/{repo}/releases/{id}/assets/{attachment_id}`

Note:

- asset upload uses query param `name`
- large uploads can fail with `413`

## Packages

- list owner packages: `GET /packages/{owner}`
- inspect one package version: `GET /packages/{owner}/{type}/{name}/{version}`
- list package files: `GET /packages/{owner}/{type}/{name}/{version}/files`
- delete one package version: `DELETE /packages/{owner}/{type}/{name}/{version}`

## Package Linking

- link package to repo: `POST /packages/{owner}/{type}/{name}/-/link/{repo_name}`
- unlink package: `POST /packages/{owner}/{type}/{name}/-/unlink`

Important truth:

- package link endpoints use package owner and package name, then repo name separately
- if package visibility in UI matters, package linking is often the key step
