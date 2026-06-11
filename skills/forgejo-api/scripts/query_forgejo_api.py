#!/usr/bin/env python3
"""Query the local Forgejo Swagger snapshot without opening the full JSON manually."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from refresh_forgejo_api_docs import DEFAULT_SNAPSHOT_PATH, iter_operations, load_snapshot


def format_schema(spec: dict[str, Any], schema_name: str) -> str:
    schema = spec.get("definitions", {}).get(schema_name)
    if not schema:
        return f"Schema not found: {schema_name}"

    required = set(schema.get("required", []))
    lines = [f"Schema `{schema_name}`"]
    description = schema.get("description") or schema.get("title")
    if description:
        lines.append(f"  description: {description}")

    properties = schema.get("properties", {})
    if not properties:
        lines.append("  properties: none")
        return "\n".join(lines)

    lines.append("  properties:")
    for name, prop in sorted(properties.items()):
        type_name = prop.get("type", "object")
        if type_name == "array":
            item_type = prop.get("items", {}).get("type") or prop.get("items", {}).get("$ref", "object")
            type_name = f"array[{item_type.rsplit('/', 1)[-1]}]"
        suffix = " required" if name in required else ""
        description = prop.get("description", "").strip()
        if description:
            lines.append(f"    - {name}: {type_name}{suffix} - {description}")
        else:
            lines.append(f"    - {name}: {type_name}{suffix}")
    return "\n".join(lines)


def matches(operation: dict[str, Any], args: argparse.Namespace) -> bool:
    if args.tag and args.tag not in operation["tags"]:
        return False
    if args.method and args.method != operation["method"]:
        return False
    if args.path_prefix and not operation["path"].startswith(args.path_prefix):
        return False

    if args.match:
        haystack = " ".join(
            [
                operation["path"],
                operation["summary"],
                operation["operation_id"],
                " ".join(operation["tags"]),
                operation["body_schema"] or "",
            ]
        ).lower()
        if args.match.lower() not in haystack:
            return False
    return True


def render_operation(spec: dict[str, Any], operation: dict[str, Any], show_schema: bool) -> str:
    auth = ", ".join(operation["security"]) if operation["security"] else "public"
    path_params = ", ".join(operation["path_params"]) or "none"
    query_params = ", ".join(operation["query_params"]) or "none"
    body_schema = operation["body_schema"] or "none"
    responses = ", ".join(operation["responses"]) or "none"

    lines = [
        f"{operation['method']} {operation['path']}",
        f"  tags: {', '.join(operation['tags'])}",
        f"  operation_id: {operation['operation_id'] or 'missing'}",
        f"  summary: {operation['summary'] or 'No summary in snapshot.'}",
        f"  auth: {auth}",
        f"  path_params: {path_params}",
        f"  query_params: {query_params}",
        f"  body_schema: {body_schema}",
        f"  responses: {responses}",
    ]
    if show_schema and operation["body_schema"] and not operation["body_schema"].startswith("[]"):
        lines.append(format_schema(spec, operation["body_schema"]))
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, default=DEFAULT_SNAPSHOT_PATH, help="Local snapshot path")
    parser.add_argument("--match", help="Substring match across path, summary, operation id, tag, and body schema")
    parser.add_argument("--tag", help="Filter by tag name")
    parser.add_argument("--method", help="Filter by HTTP method", choices=["GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"])
    parser.add_argument("--path-prefix", help="Filter by exact leading path prefix, for example /repos/{owner}/{repo}/pulls")
    parser.add_argument("--schema", help="Print a schema from the local definitions map")
    parser.add_argument("--show-schema", action="store_true", help="Print body schema details next to each operation")
    parser.add_argument("--list-tags", action="store_true", help="List tag names and operation counts")
    parser.add_argument("--limit", type=int, default=20, help="Maximum operations to print")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    spec = load_snapshot(args.snapshot)
    operations = iter_operations(spec)

    if args.schema:
        print(format_schema(spec, args.schema))
        return 0

    if args.list_tags:
        counts: dict[str, int] = {}
        for operation in operations:
            for tag in operation["tags"]:
                counts[tag] = counts.get(tag, 0) + 1
        for tag, count in sorted(counts.items(), key=lambda item: (-item[1], item[0].lower())):
            print(f"{tag}\t{count}")
        return 0

    filtered = [operation for operation in operations if matches(operation, args)]
    for operation in filtered[: args.limit]:
        print(render_operation(spec, operation, args.show_schema))
        print()

    print(f"matches={len(filtered)} shown={min(len(filtered), args.limit)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
