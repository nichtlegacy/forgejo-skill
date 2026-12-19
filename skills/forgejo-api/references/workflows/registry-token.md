# Registry Token For CI Image Pushes

A repo that pushes images from Forgejo Actions needs the repo Actions secret `REGISTRY_TOKEN`: a dedicated token of the image owner with scope `write:package` only. The built-in workflow token cannot push image blobs. Always use the helper; do not improvise:

```bash
python3 scripts/forgejo_registry_token.py set [owner/repo]   # default: git origin
```

- It is idempotent: an existing secret is left alone unless you pass `--rotate`.
- It generates `<repo>-ci-registry-<YYYYMMDD>` with the Forgejo admin CLI. `FORGEJO_ADMIN_CMD` is the command prefix that runs the CLI as the Forgejo user, for example `ssh forgejo-host sudo -u git forgejo --config /etc/forgejo/app.ini` or `docker exec -u git forgejo forgejo`. It checks the token against `/v2/token` and the package API, then writes the secret. The token never reaches argv, stdout or a log.
- Without admin CLI access, have the user create the token in the UI (package: write), save it to a mode-600 file without showing it in chat, and run `set --from-file <file>`.
- Host image pull: `create --token-name <repo>-host-pull --out <file>` writes a `read:package` token to a mode-600 file for `docker login --password-stdin`.
- `audit` lists repos whose secret has no dedicated token, registry tokens with extra scopes, and full-scope tokens.
- Never copy the agent's own PAT (`FORGEJO_PAT`, Keychain) into a secret. It usually has far broader scopes than the registry needs. Never pass secret values through `--json` or other arguments.
- Revoking a token works only in the UI (`/user/settings/applications`): the API needs basic auth with the password, and the admin CLI cannot delete tokens. After `--rotate`, tell the user which old token to revoke.
- The workflow logs in with `printf '%s' "${{ secrets.REGISTRY_TOKEN }}" | docker login <forgejo-host> -u "${{ forgejo.actor }}" --password-stdin`. The registry ignores the username, so the actor does not need to own the token.

## Choosing The Path

| Situation | Command |
| --- | --- |
| new repo, secret missing | `forgejo_registry_token.py set owner/repo` |
| secret exists, push fails with auth error at blob upload | `set owner/repo --rotate`, then revoke the old token in the UI |
| no admin CLI access | UI token in a mode-600 file, `set --from-file <file>` |
| organization-owned repo | `set org/repo --user <member with package write>` |
| a deploy host pulls images | `create --token-name <repo>-host-pull --out <file>` (read:package) |
| housekeeping | `audit` |

`audit` matches tokens to repos by name prefix, so a differently named token (typo, old name) shows up as "source unknown". Check the token list before rotating.
