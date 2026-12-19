#!/usr/bin/env python3
"""Fetch the live Forgejo Swagger spec and regenerate compact local references."""

from __future__ import annotations

import argparse
import json
import os
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
REFERENCES_DIR = ROOT / "references"
SWAGGER_DIR = REFERENCES_DIR / "swagger"
TAGS_DIR = REFERENCES_DIR / "tags"
DEFAULT_SOURCE_URL_ENV = "FORGEJO_SWAGGER_URL"
DEFAULT_SNAPSHOT_PATH = SWAGGER_DIR / "swagger.v1.json"
HTTP_METHODS = ("get", "post", "put", "patch", "delete", "head", "options")
GENERIC_HOST = "https://<forgejo-host>"


def slugify_tag(tag: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", tag.lower()).strip("-")


def schema_ref_name(schema: dict[str, Any] | None) -> str | None:
    if not schema:
        return None
    if "$ref" in schema:
        return schema["$ref"].rsplit("/", 1)[-1]
    if schema.get("type") == "array":
        item_ref = schema_ref_name(schema.get("items"))
        if item_ref:
            return f"[]{item_ref}"
    return schema.get("type")


def normalize_security(op: dict[str, Any], spec: dict[str, Any]) -> list[str]:
    if "security" in op:
        security_blocks = op["security"]
    else:
        security_blocks = spec.get("security", [])

    names: list[str] = []
    for block in security_blocks:
        for name in block:
            if name not in names:
                names.append(name)
    return names


def iter_operations(spec: dict[str, Any]) -> list[dict[str, Any]]:
    operations: list[dict[str, Any]] = []
    for path, path_item in sorted(spec.get("paths", {}).items()):
        for method, op in sorted(path_item.items()):
            if method not in HTTP_METHODS:
                continue

            params = op.get("parameters", [])
            path_params: list[str] = []
            query_params: list[str] = []
            body_schema: str | None = None

            for param in params:
                location = param.get("in")
                name = param.get("name", "")
                if location == "path":
                    path_params.append(name)
                elif location == "query":
                    query_params.append(name)
                elif location == "body":
                    body_schema = schema_ref_name(param.get("schema"))

            operations.append(
                {
                    "method": method.upper(),
                    "path": path,
                    "summary": op.get("summary", ""),
                    "operation_id": op.get("operationId", ""),
                    "tags": op.get("tags", ["untagged"]),
                    "security": normalize_security(op, spec),
                    "path_params": path_params,
                    "query_params": query_params,
                    "body_schema": body_schema,
                    "responses": sorted(op.get("responses", {}).keys(), key=sort_response_code),
                }
            )
    return operations


def sort_response_code(value: str) -> tuple[int, str]:
    return (0, value) if value.isdigit() else (1, value)


def redact_source_url(source_url: str | None) -> str:
    if not source_url:
        return f"{GENERIC_HOST}/swagger.v1.json"
    parsed = urlsplit(source_url)
    if parsed.scheme and parsed.netloc:
        return f"{parsed.scheme}://<forgejo-host>{parsed.path or ''}"
    return source_url


def fetch_spec(source_url: str, timeout: int) -> tuple[dict[str, Any], str]:
    request = Request(source_url, headers={"User-Agent": "Forgejo-Skill-Docs/1.0"})
    with urlopen(request, timeout=timeout) as response:
        payload = response.read().decode("utf-8")
    spec = json.loads(payload)
    fetched_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    return spec, fetched_at


def load_snapshot(path: Path = DEFAULT_SNAPSHOT_PATH) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def summarize_query_params(operations: list[dict[str, Any]]) -> list[tuple[str, int]]:
    counter: Counter[str] = Counter()
    for operation in operations:
        counter.update(operation["query_params"])
    return counter.most_common(15)


def schema_groups(definitions: dict[str, Any]) -> dict[str, list[str]]:
    groups: defaultdict[str, list[str]] = defaultdict(list)
    for name in sorted(definitions):
        match = re.match(r"([A-Z][a-z0-9]+)", name)
        key = match.group(1) if match else "Other"
        groups[key].append(name)
    return dict(sorted(groups.items(), key=lambda item: (-len(item[1]), item[0].lower())))


def render_overview(
    spec: dict[str, Any],
    operations: list[dict[str, Any]],
    fetched_at: str,
    source_url: str,
) -> str:
    definitions = spec.get("definitions", {})
    info = spec.get("info", {})
    tag_counter: Counter[str] = Counter()
    for operation in operations:
        tag_counter.update(operation["tags"])

    lines = [
        "# Forgejo API Snapshot",
        "",
        f"- Source URL pattern: `{redact_source_url(source_url)}`",
        f"- Fetched at: `{fetched_at}`",
        f"- Reported version: `{info.get('version', 'unknown')}`",
        f"- Title: `{info.get('title', 'unknown')}`",
        f"- Base path: `{spec.get('basePath', '')}`",
        f"- Paths: `{len(spec.get('paths', {}))}`",
        f"- Operations: `{len(operations)}`",
        f"- Definitions: `{len(definitions)}`",
        "",
        "## Auth Surface",
        "",
        f"- Global security defaults: `{', '.join(normalize_security({}, spec) or ['public'])}`",
        f"- Security definitions: `{', '.join(sorted(spec.get('securityDefinitions', {}).keys()))}`",
        "",
        "## Reference Map",
        "",
        "- [http-patterns.md](http-patterns.md): auth, headers, curl templates, pagination",
        "- [recipes.md](recipes.md): common repo, org, Actions, issue, and workflow examples",
        "- [schema-groups.md](schema-groups.md): grouped definition inventory",
        "- `swagger/swagger.v1.json`: raw live Swagger snapshot",
        "",
        "## Tag Families",
        "",
    ]

    for tag, count in sorted(tag_counter.items(), key=lambda item: (-item[1], item[0].lower())):
        slug = slugify_tag(tag)
        lines.append(f"- [{tag}](tags/{slug}.md): `{count}` operations")

    lines.extend(
        [
            "",
            "## Search Shortcuts",
            "",
            "```bash",
            'python3 scripts/query_forgejo_api.py --match actions/secrets --show-schema',
            'python3 scripts/query_forgejo_api.py --tag repository --method POST --match workflow',
            'python3 scripts/query_forgejo_api.py --schema CreateRepoOption',
            'rg -n "CreateRepoOption|updateRepoSecret|/repos/\\{owner\\}/\\{repo\\}" references/swagger/swagger.v1.json',
            "```",
            "",
        ]
    )
    return "\n".join(lines)


def render_http_patterns(spec: dict[str, Any], operations: list[dict[str, Any]]) -> str:
    security_definitions = spec.get("securityDefinitions", {})
    query_counts = summarize_query_params(operations)
    base_path = spec.get("basePath", "")

    lines = [
        "# HTTP Patterns",
        "",
        f"- Base URL shape: `{GENERIC_HOST}{base_path}`",
        "",
        "## Auth Schemes",
        "",
    ]

    for name, definition in sorted(security_definitions.items()):
        location = definition.get("in")
        header_name = definition.get("name")
        prefix = f"`{header_name}` in `{location}`" if header_name and location else f"`{definition.get('type', 'unknown')}`"
        description = definition.get("description", "").strip() or "No description in the live spec."
        lines.append(f"- `{name}`: {prefix}. {description}")

    lines.extend(
        [
            "",
            "## Curl Templates",
            "",
            "Public read:",
            "",
            "```bash",
            'curl -sS "$FORGEJO_BASE_URL/api/v1/repos/search?q=forgejo"',
            "```",
            "",
            "Token auth:",
            "",
            "```bash",
            'curl -sS -H "Authorization: token $FORGEJO_TOKEN" \\',
            '  "$FORGEJO_BASE_URL/api/v1/user"',
            "```",
            "",
            "Basic auth plus one-time password:",
            "",
            "```bash",
            'curl -sS -u "$FORGEJO_USER:$FORGEJO_PASSWORD" \\',
            '  -H "X-FORGEJO-OTP: $FORGEJO_OTP" \\',
            '  "$FORGEJO_BASE_URL/api/v1/user"',
            "```",
            "",
            "Admin sudo via header:",
            "",
            "```bash",
            'curl -sS -H "Authorization: token $FORGEJO_ADMIN_TOKEN" \\',
            '  -H "Sudo: target-user" \\',
            '  "$FORGEJO_BASE_URL/api/v1/user"',
            "```",
            "",
            "## Common Query Params",
            "",
        ]
    )

    for name, count in query_counts:
        lines.append(f"- `{name}`: used by `{count}` operations")

    lines.extend(
        [
            "",
            "## Write Checklist",
            "",
            "- confirm the scope: current user, org, repo, or admin",
            "- confirm the exact path params and request body schema",
            "- confirm the auth scheme and token scope",
            "- confirm the expected 2xx status and the likely 4xx failure codes",
            "- run a read endpoint first when that reduces risk",
            "",
        ]
    )
    return "\n".join(lines)


def render_schema_groups(spec: dict[str, Any]) -> str:
    groups = schema_groups(spec.get("definitions", {}))
    lines = [
        "# Schema Groups",
        "",
        "This is a compact index over the raw Swagger `definitions` map.",
        "",
    ]

    for group_name, names in groups.items():
        preview = ", ".join(f"`{name}`" for name in names[:12])
        suffix = " ..." if len(names) > 12 else ""
        lines.append(f"## {group_name}")
        lines.append("")
        lines.append(f"- Count: `{len(names)}`")
        lines.append(f"- Examples: {preview}{suffix}")
        lines.append("")

    return "\n".join(lines)


def render_tag_file(tag: str, operations: list[dict[str, Any]]) -> str:
    lines = [
        f"# Tag: {tag}",
        "",
        f"- Operations: `{len(operations)}`",
        "",
    ]

    for operation in operations:
        auth = ", ".join(operation["security"]) if operation["security"] else "public"
        path_params = ", ".join(f"`{name}`" for name in operation["path_params"]) or "none"
        query_params = ", ".join(f"`{name}`" for name in operation["query_params"]) or "none"
        body_schema = f"`{operation['body_schema']}`" if operation["body_schema"] else "none"
        responses = ", ".join(f"`{code}`" for code in operation["responses"]) or "none"

        lines.extend(
            [
                f"## {operation['method']} `{operation['path']}`",
                "",
                f"- Summary: {operation['summary'] or 'No summary in the live spec.'}",
                f"- Operation ID: `{operation['operation_id'] or 'missing'}`",
                f"- Auth: `{auth}`",
                f"- Path params: {path_params}",
                f"- Query params: {query_params}",
                f"- Body schema: {body_schema}",
                f"- Responses: {responses}",
                "",
            ]
        )

    return "\n".join(lines)


def write_generated_docs(
    spec: dict[str, Any],
    operations: list[dict[str, Any]],
    fetched_at: str,
    source_url: str,
) -> None:
    SWAGGER_DIR.mkdir(parents=True, exist_ok=True)
    TAGS_DIR.mkdir(parents=True, exist_ok=True)

    DEFAULT_SNAPSHOT_PATH.write_text(
        json.dumps(spec, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    (REFERENCES_DIR / "overview.md").write_text(
        render_overview(spec, operations, fetched_at, source_url),
        encoding="utf-8",
    )
    (REFERENCES_DIR / "http-patterns.md").write_text(
        render_http_patterns(spec, operations),
        encoding="utf-8",
    )
    (REFERENCES_DIR / "schema-groups.md").write_text(
        render_schema_groups(spec),
        encoding="utf-8",
    )

    by_tag: defaultdict[str, list[dict[str, Any]]] = defaultdict(list)
    for operation in operations:
        for tag in operation["tags"]:
            by_tag[tag].append(operation)

    for tag, tagged_operations in by_tag.items():
        slug = slugify_tag(tag)
        path = TAGS_DIR / f"{slug}.md"
        path.write_text(render_tag_file(tag, tagged_operations), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source-url",
        default=os.environ.get(DEFAULT_SOURCE_URL_ENV),
        help=f"Swagger JSON URL. Defaults to ${DEFAULT_SOURCE_URL_ENV} when set.",
    )
    parser.add_argument(
        "--from-snapshot",
        action="store_true",
        help="Regenerate markdown references from the existing local snapshot without refetching.",
    )
    parser.add_argument("--timeout", type=int, default=30, help="HTTP timeout in seconds")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.from_snapshot:
        spec = load_snapshot(DEFAULT_SNAPSHOT_PATH)
        fetched_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
        source_url = args.source_url
    else:
        if not args.source_url:
            raise SystemExit(
                "Need --source-url or FORGEJO_SWAGGER_URL, for example "
                "'https://<forgejo-host>/swagger.v1.json'."
            )
        spec, fetched_at = fetch_spec(args.source_url, args.timeout)
        source_url = args.source_url
    operations = iter_operations(spec)
    write_generated_docs(spec, operations, fetched_at, source_url)
    print(
        f"Refreshed Forgejo snapshot: {len(spec.get('paths', {}))} paths, "
        f"{len(operations)} operations, {len(spec.get('definitions', {}))} definitions."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
