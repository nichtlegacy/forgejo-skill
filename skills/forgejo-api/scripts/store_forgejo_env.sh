#!/usr/bin/env bash
set -euo pipefail

if [[ ! -t 0 ]]; then
  echo "ERROR: Run this script in an interactive Terminal." >&2
  exit 2
fi

if [[ "${1:-}" != "" && "${1:-}" != "--from-keychain" ]]; then
  echo "Usage: $0 [--from-keychain]" >&2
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

forgejo_home_dir="$(/usr/bin/python3 -c 'from pathlib import Path; print(Path.home())')"
forgejo_config_dir="${forgejo_home_dir}/.config/forgejo-api"
forgejo_env_file="${forgejo_config_dir}/.env"
forgejo_tmp_file=""
forgejo_pat=""
forgejo_source="prompt"

if [[ "${1:-}" == "--from-keychain" ]]; then
  forgejo_source="keychain"
fi

cleanup() {
  unset forgejo_pat
  if [[ -n "${forgejo_tmp_file}" && -e "${forgejo_tmp_file}" ]]; then
    /bin/rm -f "${forgejo_tmp_file}"
  fi
}
trap cleanup EXIT

umask 077
/bin/mkdir -p "${forgejo_config_dir}"
/bin/chmod 700 "${forgejo_config_dir}"
forgejo_tmp_file="$(/usr/bin/mktemp "${forgejo_env_file}.tmp.XXXXXX")"

if [[ "${forgejo_source}" == "keychain" ]]; then
  if ! /usr/bin/security find-generic-password \
    -s "forgejo-api" \
    -a "${forgejo_host}" \
    -w | /usr/bin/awk 'NR == 1 { print "FORGEJO_PAT=" $0; found = 1 } END { exit(found ? 0 : 1) }' > "${forgejo_tmp_file}"; then
    echo "ERROR: Could not read the Forgejo PAT from the interactive Keychain." >&2
    exit 2
  fi
else
  /usr/bin/printf "Paste the Forgejo PAT. Input stays hidden: "
  IFS= read -r -s forgejo_pat
  /usr/bin/printf "\n"

  if [[ -z "${forgejo_pat}" ]]; then
    echo "ERROR: Empty Forgejo PAT." >&2
    exit 2
  fi

  /usr/bin/printf 'FORGEJO_PAT=%s\n' "${forgejo_pat}" > "${forgejo_tmp_file}"
fi

/usr/bin/printf 'FORGEJO_URL=%s\n' "${forgejo_url}" >> "${forgejo_tmp_file}"
/bin/chmod 600 "${forgejo_tmp_file}"
/bin/mv -f "${forgejo_tmp_file}" "${forgejo_env_file}"
forgejo_tmp_file=""
unset forgejo_pat

if [[ "${forgejo_source}" == "keychain" ]]; then
  echo "Forgejo PAT imported from Keychain to ${forgejo_env_file} (mode 600)."
else
  echo "Forgejo PAT stored in ${forgejo_env_file} (mode 600)."
fi
echo "Verify with: python3 $(dirname "$0")/forgejo_request.py GET /user"
