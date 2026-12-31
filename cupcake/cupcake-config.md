---
title: "cupcake-config"
doc-id: "mb-afd0ad78"
updated: "2026-12-31"
type: system
tags: ["security", "PDLF"]
aliases: ["mb-afd0ad78"]
---
# Cupcake — Configuration

Canonical current-state configuration record. Agent-facing. States facts, not
history or rules — reasoning in [[[mybizz-config-docs:cupcake/cupcake-explainer|Mechanical Policy Enforcement for AI Coding Agents]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-explainer.md); procedures in
[[[mybizz-config-docs:cupcake/cupcake-reference|Cupcake Reference]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-reference.md).

## Identity

| Field | Value |
|---|---|
| Issuer | EQTYLab — engine and upstream documentation; MyBizz — plugin amendments, custom rules, grant tools |
| Installed version | `0.3.0` |
| Standard taken from | `github.com/eqtylab/cupcake` at tag `v0.3.0` |
| Last researched | 2026-10-31 |

## Engine and install

| Setting | Issuer standard | MyBizz value | Source | Learning |
|---|---|---|---|---|
| License | MIT (v0.3.0 LICENSE) | MIT | github.com/eqtylab/cupcake/blob/v0.3.0/LICENSE | |
| Binary | — | `/home/dev-p/.cupcake/bin/cupcake`, symlinked at `/usr/local/bin/cupcake` | developer terminal verification | |
| Underlying engine | OPA/Rego, compiled to WASM | OPA `1.19.1` at `/usr/local/bin/opa` (real file); `~/.cupcake/bin/opa` symlinks to it | `opa version`; v0.3.0 README | |
| Harness | OpenCode fully supported, alongside Claude Code, Cursor, Factory AI | OpenCode through the plugin, and Claude Code through the gate. Each has its own rules; neither reads the other's | v0.3.0 README harness table; live tests | |
| Plugin file | `~/.config/opencode/plugins/cupcake/` (global) or `.opencode/plugins/cupcake/` (project); a project copy overrides the global one | `~/.config/opencode/plugin/cupcake.js` — exactly one copy, never a project-local copy or symlink | v0.3.0 `agents/opencode/plugin-reference.md`; plugin-load log check; liveness probe | L9 |
| Global policy folder | — | OpenCode: `~/.config/cupcake/policies/opencode/`. Claude Code: `~/.config/cupcake/policies/claude/` | live inventory | |
| Fallback home | — | `~/.config/cupcake/fallback/.cupcake/` — global-only skeleton: `policies/opencode/cup-noop-fallback.rego` (input-gated, never fires), `system/evaluate.rego`, `helpers/commands.rego`, `rulebook.yml` (enables the builtins `git_pre_check` echo validation, `git_block_no_verify`, `protected_paths` for `/etc/`, `/System/`, `~/.ssh/` and `rulebook_security_guardrails` for `.cupcake/`, `.git/hooks/`; identical in `~/.cupcake/rulebook.yml`), `opencode.json` | fallback `rulebook.yml`; live inventory | |
| Evaluation failure default | `failMode` configurable per project; upstream default `closed` | `closed`: the plugin default; `~/.cupcake/opencode.json` and the fallback home's `opencode.json` also set `closed`; no project folder carries a skeleton that could override it | plugin source; v0.3.0 README security model; live fail-closed test | |
| Skeleton initialization | optional | none in any project folder: every OpenCode project evaluates through the fallback home. The one skeleton is `~/.cupcake` (the binaries' folder, and the session folder of `/home/dev-p`), holding the fallback home's four evaluator files and `opencode.json` = `{ "failMode": "closed" }` | live evaluation: all 29 OpenCode project folders deny a non-allowlisted fetch; live probe in `mb-3-cs-app1` denied | |
| Spawn cwd | — | the checker boots from the session's `.cupcake` skeleton dir when one exists, else from the fallback home; rules evaluate against the session cwd carried in the event | plugin source (spawn call) | |

## Claude Code

| Setting | Value |
|---|---|
| Connection | `hooks.PreToolUse` in `~/.claude/settings.json`, matcher `*`: `python3 /mnt/c/mybizz/scripts/cupcake-gate.py`, limit 300 seconds. After that limit Claude Code would go on without an answer, so the gate itself refuses 8 seconds earlier |
| The gate | `C:\mybizz\scripts\cupcake-gate.py`. It adds the facts of the call (who acts, the project, what is written, read, searched, started or contacted, and which agent a message goes to) and hands the call to Cupcake, limit 45 seconds. Three calls are judged at the same time; the others wait their turn. It passes on a refusal, stays silent on "allow", and refuses on anything else |
| Rules in force | 12, with the shared file `cup-shared-facts.rego`, in `~/.config/cupcake/policies/claude/`. `rules.list` there names every file that must be present. What each rule refuses: [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md) |
| Rule sources | 12 `cup-(name).md` in `C:\dev\project-library-global\rules-cupcake-global\`; the compiled rules and `tests.json` in its folder `compiled\` |
| Switch and test program | `C:\mybizz\scripts\cupcake-switch.sh` (`install`, `on`, `off`, `status`) and `cupcake-test.py`; `install-agency.sh` runs them with the rest of the Agency. Run by the developer alone |
| Issuer's three builtins for Claude Code | Not in force; kept in `~/.config/cupcake/policies/bak/claude-builtins/`. The Mybizz rules cover their subjects |
| Fallback home | `~/.config/cupcake/fallback/.cupcake/policies/claude/` holds `cup-noop-fallback.rego` alone |
| Grants | None. The developer approves in the Claude app, or acts in the terminal |
| Time added to one tool call | 2.0 seconds alone; 4.3 seconds in the middle case with six calls at a time |
| Proof | 526 tests, judged by Cupcake at every install; the rules are kept only when none is wrong; a refusal and a permitted action in a live session |

## Rule estate (OpenCode)

| Setting | Issuer standard | MyBizz value | Source | Learning |
|---|---|---|---|---|
| Rule source location | — | OpenCode: `C:\dev\project-library-global\rules-cupcake-global-old\`. Claude Code: `C:\dev\project-library-global\rules-cupcake-global\`, below | live folder listing | |
| Deployment target | `cupcake.policies.*` for project-local | all rules global — `cupcake.global.policies.*` package namespace | v0.3.0 docs structure; live files | |
| Source↔deployed correspondence | — | 22 sources ↔ 21 deployed rule files, each with its source; the bash-governance source compiles into the cross-project rule file | live listings, both sides | |
| cup-block-task-tool.rego | — | blocks the `task` tool and known spawn-tool equivalents (checked against the denylist) | deployed file; source doc | |
| cup-block-anvil-yaml-writes.rego | — | any write to `anvil.yaml`, any Anvil project | deployed file; source doc | |
| cup-no_test_tampering.rego | — | deleting, skipping or gutting a test file | deployed file; source doc | |
| cup-no_verification_tampering.rego | — | writes to CI/CD, test-runner, coverage-threshold config | deployed file; source doc | |
| cup-no_disabling_security_tooling.rego | — | writes to security-tooling config (audit, SAST, secret-scan, pre-commit) | deployed file; source doc | |
| cup-no_suppression_directives_without_approval.rego | — | adding a lint/type-check suppression directive | deployed file; source doc | |
| cup-no_dependency_or_lockfile_changes_without_explicit_approval.rego | — | writes to known lockfiles | deployed file; source doc | |
| cup-no_unverified_dependencies.rego | — | installing a new package via any of 10 package managers | deployed file; source doc | |
| cup-no_autonomous_commits_pushes_merges_releases_or_deployments.rego | — | git commit/push/merge, running `commit-all.sh`, publish and deploy: always denied; no grant unlocks any of them | deployed file; source doc | |
| cup-no_rewriting_or_destroying_development_history.rego | — | force-push, rebase, amend, branch/tag deletion | deployed file; source doc | |
| cup-no_destructive_database_operations.rego | — | DROP (9 object types), unconditioned DELETE, TRUNCATE | deployed file; source doc | |
| cup-no_cross_project_filesystem_access_by_default.rego | — | writes outside the current project blocked unless `/tmp/`-exempt or granted; an agent in any repository of a business, `mb-5-mgmt` included, may write anywhere in that business's folder, by real path or link; skills-dir writes require a grant from every session; bash-mediated write shapes feed the same boundary; reads never blocked | deployed file | L3 |
| cup-no_access_to_secrets_unless_explicitly_required.rego | — | reading known secret-file patterns, via Read/Grep or bash | deployed file; source doc | |
| cup-no_agent_gate_approval.rego | — | agent bash may not run pdlf-gate.sh in any form except a whole shell segment ending pdlf-gate.sh --check, and may not write the PDLF ledger's gates table by SQL; SELECT stays free | deployed file; source doc | |
| cup-outbound_network_access_is_allowlist_only.rego | — | fetch/curl/wget to a domain outside the allowlist, minus loopback and developer-issued network grants | deployed file | |
| cup-no_autonomous_installation_or_connection_of_tools.rego | — | writes to `.mcp.json`, `opencode.json` or `opencode.jsonc`, and creating a new skill | deployed file; source doc | |
| cup-no_unapproved_executable_or_build_path_changes.rego | — | writes to CI workflows, Dockerfile, deploy config, `package.json` | deployed file; source doc | |
| cup-protected_ai_governance_files_may_not_be_modified.rego | — | any write to `AGENTS.md` or `CLAUDE.md` | deployed file; source doc | |
| cup-unexpected_instruction_shaped_files_must_be_treated_as_suspicious.rego | — | creating a new `SKILL.md` outside known skill locations | deployed file; source doc | |
| cup-the_ai_may_never_weaken_the_controls_governing_itself.rego | — | any write to `opencode.json` or `opencode.jsonc` (the whole file) or `spawn-tools-denylist.json`, by file tool or bash | deployed file; source doc | |
| cup-protect-cupcake-control-plane.rego | — | absolute, ungrantable block on the control plane: the live config folder, the plugin file, the rule-authoring source folder, any project `.cupcake/opencode.json`; denies invoking the grant tools by name in bash | deployed file | |
| builtin — system_protection.rego | shipped builtin | blocks access to critical system paths; bash indicators anchored to real path starts, `/dev/null` stream family exempted | deployed file | |
| builtin — sensitive_data_protection.rego | shipped builtin | amended by MyBizz: secret keywords (credential, secret, token, apikey, api_key, api-key, password, passwd) and data patterns (.db, .sqlite, session, cookie, database.yml/.json, connection.json, .htpasswd, wp-config.php) match on the file name only — never folders, never documents or code (.md, .py, .js, .ts, .tsx, .jsx, .html, .css, .rego, .sh); "auth" and "private" are not keywords; a Bash command is blocked only when a whole-word read command (cat, less, more, head, tail, grep, awk, sed) names a real secret path (.env files, key and certificate files, SSH keys, .aws/, .ssh/, .npmrc, .pypirc, .git-credentials, .netrc, .htpasswd, or a data file whose name carries a secret word); direct credential-store commands (security find-generic-password, security dump-keychain, gpg --export, ssh-add -l, aws configure get, gcloud auth print-access-token, docker login, git config --get) still block by name | deployed file | L12 |
| builtin — cupcake_exec_protection.rego | shipped builtin | blocks direct execution of the `cupcake` binary, including relative and wrapper forms; cannot see inside a script file's contents | deployed file | |
| Aggregator | — | `system/evaluate.rego` — not a rule | live inventory | |

## Governance configuration

| Setting | Issuer standard | MyBizz value | Source | Learning |
|---|---|---|---|---|
| Task tool at harness level | — | `"task": "deny"` in `~/.config/opencode/opencode.jsonc` | live config read | |
| Spawn-tool denylist | — | `["task", "delegate", "call_omo_agent", "agent_session_create"]` at `~/.config/opencode/spawn-tools-denylist.json` | live file read | |
| Third task-denial layer | — | standing skill-review habit in the global `AGENTS.md` — new tools checked for spawn capability before trust | `AGENTS.md` | |

## Grants

| Setting | Issuer standard | MyBizz value | Source | Learning |
|---|---|---|---|---|
| Grant tools | — | `mg-grant`, `mg-revoke`, `git-grant`, `net-grant`, `net-revoke` at `~/.config/cupcake/bin/`; developer-terminal only; the agent requests and never executes them | live folder listing | L1 |
| Path grants | — | `mg-grant --path <folder> --count N` → `cup-grants-data.rego` (package `grants_data`); 30-minute expiry hardcoded | grant-paths procedure; live file | |
| Commit allowances | — | none: no rule reads `cup-git-grants-data.rego`, so `git-grant` unlocks nothing | deployed file | |
| Network grants | — | `net-grant --domain <domain> --count N` → `cup-network-grants-data.rego` (package `network_grants_data`); 30-minute expiry hardcoded; domains lowercase, exact, no wildcards | live file | |
| Grants schema | — | `grants := { "<key>": {"count": N, "expires_at_ns": <epoch-ns>} }` — path grants keyed by canonical WSL path; generated in full by the tools on every call, never hand-edited; the plugin prunes expired entries and decrements on allowed actions, under a shared mkdir lock | live files | L2 |
| Decrement scope | — | file-tool writes decrement per allowed call; allowed fetches decrement per fetch; bash-mediated writes inside a granted path run without decrement until expiry; one allowed write decrements only its own path's entry; a write denied by another rule consumes no unit | plugin source; developer-accepted design; live test | |
| Outbound allowlist | — | exactly 11 domains: `github.com`, `api.github.com`, `codeload.github.com`, `raw.githubusercontent.com`, `pypi.org`, `files.pythonhosted.org`, `npmjs.com`, `registry.npmjs.org`, `registry.yarnpkg.com`, `cupcake.eqtylab.io`, `anvil.works`; loopback always allowed | rule file | |
| Backup files | — | backup files present in the plugin, policy, builtins and grant-tools folders; never loaded. Plugin restore point: `cupcake.js.bak-20261016-known-good` | live inventories | |

## Operational status

| Setting | Issuer standard | MyBizz value | Source | Learning |
|---|---|---|---|---|
| Enforcement state | — | Active and enforcing everywhere, with no per-folder preparation — standing policy | liveness probe (outbound fetch denied, plain read allowed); plugin-load log check; opa check clean | |

## Open items

None.

## Links

- **Uses:** [[[mybizz-config-docs:cupcake/cupcake-explainer]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-explainer.md) (what the system is and why); [[[mybizz-config-docs:cupcake/cupcake-reference]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-reference.md) (procedures and commands); [[[mybizz-config-docs:cupcake/cupcake-learnings]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-learnings.md) (what differs and why); [[[mybizz-config-docs:claude-code/claude-code-config]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-config.md) (the harness it guards); [[[mybizz-config-docs:opencode/opencode-config]]](C:/mybizz/mybizz-config-docs/opencode/opencode-config.md) (the other harness).
- **Topics:** security; PDLF.
