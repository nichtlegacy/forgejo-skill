# HTTP Patterns

- Base URL shape: `https://<forgejo-host>/api/v1`

## Auth Schemes

- `AuthorizationHeaderToken`: `Authorization` in `header`. API tokens must be prepended with "token" followed by a space.
- `BasicAuth`: `basic`. No description in the live spec.
- `SudoHeader`: `Sudo` in `header`. Sudo API request as the user provided as the key. Admin privileges are required.
- `SudoParam`: `sudo` in `query`. Sudo API request as the user provided as the key. Admin privileges are required.
- `TOTPHeader`: `X-FORGEJO-OTP` in `header`. Must be used in combination with BasicAuth if two-factor authentication is enabled.

## Curl Templates

Public read:

```bash
curl -sS "$FORGEJO_BASE_URL/api/v1/repos/search?q=forgejo"
```

Token auth:

```bash
curl -sS -H "Authorization: token $FORGEJO_TOKEN" \
  "$FORGEJO_BASE_URL/api/v1/user"
```

Basic auth plus one-time password:

```bash
curl -sS -u "$FORGEJO_USER:$FORGEJO_PASSWORD" \
  -H "X-FORGEJO-OTP: $FORGEJO_OTP" \
  "$FORGEJO_BASE_URL/api/v1/user"
```

Admin sudo via header:

```bash
curl -sS -H "Authorization: token $FORGEJO_ADMIN_TOKEN" \
  -H "Sudo: target-user" \
  "$FORGEJO_BASE_URL/api/v1/user"
```

## Common Query Params

- `page`: used by `106` operations
- `limit`: used by `104` operations
- `q`: used by `10` operations
- `sort`: used by `10` operations
- `since`: used by `10` operations
- `before`: used by `10` operations
- `labels`: used by `8` operations
- `ref`: used by `7` operations
- `state`: used by `6` operations
- `name`: used by `6` operations
- `verification`: used by `5` operations
- `files`: used by `5` operations
- `visible`: used by `4` operations
- `all`: used by `4` operations
- `status-types`: used by `4` operations

## Write Checklist

- confirm the scope: current user, org, repo, or admin
- confirm the exact path params and request body schema
- confirm the auth scheme and token scope
- confirm the expected 2xx status and the likely 4xx failure codes
- run a read endpoint first when that reduces risk
