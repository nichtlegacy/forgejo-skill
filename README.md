# Forgejo Skills

Reusable skills for Forgejo-focused agents.

Current skill:

- `forgejo-api`: local Swagger mirror, task router, workflow playbooks, and query scripts for the Forgejo REST API, plus helpers that wait for Forgejo Actions CI after a push, show and control the Actions queue, diagnose runs and jobs, and manage registry tokens for image pushes

## Configuration

The helper scripts talk to one Forgejo instance:

```bash
export FORGEJO_URL=https://git.example.com
export FORGEJO_PAT=...            # or store it, see below
```

Instead of exporting the token, keep it out of your shell:

- macOS Keychain: `FORGEJO_URL=... skills/forgejo-api/scripts/store_forgejo_token.sh` (service `forgejo-api`, account = instance host)
- user env file: `FORGEJO_URL=... skills/forgejo-api/scripts/store_forgejo_env.sh` writes `FORGEJO_URL` and `FORGEJO_PAT` to `~/.config/forgejo-api/.env` with mode `600`

Optional:

- `FORGEJO_REMOTE_HOSTS`: comma-separated SSH aliases that point at the instance, so `forgejo_ci_wait.py` does not warn about them
- `FORGEJO_ADMIN_CMD`: command prefix that runs the Forgejo admin CLI, used by `forgejo_registry_token.py` to mint `write:package` tokens, for example `ssh forgejo-host sudo -u git forgejo --config /etc/forgejo/app.ini`
- `FORGEJO_SWAGGER_URL`: source for refreshing the local Swagger mirror

Wait for CI right after a push:

```bash
python3 skills/forgejo-api/scripts/forgejo_ci_wait.py
```

Show the Actions queue and control it:

```bash
python3 skills/forgejo-api/scripts/forgejo_queue.py list
python3 skills/forgejo-api/scripts/forgejo_queue.py cancel owner/repo#77
python3 skills/forgejo-api/scripts/forgejo_queue.py rerun owner/repo#77
python3 skills/forgejo-api/scripts/forgejo_queue.py prioritize owner/repo#77   # preview, --apply to do it
```

## Install

For Codex and other supported agents:

```bash
npx skills add nichtlegacy/forgejo-skill
```

Install just this skill from a multi-skill repo:

```bash
npx skills add nichtlegacy/forgejo-skill --skill forgejo-api
```

Local discovery check:

```bash
npx skills add ./ --list
```

## What This Repo Contains

```text
skills/
  forgejo-api/
    SKILL.md
    agents/openai.yaml
    references/
    scripts/
skills.sh.json
README.md
```

The actual installable skill package lives under `skills/forgejo-api/`. Root files are only for repository-level publishing and `skills.sh` presentation.

## Publish Notes

- `skills.sh.json` customizes the repository page on `skills.sh`
- after the repo is published and installed at least once through the CLI, `skills.sh` can pick it up for indexing
- the install command for Codex follows the current `skills.sh` guidance: `npx skills add nichtlegacy/forgejo-skill`

Repository links:

```text
GitHub:   https://github.com/nichtlegacy/forgejo-skill
skills.sh: https://www.skills.sh/nichtlegacy/forgejo-skill
```

## Local Maintenance

Refresh the Forgejo snapshot and generated references:

```bash
python3 skills/forgejo-api/scripts/refresh_forgejo_api_docs.py
```

Validate the packaged skill and, for Codex users, the MCP allowlist in `~/.codex/config.toml`:

```bash
python3 skills/forgejo-api/scripts/validate_skill.py
python3 skills/forgejo-api/scripts/check_forgejo_mcp.py
```
