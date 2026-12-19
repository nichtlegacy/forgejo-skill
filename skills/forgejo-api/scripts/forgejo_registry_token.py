#!/usr/bin/env python3
"""Registry tokens for Forgejo Actions image pushes, without ever showing a token.

Subcommands:
  set    [owner/repo]  ensure the repo Actions secret REGISTRY_TOKEN holds a
                       dedicated write:package token (generated or --from-file)
  create --out FILE    generate a token (default read:package) into a mode-600
                       file, for a host `docker login` that pulls images
  audit                list REGISTRY_TOKEN secrets and registry tokens, flag
                       repos whose secret has no dedicated token and tokens
                       with broader scopes than write:package

Tokens are generated with the Forgejo admin CLI (`forgejo admin user
generate-access-token`), because the REST endpoint for token creation needs
basic auth with the account password. FORGEJO_ADMIN_CMD holds the command
prefix that runs the CLI as the Forgejo user with its config, for example

  FORGEJO_ADMIN_CMD="ssh forgejo-host sudo -u git forgejo --config /etc/forgejo/app.ini"
  FORGEJO_ADMIN_CMD="docker exec -u git forgejo forgejo"

Without it, create the token in the web UI and pass it with --from-file. The token stays in memory: it is
checked against the registry and the package API, then written as the secret.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import shlex
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from forgejo_request import NoRedirect, api_base, load_token, web_url  # noqa: E402  # pyright: ignore[reportMissingImports]

SECRET_NAME = "REGISTRY_TOKEN"
ADMIN_CMD_ENV = "FORGEJO_ADMIN_CMD"
SAFE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,99}$")
SCOPES = re.compile(r"^(read|write):[a-z]+(,(read|write):[a-z]+)*$")
TOKEN_SHAPE = re.compile(r"^[0-9a-f]{40}$")


def log(message: str) -> None:
    print(message, flush=True)


class Api:
    def __init__(self, token: str) -> None:
        self.opener = urllib.request.build_opener(NoRedirect)
        self.token = token
        self.base = api_base()

    def call(self, method: str, path: str, body: dict | None = None, token: str | None = None):  # noqa: ANN201
        data = json.dumps(body).encode() if body is not None else None
        headers = {
            "Accept": "application/json",
            "Authorization": f"token {token or self.token}",
            "User-Agent": "forgejo-registry-token/1.0",
        }
        if data is not None:
            headers["Content-Type"] = "application/json"
        request = urllib.request.Request(self.base + path, data=data, headers=headers, method=method)
        try:
            with self.opener.open(request, timeout=30) as response:
                raw = response.read()
                return response.status, json.loads(raw) if raw.strip() else None
        except urllib.error.HTTPError as error:
            return error.code, None

    def pages(self, path: str) -> list:
        items: list = []
        sep = "&" if "?" in path else "?"
        for page in range(1, 50):
            status, chunk = self.call("GET", f"{path}{sep}limit=50&page={page}")
            if status != 200:
                raise RuntimeError(f"GET {path} -> HTTP {status}")
            items.extend(chunk or [])
            if not chunk or len(chunk) < 50:
                return items
        return items


def repo_from_origin() -> str:
    result = subprocess.run(["git", "remote", "get-url", "origin"], capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError("no owner/repo given and no git origin in the current directory")
    url = result.stdout.strip()
    path = urllib.parse.urlsplit(url).path if "://" in url else url.split(":", 1)[-1]
    parts = [p for p in path.strip("/").removesuffix(".git").split("/") if p]
    if len(parts) < 2:
        raise RuntimeError(f"cannot derive owner/repo from origin {url}")
    return f"{parts[-2]}/{parts[-1]}"


def generate(user: str, name: str, scopes: str) -> str:
    if not SAFE.match(user) or not SAFE.match(name) or not SCOPES.match(scopes):
        raise RuntimeError("refusing unsafe username, token name or scopes")
    fallback = (
        "Without admin CLI access, create the token in the Forgejo UI (Settings > Applications, "
        "scope package: write), save it to a mode-600 file and use --from-file."
    )
    prefix = shlex.split(os.environ.get(ADMIN_CMD_ENV, ""))
    if not prefix:
        raise RuntimeError(f"{ADMIN_CMD_ENV} is not set. {fallback}")
    command = prefix + [
        "admin", "user", "generate-access-token",
        "--username", user, "--token-name", name, "--scopes", scopes, "--raw",
    ]
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=False,
    )
    token = result.stdout.strip()
    if result.returncode != 0 or not TOKEN_SHAPE.match(token):
        detail = result.stderr.strip().splitlines()[-1:] or ["no output"]
        raise RuntimeError(f"token generation via {ADMIN_CMD_ENV} failed: {detail[0][:200]}. {fallback}")
    return token


def read_token_file(path: Path) -> str:
    token = path.read_text(encoding="utf-8").strip()
    if not TOKEN_SHAPE.match(token):
        raise RuntimeError(f"{path} does not contain a single 40-hex Forgejo token")
    return token


def verify(api: Api, user: str, token: str, need_write: bool) -> None:
    auth = base64.b64encode(f"{user}:{token}".encode()).decode()
    request = urllib.request.Request(f"{web_url()}/v2/token", headers={"Authorization": f"Basic {auth}"})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            registry = response.status
    except urllib.error.HTTPError as error:
        registry = error.code
    if registry != 200:
        raise RuntimeError(f"registry login check failed: /v2/token -> HTTP {registry}")
    status, _ = api.call("GET", f"/packages/{user}?limit=1", token=token)
    if status != 200:
        raise RuntimeError(f"token cannot read packages of {user} (HTTP {status}); scope must include package")
    status, _ = api.call("GET", "/user/repos?limit=1", token=token)
    if need_write and status == 200:
        log(f"warning: token can also read repositories; {SECRET_NAME} should be write:package only")


def find_secret(api: Api, repo: str) -> dict | None:
    for secret in api.pages(f"/repos/{repo}/actions/secrets"):
        if secret.get("name") == SECRET_NAME:
            return secret
    return None


def cmd_set(args: argparse.Namespace, api: Api) -> int:
    repo = args.repo or repo_from_origin()
    owner, name = repo.split("/", 1)
    status, info = api.call("GET", f"/repos/{repo}")
    if status != 200 or not info:
        raise RuntimeError(f"repo {repo} not found (HTTP {status})")
    if info.get("owner", {}).get("type") == "Organization" and not args.user:
        raise RuntimeError(f"{owner} is an organization; pass --user <member with package write in {owner}>")
    user = args.user or owner

    existing = find_secret(api, repo)
    if existing and not (args.rotate or args.from_file):
        log(f"{repo}: {SECRET_NAME} already set (created {existing.get('created_at', '?')[:10]}). "
            "Nothing changed. Use --rotate to replace it with a fresh dedicated token.")
        return 0

    if args.from_file:
        token, label = read_token_file(args.from_file), f"token from {args.from_file}"
    else:
        token_name = args.token_name or f"{name}-ci-registry-{time.strftime('%Y%m%d')}"
        token = generate(user, token_name, "write:package")
        label = f"new token '{token_name}' (write:package, user {user})"
    verify(api, user, token, need_write=True)

    status, _ = api.call("PUT", f"/repos/{repo}/actions/secrets/{SECRET_NAME}", {"data": token})
    del token
    if status not in (201, 204):
        raise RuntimeError(f"PUT secret -> HTTP {status}")
    if not find_secret(api, repo):
        raise RuntimeError("secret not listed after PUT")
    log(f"{repo}: {SECRET_NAME} {'replaced' if existing else 'created'} with {label}; registry and package checks passed.")
    if existing:
        log(f"The old token stays valid. Revoke it in {web_url()}/user/settings/applications after the next CI push succeeds "
            "(revocation is UI-only: the API needs basic auth with the password, the admin CLI cannot delete tokens).")
    log(f"Workflow login: printf '%s' \"${{{{ secrets.{SECRET_NAME} }}}}\" | docker login {urllib.parse.urlsplit(web_url()).netloc} -u \"${{{{ forgejo.actor }}}}\" --password-stdin")
    return 0


def cmd_create(args: argparse.Namespace, api: Api) -> int:
    if args.out.exists():
        raise RuntimeError(f"{args.out} exists; refusing to overwrite")
    status, me = api.call("GET", "/user")
    user = args.user or (me or {}).get("login")
    if status != 200 or not user:
        raise RuntimeError("cannot resolve token user")
    token = generate(user, args.token_name, args.scopes)
    verify(api, user, token, need_write=False)
    fd = os.open(args.out, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        handle.write(token + "\n")
    log(f"token '{args.token_name}' ({args.scopes}, user {user}) written to {args.out} (mode 600). "
        f"Use it with: docker login {urllib.parse.urlsplit(web_url()).netloc} -u {user} --password-stdin < {args.out}; "
        "then delete the file.")
    return 0


def cmd_audit(_: argparse.Namespace, api: Api) -> int:
    status, me = api.call("GET", "/user")
    if status != 200 or not me:
        raise RuntimeError("GET /user failed")
    login = me["login"]
    tokens = api.pages(f"/users/{login}/tokens")
    repos = api.pages("/user/repos")
    with_secret = []
    for repo in repos:
        try:
            if find_secret(api, repo["full_name"]):
                with_secret.append(repo["name"])
        except RuntimeError:
            continue

    def owned_by(repo: str) -> list[dict]:
        key = repo.lower()
        return [t for t in tokens if t["name"].lower().startswith(key) and "write:package" in t["scopes"]]

    log(f"{len(with_secret)} repos with {SECRET_NAME}, {len(tokens)} tokens for {login}\n")
    unknown = [r for r in with_secret if not owned_by(r)]
    log("Secret without a write:package token named after the repo (source unknown, maybe a reused or")
    log("full PAT, or only a differently named token; check the token list, then rotate):")
    for r in unknown:
        log(f"  {r}")
    log("\nRegistry-named tokens with scopes beyond write:package (narrow on next rotation):")
    for t in tokens:
        extra = [s for s in t["scopes"] if s not in ("write:package", "read:package")]
        if "write:package" in t["scopes"] and extra:
            log(f"  #{t['id']} {t['name']}: {', '.join(t['scopes'])}")
    log("\nFull-scope tokens (must never be a repo secret):")
    for t in tokens:
        if "all" in t["scopes"]:
            log(f"  #{t['id']} {t['name']}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p_set = sub.add_parser("set", help="ensure REGISTRY_TOKEN for a repo")
    p_set.add_argument("repo", nargs="?", help="owner/repo (default: from git origin)")
    p_set.add_argument("--rotate", action="store_true", help="replace an existing secret")
    p_set.add_argument("--from-file", type=Path, help="use a token from a file instead of generating one")
    p_set.add_argument("--user", help="token user (default: repo owner)")
    p_set.add_argument("--token-name", help="default: <repo>-ci-registry-<YYYYMMDD>")
    p_create = sub.add_parser("create", help="generate a token into a mode-600 file")
    p_create.add_argument("--out", type=Path, required=True)
    p_create.add_argument("--token-name", required=True)
    p_create.add_argument("--scopes", default="read:package")
    p_create.add_argument("--user")
    sub.add_parser("audit", help="report REGISTRY_TOKEN secrets and token scopes")
    args = parser.parse_args()
    try:
        api = Api(load_token())
        return {"set": cmd_set, "create": cmd_create, "audit": cmd_audit}[args.command](args, api)
    except (RuntimeError, OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
