---
title: "claude-code-config"
updated: "2026-12-31"
doc-id: "mb-fbdee83e"
type: system
tags: ["PDLF", "AI and voice"]
aliases: ["mb-fbdee83e"]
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
| `/home/dev-p/claude-workspace/Projects-CS/.claude/settings.local.json` | Sessions started in `Projects-CS` (Mybizz-CS) | Project run settings | Developer approval |
| `/home/dev-p/claude-workspace/Projects-FDA/.claude/settings.local.json` | Sessions started in `Projects-FDA` (Mybizz-FDA) | Project run settings | Developer approval |
| `/home/dev-p/claude-workspace/Projects-Ecom/.claude/settings.local.json` | Sessions started in `Projects-Ecom` (Mybizz-Ecom) | Project run settings | Developer approval |
| `/home/dev-p/claude-workspace/Projects-Subs/.claude/settings.local.json` | Sessions started in `Projects-Subs` (Mybizz-Subs) | Project run settings | Developer approval |
| `/home/dev-p/claude-workspace/Projects-Mgmt/.claude/settings.local.json` | Sessions started in `Projects-Mgmt` (Mybizz management app, Mgmt) | Project run settings | Developer approval |
| `/home/dev-p/claude-workspace/.claude/settings.local.json` | Sessions started in `claude-workspace` | Read access to Claude Code's own folder | Developer approval |
| `/home/dev-p/.claude/CLAUDE.md` | Every session | The developer's standing instructions | Claude asks first |

## Global settings (`~/.claude/settings.json`)

| Setting | Issuer standard | MyBizz value | Learning |
|---|---|---|---|
| `model` | — | `claude-sonnet-5-5` | |
| `env.CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` | `3` | `4`: a review run by a helper of a subagent needs one level more | |
| `permissions.disableAutoMode` | not set | `disable` | L2 |
| `permissions.additionalDirectories` | none | `/mnt/c/dev`, `/mnt/c/pdlf`, `/mnt/c/mybizz`, `/mnt/c/data-mybizz-mgt` | |
| `permissions.allow` | — | Read anywhere; `bash /mnt/c/mybizz/scripts/pdlf-sql.sh`; `bash /mnt/c/mybizz/scripts/pdlf-commit.sh`; `python3 /mnt/c/mybizz/scripts/pdlf-task.py`; `gbrain`; `bash /mnt/c/dev/project-library-global/test-suite/tools/ts_local.sh` on a folder under `/mnt/c/dev/dev-*` with `start`, `stop`, `run` of `pytest`, `ts_signin.py` and `ts_load.py`, `run-hosted` of `ts_signin.py`, `browse`, `image-start` and `image-stop`; Edit in `C:\temp`; the GBrain tools `search`, `get_page`, `list_pages`, `get_links`, `get_backlinks` and `traverse_graph`; the skills `plan-ceo-review`, `plan-eng-review` and `design-consultation`; `mcp__claude-in-chrome__*`, which Cupcake closes to the agents | L4 |
| `permissions.deny` | — | Read of `.env*` in the session's folder, of the `.env` of `mb-1-fda-app1` and `mb-3-cs-app1`, `~/.secrets/`, `~/.pgpass`, `~/.mybizz-test-secrets/` and `%APPDATA%\postgresql\`; any command containing `cookie-import-browser`. Everything else that is refused is refused by Cupcake | |
| `permissions.ask` | — | `WebFetch`; `WebSearch` | L9 |
| `hooks.PreToolUse` | none | Matcher `*` runs `python3 /mnt/c/mybizz/scripts/cupcake-gate.py`, limit 300 seconds: Cupcake judges every tool call ([[[mybizz-config-docs:cupcake/cupcake-config]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-config.md)) | L9 |
| `sandbox.enabled` | `false` | `true` | |
| `sandbox.failIfUnavailable` | `false` | `true` | |
| `sandbox.autoAllowBashIfSandboxed` | `false` | `true` | |
| `sandbox.excludedCommands` | none | `bash /mnt/c/mybizz/scripts/pdlf-sql.sh *`, `bash /mnt/c/mybizz/scripts/pdlf-commit.sh *`, `python3 /mnt/c/mybizz/scripts/pdlf-task.py *`, `gbrain *`, `bash /mnt/c/dev/project-library-global/test-suite/tools/ts_local.sh *`, `powershell.exe *`, `cmd.exe *` | L5 |
| `sandbox.network.allowedDomains` | none | `github.com`, `api.github.com`, `raw.githubusercontent.com`, `api.openai.com`, `api.voyageai.com`, `mybizz.live`, `*.mybizz.live`, `pypi.org` | |
| `sandbox.filesystem.denyRead` | issuer's credential list | adds the `.env` files of PDLF, the memory governor, `mb-1-fda-app1` and `mb-3-cs-app1`; `~/.gbrain/config.json`, `~/.secrets`, `~/.pgpass`, `~/.mybizz-test-secrets`, `%APPDATA%\postgresql` | |
| `sandbox.filesystem.denyWrite` | — | `~/.claude/settings.json`, `~/.config/cupcake`, the control programs in `C:\mybizz\scripts\` and its folder `agents\`, `mb-compile-rules`, `rules-cupcake-global` and `test-suite\tools`. It stops a program that writes while it runs, which Cupcake cannot see | |

## Project run settings (`Projects-<name>/.claude/settings.local.json`)

One file per project workspace, the same in every one except the project folder: `Projects-CS` (`dev-mb-3-cs`), `Projects-FDA` (`dev-mb-1-fda`), `Projects-Ecom` (`dev-mb-4-ecom`), `Projects-Subs` (`dev-mb-2-subs`), `Projects-Mgmt` (`dev-mb-5-mgmt`).

| Setting | MyBizz value | Learning |
|---|---|---|
| `agent` | `controller`: every session opened in the workspace is the Controller of the Agency | |
| `permissions.defaultMode` | `acceptEdits` | L1 |
| `permissions.additionalDirectories` | The project folder `/mnt/c/dev/dev-{slug}`, `project-library-global`, and `/home/dev-p/.gstack`, where GStack writes its working files | |
| `sandbox.filesystem.allowWrite` | The project folder, `project-library-global` and `/home/dev-p/.gstack` | |
| `sandbox.filesystem.denyWrite` | `C:\pdlf`, `C:\mybizz`, `C:\data-mybizz-mgt`, `dev-m3-custom-theme`, the other four project folders and the project's own App 2. For the file tools, `cup-project-write-boundary` holds the same limit | |

## Agents

| Agent | Source | Installed copy |
|---|---|---|
| `controller`, `librarian`, `orchestrator`, `qc` | `C:\mybizz\scripts\agents\{name}.md` | `~/.claude/agents/{name}.md`, put in place by the developer. Their values: [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md) |

## Skills

Claude Code reads personal skills from `~/.claude/skills/`. Each skill has one installed copy; Claude Code reaches it through a link, so OpenCode and Claude Code always run the same text.

| Skills | Installed copy | How Claude Code reaches it | Kept current by |
|---|---|---|---|
| Matt Pocock's skills and Anvil's skills | `~/.agents/skills/<name>` (links to `C:\mybizz\matt-pocock-skills-source` and `C:\mybizz\anvil-agent-references`) | Link `~/.claude/skills/<name>` | The source clones |
| `mb-*` skills, `pdlf-init`, `archify`, `secure-software-engineering`, `security-audit-methodology` | `~/.config/opencode/skills/<name>` | Link `~/.claude/skills/<name>` | `commit-all.sh` (body of `C:\mybizz\mb-<name>\mb-<name>.md`; whole `pdlf-init` file from `C:\pdlf\pdlf-library\skills-local\pdlf-init\SKILL.md`) |
| `graphify` | `~/.claude/skills/graphify` (copied from the installed `graphifyy` package, Claude Code version) | Direct | Copied again by the install script after a graphify upgrade |
| gstack | `C:\mybizz\gstack` (gstack's own Claude Code install, `./setup --host claude`, no hooks) | gstack's links in `~/.claude/skills` | gstack's setup |
| `wireframe` | `~/.claude/skills/wireframe` | Direct | — |

| Item | Value |
|---|---|
| Install script | `C:\mybizz\scripts\install-claude-skills.sh`, run by the developer |
| Check script | `C:\mybizz\scripts\verify-claude-skills.sh`, read-only; every skill PDLF calls must pass |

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
| Governance proof test | Run in a new session of each project workspace after its settings change; procedure in [[[mybizz-config-docs:claude-code/claude-code-reference]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-reference.md) |

## Links

- **Uses:** [[[mybizz-config-docs:claude-code/claude-code-explainer]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-explainer.md) (what the system is and why); [[[mybizz-config-docs:claude-code/claude-code-reference]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-reference.md) (procedures and commands); [[[mybizz-config-docs:claude-code/claude-code-learnings]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-learnings.md) (what differs and why); [[[mybizz-config-docs:cupcake/cupcake-config]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-config.md) (rules enforced on the agent); [[[mybizz-config-docs:postgresql/postgresql-reference]]](C:/mybizz/mybizz-config-docs/postgresql/postgresql-reference.md) (database access).
- **Topics:** PDLF; AI and voice.
