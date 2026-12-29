---
title: "claude-code-explainer"
updated: "2026-12-29"
doc-id: "mb-17d7736d"
type: system
tags: ["PDLF", "AI and voice"]
aliases: ["mb-17d7736d"]
---
# Claude Code — Explainer

## What it is

Claude Code is the AI coding agent that runs PDLF and Mybizz development work on the developer's PC, inside WSL, signed in with the developer's Claude subscription. It reads every local repository directly and reaches GBrain through its connector, so it works from the whole picture rather than from pasted extracts.

Claude Code is governed by three controls: permission rules in its settings files, an operating-system sandbox around every terminal command, and Cupcake, which judges every tool call against compiled rules before it happens. The PDLF gates are locked in the ledger database itself.

## What it can do

- Run PDLF from one planned stop to the next, each step in a session of its own, asking the developer only about intent, and reporting after each step.
- Save the work of a PDLF run in the project's own repositories, through one fixed doorway, `pdlf-commit.sh`.
- Write freely inside the business it is working on, and ask the developer before writing anywhere else.
- Reach the PDLF ledger through one fixed doorway, `pdlf-sql.sh`, as the agent user `pdlf_agent`.
- Use helper agents, which are held to exactly the same controls as the main session.

## Suitability

**Best for:** PDLF runs and Mybizz development, where seeing every repository and GBrain matters.

**Good for:** reviews, audits and documentation across repositories.

**Not good for:** anything the developer must authorise personally — commits and pushes outside a PDLF run's own project, releases, installs, gate approvals, changes to its own controls. Those stay with the developer by design.

## Why it works this way

**Cupcake beside the built-in controls.** The permission rules and the sandbox are the issuer's own mechanism. They decide by place and by command. Cupcake knows who acts and in which project, so it can hold each agent to its own limits, and it answers with the reason. An action must pass all three.

**A fence, not a list of forbidden words.** The sandbox restricts what a terminal command can physically write and which websites it can reach, whatever the command says. Word-matching rules can be worded around; a fence cannot. Windows programs cannot start inside the fence, which closes the route around it through Windows.

**Writes outside the business ask the developer.** Inside the business folder Claude works unhindered. A write anywhere else goes through the file tools, and the Claude app asks the developer with a button. This replaces `mg-grant`.

**Gates are locked in the database.** The agent user can read the gates table but not write it. Only `pdlf_developer`, whose password lives only in the password manager, can pass or reopen a gate, through `pdlf-gate.sh`. No wording of a command can get around a database permission.

**One doorway for saving.** Every Git command that changes history is refused. A PDLF run saves its work only through `pdlf-commit.sh`, which knows the project's own repositories by their GitHub addresses and refuses everything else: App 2, tags, private files, secrets. The developer can so leave a run to itself without unlocking Git.

**The test tools run outside the fence.** The test suite's runtime needs Docker, and the test browser needs to reach the app it tests, which the sandbox blocks. Only the named tools and actions are let through, and the browser's import of a person's own sign-ins is refused.

**Settings live where sessions start.** The desktop app starts each session in a workspace folder such as `Projects-CS`. Claude Code reads project settings only from the folder a session starts in, so each business's run settings live in its workspace folder.

**Auto mode is off.** Claude Code's auto mode approves actions without the developer. It is switched off for every session, so the mode is accept edits within the controls, and the developer is asked wherever the controls say so.

## What has to happen

- `bubblewrap` and `socat` stay installed in WSL; without them the sandbox cannot start and Claude Code refuses to run commands.
- Only the developer changes `~/.claude/settings.json`, the two ledger scripts, `pdlf-commit.sh` and Cupcake's files and programs; Claude is locked out of all of them.
- Each project gets its run settings in its own workspace folder before its first PDLF run.
- Every skill PDLF calls is installed for Claude Code by `install-claude-skills.sh` and passes `verify-claude-skills.sh` before a PDLF run starts. A skill is linked, never copied, so OpenCode and Claude Code always run the same text.
- `commit-all.sh` runs only while Claude is idle.
- After any change to the controls, the governance proof test is run again in a new session.

## Links

- **Uses:** [[[mybizz-config-docs:claude-code/claude-code-config]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-config.md) (current state); [[[mybizz-config-docs:claude-code/claude-code-reference]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-reference.md) (procedures and commands); [[[mybizz-config-docs:claude-code/claude-code-learnings]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-learnings.md) (what differs and why); [[[mybizz-config-docs:cupcake/cupcake-config]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-config.md) (rules enforced on the agent); [[[mybizz-config-docs:postgresql/postgresql-reference]]](C:/mybizz/mybizz-config-docs/postgresql/postgresql-reference.md) (database access).
- **Topics:** PDLF; AI and voice.
