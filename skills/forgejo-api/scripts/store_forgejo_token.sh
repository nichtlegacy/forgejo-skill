#!/usr/bin/env bash
set -euo pipefail

if [[ ! -t 0 ]]; then
  echo "ERROR: Run this script in an interactive Terminal." >&2
  exit 2
fi

forgejo_url="${FORGEJO_URL:-}"
if [[ -z "${forgejo_url}" ]]; then
  echo "ERROR: Set FORGEJO_URL first, for example: FORGEJO_URL=https://git.example.com $0" >&2
  exit 2
fi
forgejo_host="$(/usr/bin/python3 -c 'import sys; from urllib.parse import urlsplit; print(urlsplit(sys.argv[1]).netloc)' "${forgejo_url}")"
if [[ -z "${forgejo_host}" ]]; then
  echo "ERROR: FORGEJO_URL must be a full URL such as https://git.example.com" >&2
  exit 2
fi

echo "Paste the Forgejo PAT for ${forgejo_host} at the Keychain prompt. Input stays hidden."
/usr/bin/security add-generic-password \
  -U \
  -a "${forgejo_host}" \
  -s "forgejo-api" \
  -l "Forgejo API token (${forgejo_host})" \
  -T /usr/bin/security \
  -w

echo "Token stored in macOS Keychain (service forgejo-api, account ${forgejo_host})."
echo "Verify with: python3 $(dirname "$0")/forgejo_request.py GET /user"
