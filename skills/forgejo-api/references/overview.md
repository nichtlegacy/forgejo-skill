# Forgejo API Snapshot

- Source URL pattern: `https://<forgejo-host>/swagger.v1.json`
- Fetched at: `2026-12-12T18:15:53+00:00`
- Reported version: `17.0.3+gitea-1.22.0`
- Title: `Forgejo API`
- Base path: `/api/v1`
- Paths: `331`
- Operations: `512`
- Definitions: `248`

## Auth Surface

- Global security defaults: `BasicAuth, AuthorizationHeaderToken, SudoParam, SudoHeader, TOTPHeader`
- Security definitions: `AuthorizationHeaderToken, BasicAuth, SudoHeader, SudoParam, TOTPHeader`

## Reference Map

- [http-patterns.md](http-patterns.md): auth, headers, curl templates, pagination
- [recipes.md](recipes.md): common repo, org, Actions, issue, and workflow examples
- [schema-groups.md](schema-groups.md): grouped definition inventory
- `swagger/swagger.v1.json`: raw live Swagger snapshot

## Tag Families

- [repository](tags/repository.md): `201` operations
- [user](tags/user.md): `81` operations
- [issue](tags/issue.md): `69` operations
- [organization](tags/organization.md): `69` operations
- [admin](tags/admin.md): `51` operations
- [miscellaneous](tags/miscellaneous.md): `14` operations
- [activitypub](tags/activitypub.md): `11` operations
- [notification](tags/notification.md): `7` operations
- [package](tags/package.md): `6` operations
- [settings](tags/settings.md): `4` operations

## Search Shortcuts

```bash
python3 scripts/query_forgejo_api.py --match actions/secrets --show-schema
python3 scripts/query_forgejo_api.py --tag repository --method POST --match workflow
python3 scripts/query_forgejo_api.py --schema CreateRepoOption
rg -n "CreateRepoOption|updateRepoSecret|/repos/\{owner\}/\{repo\}" references/swagger/swagger.v1.json
```
