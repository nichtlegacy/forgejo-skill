# Forgejo MCP routing

Use the `forgejo` MCP server when the client exposes it and the requested operation is in the configured read-only allowlist. The machine-readable source for the expected tool set is [mcp-tools.json](mcp-tools.json).

## Selection rules

1. Use the MCP tool directly when it covers the requested read. Do not run `codex mcp`, Docker, the stdio launcher, or raw JSON-RPC merely to reach tools hidden by the client.
2. For a task that depends on account identity, call `get_my_user_info` before the repository operation. Call `get_forgejo_mcp_server_version` when compatibility or server identity matters. Routine reads do not need both preflight calls every time.
3. If the MCP server is absent, a tool is not exposed, or its response lacks required fields, use `scripts/forgejo_request.py` and the local Swagger references. State the fallback briefly.
4. Do not substitute a similarly named tool that is not exposed.
5. Keep mutations on the REST helper path with the write checks in `SKILL.md`. The local MCP profile intentionally exposes no write tools.
6. To wait for CI after a push, do not loop over `list_workflow_runs`; run `scripts/forgejo_ci_wait.py` as described in `SKILL.md`. MCP calls are for one-off reads.

## Enabled read tools

| Purpose | Tool calls |
| --- | --- |
| Server and identity | `get_forgejo_mcp_server_version`, `get_my_user_info` |
| Repository discovery | `list_my_repos`, `search_repos`, `get_repo` |
| Branches and content | `list_branches`, `list_repo_contents`, `get_repo_tree`, `get_file_content` |
| Commits and checks | `list_repo_commits`, `get_commit_statuses` (full 40-char SHA) |
| Actions | `list_workflow_runs`, `get_workflow_run`, `list_action_run_jobs`, `get_action_job_logs`, `list_action_run_artifacts`, `get_action_artifact` |
| Pull requests | `list_repo_pull_requests`, `get_pull_request_by_index`, `list_pull_request_files`, `get_pull_request_diff`, `list_pull_reviews`, `list_pull_review_comments` |
| Issues | `list_repo_issues`, `get_issue_by_index`, `list_issue_comments`, `search_issues` |
| Releases | `list_releases`, `get_release_by_id`, `get_release_by_tag`, `get_latest_release` |

Use the narrowest call that answers the question. Repository coordinates are `owner` and `repo`. For Actions, resolve a run before requesting its jobs, then resolve a job before requesting logs. Run-scoped tools take the database run ID that `list_workflow_runs` prints as `#1752`, not the UI run number. `get_action_job_logs` returns the tail by default and accepts `offset` and `max_bytes`.

## Safety boundary

Codex enforces `enabled_tools`. Claude Code has no per-tool allowlist for this server and sees every tool, including writes and deletes; the same rule applies there: use only the read tools above. The MCP server itself still advertises its complete registry over raw `tools/list`. Never treat raw server discovery as permission to call additional tools.

The allowlist was tested with forgejo-mcp v3.7.1. Older releases marked several reads as destructive. A Codex entry can therefore use `default_tools_approval_mode = "approve"` only after restricting exposure to the read-only allowlist. This setting does not authorize write tools or user-requested mutations.

Run the local configuration check after changing the MCP version, Codex configuration, or this reference:

```bash
python3 scripts/check_forgejo_mcp.py
```

The check compares `references/mcp-tools.json` with the configured Codex allowlist. It does not contact Forgejo or read the PAT.
