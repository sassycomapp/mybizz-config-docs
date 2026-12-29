---
title: "project-docs-explainer"
doc-id: "mb-9730dd51"
updated: "2026-12-28"
type: system
tags: ["documents", "PDLF"]
aliases: ["mb-9730dd51"]
---
# mb-project-docs — Explainer

*Companion note: current state in [[[mybizz-config-docs:mb-project-docs/project-docs-config]]](C:/mybizz/mybizz-config-docs/mb-project-docs/project-docs-config.md); usage and execution in [[[mybizz-config-docs:mb-project-docs/project-docs-reference]]](C:/mybizz/mybizz-config-docs/mb-project-docs/project-docs-reference.md).*

## What it is

Every project needs a place where anyone — a developer, an agent, someone new — can learn what the project is, what state it is in, and how to work in it. `mb-project-docs` keeps that place current. It maintains three files in each project's documentation repository: a config file that records the state, an `AGENTS.md` that tells agents how to work, and an explainer that says what the project is and why it is built the way it is. A short README points to all three as required reading.

The skill works on one project at a time, the one you are in. It does not hold anything about any particular project. It reads the project's real state and what the session changed, compares that with what the files say, and proposes the small changes that bring them up to date.

## What it can do

- Creates any of the three files that does not exist, and updates the ones that do.
- Checks what the files claim against the real state and lists what is no longer true.
- Adds what the session produced, each item to the one file that owns it.
- Keeps the README's summary and its pointers to the three files current.
- Prepares the project's `AGENTS.md` as a draft that you apply with one terminal line.
- Records what a session in an app's code repository learned in the project's documentation repository.
- Works the same for every project, whatever the project builds.

## Suitability

**Best for:** the end of a working session in one of the covered projects, when the state, the rules or a decision may have changed and the three files should say so.

**Good for:** the first time a project is documented in this form, when you describe the project and the skill creates the files from that and from the real state.

**Not good for:** documenting a tool, a skill or a service (right tool: `mb-sysdoc-creator`); keeping documents consistent with each other or their links correct (the commit hook does that); repositories that belong to no covered project; running across several projects at once.

## Why it works this way

**Why three files and not one.** A project's state, its working rules and its reasons change at different speeds and answer different questions. State goes stale when a setting changes, rules go stale when practice changes, reasons go stale only when a decision changes. Keeping them apart means an update touches only the file that is wrong.

**Why the reference is the `AGENTS.md`.** An agent's rules and a project's execution reference are the same content. Two files would hold the same facts twice and drift apart. So there is one file, `AGENTS.md`, and the reference exists only as the draft the skill prepares.

**Why the agent does not write `AGENTS.md`.** The rules in that file govern the agent. A rule that blocks the agent from editing its own rules would mean little if a skill could route around it. So the skill drafts the change, you see the lines that will change, and your terminal line applies it. The reference file is deleted afterwards so that no duplicate remains.

**Why small edits, and why the explainer is never regenerated.** State can be rediscovered from the files and the machine. Reasons and decisions cannot. A rewrite from scratch would lose the reasoning that explains why the project is as it is. So the skill edits the lines that are wrong and adds what is new.

**Why verification comes before writing.** Files that describe a project age quickly, and an unchecked claim becomes a false fact that everyone then trusts. A fact the skill cannot check becomes an open item, so the gap is visible instead of hidden.

**Why nothing is written into a code repository.** A code repository is an Anvil app, and Anvil serves every file under its `theme\assets` folder to anyone who has the link, without a sign-in. A project's state, rules and reasons are internal. So they live only in the project's documentation repository, and a session that works in an app's folder still writes there. This also gives each fact one home for the whole project.

**Why it runs at close-out.** That is the moment when you know what changed in the session, and the one moment you already approve things. The skill's changes join the single approval of the close-out and need no gate of their own.

**Where it sits.** It is a consumer of `repo-organization` for the facts about repositories and of the three-file specification for what each file holds. Its output is checked and linked by the commit hook.

## What has to happen

- The developer invokes it at close-out, through `/mb-close-out` (Step 3) or directly, approves its presentation once, and applies the `AGENTS.md` change with the terminal line it hands over.
- The files are committed with the developer's commit-all routine.
- The skill's source keeps step with `repo-organization`'s repository naming; a stale project table makes the skill stop in a renamed project folder.
- The commit hook keeps covering the documentation repositories, so the files' links stay checked and correct.

## Links

- **Uses:** [[[mybizz-config-docs:mb-project-docs/project-docs-config]]](C:/mybizz/mybizz-config-docs/mb-project-docs/project-docs-config.md) (current state); [[[mybizz-config-docs:mb-project-docs/project-docs-reference]]](C:/mybizz/mybizz-config-docs/mb-project-docs/project-docs-reference.md) (procedures and commands); [[[mybizz-config-docs:mb-project-docs/project-docs-learnings]]](C:/mybizz/mybizz-config-docs/mb-project-docs/project-docs-learnings.md) (what differs and why); [[[mybizz-os-docs:os-reference-docs/skills-catalog]]](C:/mybizz/mybizz-os-docs/os-reference-docs/skills-catalog.md) (skills list); [[[mybizz-os-docs:os-reference-docs/repo-organization]]](C:/mybizz/mybizz-os-docs/os-reference-docs/repo-organization.md) (repositories and sources).
- **Topics:** documents; PDLF.
