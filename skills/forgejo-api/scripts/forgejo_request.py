#!/usr/bin/env python3
"""Call a Forgejo instance without exposing its token to the shell.

Configuration:
  FORGEJO_URL    base URL of the instance, for example https://git.example.com
                 (environment or the user-level env file)
  FORGEJO_PAT    personal access token; read from the environment, macOS
                 Keychain (service "forgejo-api", account = instance host) or
                 the user-level env file ~/.config/forgejo-api/.env (mode 600)
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit


KEYCHAIN_SERVICE = "forgejo-api"
KEYCHAIN_INTERACTION_NOT_ALLOWED = 36
ENV_FILE = Path.home() / ".config" / "forgejo-api" / ".env"
ENV_TOKEN_NAME = "FORGEJO_PAT"
ENV_URL_NAME = "FORGEJO_URL"
METHODS = {"GET", "POST", "PUT", "PATCH", "DELETE", "HEAD"}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001
        return None


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(
        description="Call the Forgejo API at $FORGEJO_URL using a PAT from the environment, macOS Keychain or the user env file."
    )
    result.add_argument("method", type=str.upper, choices=sorted(METHODS))
    result.add_argument("path", help="API path below /api/v1, for example /user")
    body = result.add_mutually_exclusive_group()
    body.add_argument("--json", help="JSON request body")
    body.add_argument("--data-file", type=Path, help="Raw request body file")
    result.add_argument("--content-type", help="Content-Type for --data-file")
    result.add_argument(
        "--output",
        type=Path,
        metavar="FILE",
        help="Write response bytes exactly to FILE instead of stdout",
    )
    result.add_argument("--timeout", type=float, default=30.0)
    return result


def validate_path(path: str) -> str:
    parsed = urlsplit(path)
    if parsed.scheme or parsed.netloc or parsed.fragment:
        raise ValueError("path must be relative to the configured Forgejo API")
    if not path.startswith("/") or path.startswith("//"):
        raise ValueError("path must start with one slash")
    if ".." in parsed.path.split("/"):
        raise ValueError("path must not contain '..'")
    return path


def read_env_file(name: str) -> str | None:
    try:
        metadata = ENV_FILE.stat()
    except FileNotFoundError:
        return None
    except OSError as error:
        raise RuntimeError(f"Cannot inspect Forgejo env file: {ENV_FILE}") from error

    if metadata.st_uid != os.getuid() or metadata.st_mode & 0o077:
        raise RuntimeError(
            f"Forgejo env file must be owned by this user and mode 600: {ENV_FILE}"
        )

    try:
        lines = ENV_FILE.read_text(encoding="utf-8").splitlines()
    except OSError as error:
        raise RuntimeError(f"Cannot read Forgejo env file: {ENV_FILE}") from error

    for line in lines:
        entry = line.strip()
        if not entry or entry.startswith("#"):
            continue
        if entry.startswith("export "):
            entry = entry[7:].lstrip()
        key, separator, value = entry.partition("=")
        if separator and key.strip() == name:
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            if value:
                return value
    return None


def web_url() -> str:
    url = (os.environ.get(ENV_URL_NAME) or read_env_file(ENV_URL_NAME) or "").strip().rstrip("/")
    if not url:
        raise RuntimeError(
            f"{ENV_URL_NAME} is not set. Export it or add it to {ENV_FILE}, "
            "for example FORGEJO_URL=https://git.example.com"
        )
    parsed = urlsplit(url)
    if parsed.scheme not in {"https", "http"} or not parsed.netloc:
        raise RuntimeError(f"{ENV_URL_NAME} must be an http(s) URL, got {url!r}")
    return url.removesuffix("/api/v1")


def api_base() -> str:
    return web_url() + "/api/v1"


def host() -> str:
    return urlsplit(web_url()).netloc


def load_env_token() -> str | None:
    return read_env_file(ENV_TOKEN_NAME)


def load_token() -> str:
    token = os.environ.get(ENV_TOKEN_NAME, "").strip()
    if token:
        return token
    try:
        result = subprocess.run(
            [
                "/usr/bin/security",
                "find-generic-password",
                "-s",
                KEYCHAIN_SERVICE,
                "-a",
                host(),
                "-w",
            ],
            check=False,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError:
        result = None

    if result is not None:
        token = result.stdout.rstrip("\n")
        if result.returncode == 0 and token:
            return token

    env_token = load_env_token()
    if env_token:
        return env_token

    if result is not None and result.returncode == KEYCHAIN_INTERACTION_NOT_ALLOWED:
        raise RuntimeError(
            "macOS Keychain denied non-interactive Forgejo access ("
            "errSecInteractionNotAllowed). Use the secure user-level Forgejo "
            "env fallback or authorize /usr/bin/security for this item."
        )
    raise RuntimeError(
        "Forgejo token missing. Export FORGEJO_PAT, or run store_forgejo_token.sh "
        "(macOS Keychain) or store_forgejo_env.sh in your Terminal."
    )


def request_body(args: argparse.Namespace) -> tuple[bytes | None, str | None]:
    if args.json is not None:
        parsed = json.loads(args.json)
        return json.dumps(parsed, separators=(",", ":")).encode(), "application/json"
    if args.data_file is not None:
        return args.data_file.read_bytes(), args.content_type or "application/octet-stream"
    return None, None


def emit_response(body: bytes, output: Path | None) -> None:
    if output is not None:
        output.write_bytes(body)
        return

    sys.stdout.buffer.write(body)
    if body and not body.endswith(b"\n"):
        sys.stdout.buffer.write(b"\n")


def main() -> int:
    args = parser().parse_args()
    try:
        path = validate_path(args.path)
        data, content_type = request_body(args)
        base = api_base()
        token = load_token()
    except (OSError, ValueError, RuntimeError, json.JSONDecodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2

    headers = {
        "Accept": "application/json",
        "Authorization": f"token {token}",
        "User-Agent": "forgejo-api-skill/1.0",
    }
    if content_type:
        headers["Content-Type"] = content_type

    request = urllib.request.Request(
        base + path,
        data=data,
        headers=headers,
        method=args.method,
    )
    opener = urllib.request.build_opener(NoRedirect)
    try:
        with opener.open(request, timeout=args.timeout) as response:
            body = response.read()
            emit_response(body, args.output)
            return 0
    except urllib.error.HTTPError as error:
        body = error.read()
        sys.stdout.buffer.write(body)
        if body and not body.endswith(b"\n"):
            sys.stdout.buffer.write(b"\n")
        print(f"HTTP {error.code}: {error.reason}", file=sys.stderr)
        return 1
    except urllib.error.URLError as error:
        print(f"ERROR: {error.reason}", file=sys.stderr)
        return 1
    except OSError as error:
        print(f"ERROR: Cannot write response to {args.output}: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
