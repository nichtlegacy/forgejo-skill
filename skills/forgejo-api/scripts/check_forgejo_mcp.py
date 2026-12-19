#!/usr/bin/env python3
"""Check the local Codex Forgejo MCP profile without reading credentials."""

from __future__ import annotations

import argparse
import json
import sys
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROFILE_PATH = ROOT / "references/mcp-tools.json"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config",
        type=Path,
        default=Path.home() / ".codex/config.toml",
        help="Codex config to inspect (default: ~/.codex/config.toml)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    profile = json.loads(PROFILE_PATH.read_text(encoding="utf-8"))
    config_path = args.config.expanduser()
    if not config_path.exists():
        print(f"No Codex config at {config_path}; nothing to compare.")
        return 0
    config = tomllib.loads(config_path.read_text(encoding="utf-8"))
    server_name = profile["server"]
    server = config.get("mcp_servers", {}).get(server_name)
    if not isinstance(server, dict):
        print(f"ERROR: MCP server {server_name!r} is missing from {args.config}")
        return 1

    errors: list[str] = []
    if server.get("enabled", True) is not True:
        errors.append("server is not enabled")

    expected_tools = set(profile["tools"])
    configured_tools = set(server.get("enabled_tools", []))
    missing = sorted(expected_tools - configured_tools)
    extra = sorted(configured_tools - expected_tools)
    if missing:
        errors.append(f"missing enabled tools: {', '.join(missing)}")
    if extra:
        errors.append(f"unexpected enabled tools: {', '.join(extra)}")

    expected_mode = profile["expected_approval_mode"]
    actual_mode = server.get("default_tools_approval_mode")
    if actual_mode != expected_mode:
        errors.append(
            f"approval mode is {actual_mode!r}; expected {expected_mode!r} for this allowlist"
        )

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    print(
        f"Forgejo MCP profile matches: server={server_name}, "
        f"tools={len(expected_tools)}, approval={actual_mode}."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
