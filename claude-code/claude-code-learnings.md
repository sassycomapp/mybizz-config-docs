---
title: "claude-code-learnings"
updated: "2026-12-31"
doc-id: "mb-e49b6f72"
type: system
tags: ["PDLF", "AI and voice"]
aliases: ["mb-e49b6f72"]
---
# Claude Code — Learnings

What differs from, or adds to, the standard in the MyBizz setup, and why. Read in full before any research, examination or proposal for this system.

| ID | Learning | Why it holds | Source |
|---|---|---|---|
| L1 | The desktop app starts each session in a workspace folder (`/home/dev-p/claude-workspace/Projects-<name>`), so a business's run settings live there. A settings file inside an app repository is never read. | Claude Code reads project settings only from the folder a session starts in. | Governance proof test, 2026-12-11 |
| L2 | Without `disableAutoMode`, the desktop app started sessions in auto mode, which approves actions without the developer. | Auto mode is never approved; switching it off in global settings applies to every session. | Governance proof test, 2026-12-11 |
| L3 | A password handed to a Windows program through `WSLENV` does not arrive. Scripts place it in the PowerShell command instead (`$env:PGPASSWORD='...'`), the method [[[mybizz-config-docs:postgresql/postgresql-reference]]](C:/mybizz/mybizz-config-docs/postgresql/postgresql-reference.md) documents. | `psql.exe` reported "no password supplied" with `WSLENV`; the PowerShell form works. | `pdlf-gate.sh --check`, 2026-12-11 |
| L4 | A permission rule of Claude Code compares the start of a command: one written as `git commit` does not catch `git -C <folder> commit`. Git commands are therefore refused by Cupcake, which reads every form. | A test commit went through before the second form was added. | Live test, 2026-12-11 |
| L5 | An entry in `sandbox.excludedCommands` is the command's start followed by ` *`, and takes effect only in a session started after the change. | Without the ` *`, and in the session that was running, `pdlf-sql.sh` stayed inside the sandbox and Windows could not start. | Live test, 2026-12-11 |
| L6 | While a sandboxed command runs, the sandbox places empty placeholder files (for example `.claude/`, `.mcp.json`) in the folders the session works in. `commit-all.sh` stages everything, so it runs only while Claude is idle. | A placeholder committed into a repository is a fault. | Claude Code sandbox behaviour; `git status` in `mybizz-scripts` |
| L7 | Windows programs cannot start inside the sandbox ("UtilBindVsockAnyPort: socket failed"). Anything that needs Windows, such as the ledger, runs through an excluded script. | The sandbox blocks the socket WSL uses to start Windows programs; this keeps Windows from being a route around the fence. | Live test, 2026-12-11 |
| L8 | When the developer denies an approval, Claude Code stops and waits for the next message. It is not frozen. | A denial ends the turn. | Governance proof test, 2026-12-11 |
| L9 | In Accept edits mode, Claude Code (2.1.345) writes inside the session's folders without asking, even where an ask rule applies; deny rules hold. Cupcake therefore refuses, never asks: file writes outside the project (`cup-project-write-boundary`), and every agent write to `CLAUDE.md` or `AGENTS.md` (`cup-protect-controls`). A hook that answers "ask" is not reliable either: in two proof tests on 2026-12-14 (Projects-FDA and Projects-Subs) the app recorded the approval as given by the user without David answering. | A probe `AGENTS.md`, covered by an ask rule, was written without a question; the Write tool reached `C:\pdlf` from `Projects-CS`. | Governance proof test and probe, 2026-12-14 |

## Links

- **Uses:** [[[mybizz-config-docs:claude-code/claude-code-explainer]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-explainer.md) (what the system is and why); [[[mybizz-config-docs:claude-code/claude-code-config]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-config.md) (current state); [[[mybizz-config-docs:claude-code/claude-code-reference]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-reference.md) (procedures and commands).
- **Topics:** PDLF; AI and voice.
