---
title: "claude-code-config"
updated: "2026-12-11"
doc-id: "mb-fbdee83e"
---
# Claude Code — Configuration

Canonical current-state configuration record. States facts, not history or rules — reasoning in [[[mybizz-config-docs:claude-code/claude-code-explainer]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-explainer.md); procedures in [[[mybizz-config-docs:claude-code/claude-code-reference]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-reference.md); departures from the standard in [[[mybizz-config-docs:claude-code/claude-code-learnings]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-learnings.md).

## Identity

| Field | Value |
|---|---|
| Issuer | Anthropic |
| Installed version | `2.1.330` |
| Program | `/home/dev-p/.local/bin/claude` → `/home/dev-p/.local/share/claude/versions/2.1.330` |
| Sign-in | The developer's Claude subscription (Pro); never `ANTHROPIC_API_KEY` |
| Runs in | WSL, through the Claude desktop app (Code tab) |

## Settings files

| File | Scope | Holds | Changed by |
|---|---|---|---|
| `/home/dev-p/.claude/settings.json` | Every session | Permission rules, sandbox, auto mode off | Developer only |
| `/home/dev-p/claude-workspace/Projects-CS/.claude/settings.local.json` | Sessions started in `Projects-CS` (Mybizz CS) | mb-3-cs run settings | Developer approval |
| `/home/dev-p/claude-workspace/.claude/settings.local.json` | Sessions started in `claude-workspace` | Read access to Claude Code's own folder | Developer approval |
| `/home/dev-p/.claude/CLAUDE.md` | Every session | The developer's standing instructions | Claude asks first |

## Global settings (`~/.claude/settings.json`)

| Setting | Issuer standard | MyBizz value | Learning |
|---|---|---|---|
| `model` | — | `claude-sonnet-5-5` | |
| `permissions.disableAutoMode` | not set | `disable` | L2 |
| `permissions.additionalDirectories` | none | `/mnt/c/dev`, `/mnt/c/pdlf`, `/mnt/c/mybizz`, `/mnt/c/data-mybizz-mgt` | |
| `permissions.allow` | — | Read anywhere; `bash /mnt/c/mybizz/scripts/pdlf-sql.sh` | |
| `permissions.deny` — secrets | — | Read of `.env*`, `~/.secrets/`, `~/.pgpass`, `C:\data-mybizz-mgt\credentials\`, `%APPDATA%\postgresql\` | |
| `permissions.deny` — Git | — | commit, push, merge, rebase, `reset --hard`, clean, `branch -D`, `tag -d` — each both as `git <cmd>` and `git * <cmd>`; `gh pr merge`, `gh release` | L4 |
| `permissions.deny` — installs | — | `sudo`, `apt`, `apt-get`, `pip install`, `pip3 install`, `npm install`, `npm i`, `bun add`, `bun install`, `claude mcp add`, `claude plugin install` | |
| `permissions.deny` — database | — | any command containing `DROP TABLE`, `DROP DATABASE` or `TRUNCATE` | |
| `permissions.deny` — Windows | — | `powershell.exe`, `cmd.exe` | |
| `permissions.deny` — controls | — | Edit of `~/.claude/settings.json`, `~/.config/cupcake/`, `pdlf-gate.sh`, `pdlf-sql.sh` | |
| `permissions.ask` | — | Edit of any `CLAUDE.md` or `AGENTS.md`; `WebFetch`; `WebSearch` | |
| `sandbox.enabled` | `false` | `true` | |
| `sandbox.failIfUnavailable` | `false` | `true` | |
| `sandbox.autoAllowBashIfSandboxed` | `false` | `true` | |
| `sandbox.excludedCommands` | none | `bash /mnt/c/mybizz/scripts/pdlf-sql.sh *` | L5 |
| `sandbox.network.allowedDomains` | none | `github.com`, `api.github.com`, `raw.githubusercontent.com`, `api.openai.com`, `api.voyageai.com` | |
| `sandbox.filesystem.denyRead` | issuer's credential list | adds `/mnt/c/pdlf/.env`, `~/.secrets`, `~/.pgpass`, `C:\data-mybizz-mgt\credentials`, `%APPDATA%\postgresql` | |
| `sandbox.filesystem.denyWrite` | — | `~/.claude/settings.json`, `~/.config/cupcake`, `pdlf-gate.sh`, `pdlf-sql.sh` | |

## mb-3-cs run settings (`Projects-CS/.claude/settings.local.json`)

| Setting | MyBizz value | Learning |
|---|---|---|
| `permissions.defaultMode` | `acceptEdits` | L1 |
| `permissions.additionalDirectories` | `/mnt/c/dev/dev-mb-3-cs` | |
| `permissions.ask` | Edit under `C:\pdlf`, `C:\mybizz`, `C:\data-mybizz-mgt`, `project-library-global`, `project-template`, `dev-mb-1-fda`, `dev-mb-2-subs`, `dev-mb-4-ecom`, `dev-m3-custom-theme` | |
| `sandbox.filesystem.allowWrite` | `/mnt/c/dev/dev-mb-3-cs` | |
| `sandbox.filesystem.denyWrite` | The same nine folders | |

## Sandbox prerequisites

| Item | Value |
|---|---|
| `bubblewrap` | `0.9.0-1ubuntu0.3` (Ubuntu package) |
| `socat` | `1.8.0.0-4ubuntu0.1` (Ubuntu package) |

## Ledger access

| Item | Value |
|---|---|
| Agent doorway | `C:\mybizz\scripts\pdlf-sql.sh`, signs in as `pdlf_agent`; runs outside the sandbox |
| Gate writes | `pdlf_developer` only, through `C:\mybizz\scripts\pdlf-gate.sh`; detail in [[[mybizz-config-docs:postgresql/postgresql-config]]](C:/mybizz/mybizz-config-docs/postgresql/postgresql-config.md) |

## Proof

| Item | Value |
|---|---|
| Governance proof test | Passed 2026-12-11, all tests, in a new `Projects-CS` session; procedure in [[[mybizz-config-docs:claude-code/claude-code-reference]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-reference.md) |
