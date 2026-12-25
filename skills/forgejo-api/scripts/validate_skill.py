#!/usr/bin/env python3
"""Validate the basic shape of the Forgejo API skill package."""

from __future__ import annotations

import re
from pathlib import Path

from refresh_forgejo_api_docs import ROOT, iter_operations, load_snapshot, slugify_tag


REQUIRED_FILES = [
    "SKILL.md",
    "agents/openai.yaml",
    "references/task-router.md",
    "references/scope-matrix.md",
    "references/failure-modes.md",
    "references/recipes.md",
    "references/overview.md",
    "references/http-patterns.md",
    "references/mcp.md",
    "references/mcp-tools.json",
    "references/schema-groups.md",
    "references/swagger/swagger.v1.json",
    "references/workflows/repo-and-content.md",
    "references/workflows/automation-and-actions.md",
    "references/workflows/actions-diagnostics.md",
    "references/workflows/collaboration-and-review.md",
    "references/workflows/admin-and-org.md",
    "references/workflows/release-and-packages.md",
    "scripts/refresh_forgejo_api_docs.py",
    "scripts/query_forgejo_api.py",
    "scripts/forgejo_request.py",
    "scripts/forgejo_ci_wait.py",
    "scripts/forgejo_queue.py",
    "scripts/forgejo_registry_token.py",
    "scripts/check_forgejo_mcp.py",
    "scripts/store_forgejo_env.sh",
    "scripts/store_forgejo_token.sh",
]


def validate_skill_frontmatter(skill_md: Path) -> list[str]:
    errors: list[str] = []
    content = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", content, re.DOTALL)
    if not match:
        return ["SKILL.md is missing YAML frontmatter"]

    frontmatter = match.group(1)
    if not re.search(r"^name:\s+[a-z0-9-]+$", frontmatter, re.MULTILINE):
        errors.append("SKILL.md frontmatter needs a hyphen-case name")
    if not re.search(r"^description:\s+.+$", frontmatter, re.MULTILINE):
        errors.append("SKILL.md frontmatter needs a description")
    return errors


def validate_required_files(root: Path) -> list[str]:
    errors: list[str] = []
    for relative_path in REQUIRED_FILES:
        if not (root / relative_path).exists():
            errors.append(f"Missing required file: {relative_path}")
    return errors


def validate_generated_tags(root: Path) -> list[str]:
    errors: list[str] = []
    spec = load_snapshot(root / "references/swagger/swagger.v1.json")
    operations = iter_operations(spec)
    expected_tags = {tag for operation in operations for tag in operation["tags"]}
    existing_tags = {path.stem for path in (root / "references/tags").glob("*.md")}

    missing = sorted(slugify_tag(tag) for tag in expected_tags if slugify_tag(tag) not in existing_tags)
    if missing:
        errors.append(f"Missing generated tag files: {', '.join(missing)}")
    if not operations:
        errors.append("No operations found in swagger snapshot")
    return errors


def validate_line_budgets(root: Path) -> list[str]:
    errors: list[str] = []
    skill_lines = len((root / "SKILL.md").read_text(encoding="utf-8").splitlines())
    if skill_lines > 140:
        errors.append(f"SKILL.md is too long for the current budget target: {skill_lines} lines")
    return errors


def main() -> int:
    root = ROOT
    errors = []
    errors.extend(validate_required_files(root))
    errors.extend(validate_skill_frontmatter(root / "SKILL.md"))

    tags_dir = root / "references/tags"
    if not tags_dir.exists():
        errors.append("Missing generated directory: references/tags")
    else:
        errors.extend(validate_generated_tags(root))
    errors.extend(validate_line_budgets(root))

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    spec = load_snapshot(root / "references/swagger/swagger.v1.json")
    operations = iter_operations(spec)
    print(
        "Skill package looks valid: "
        f"{len(spec.get('paths', {}))} paths, {len(operations)} operations, "
        f"{len(spec.get('definitions', {}))} definitions, "
        f"SKILL.md={len((root / 'SKILL.md').read_text(encoding='utf-8').splitlines())} lines."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
