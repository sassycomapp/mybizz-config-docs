---
title: "2026-12-16-scoping-access-and-doc-conflicts"
doc-id: "mb-c3c46ee7"
updated: "2026-12-16"
type: record
aliases: ["mb-c3c46ee7"]
---
# Session 2026-12-16 — Scoping access across projects, and four document conflicts

Workspace: `Projects-Global` (cross-project).

## What was done, with evidence

- **Scoping access question.** David proposed that each project workspace reads its own project and `project-library-global`, writes only its own folder, and that `Projects-Global` reads all projects. The real settings showed that this already holds: `~/.claude/settings.json` allows reading anywhere for every session, and each `Projects-<name>/.claude/settings.local.json` writes only to its own `dev-{slug}` folder. David concluded the discussion is resolved, with no settings change.
- **`projects-config.md`** (`mybizz-os-docs`): the `mb-5-mgmt` row now names workspace `Projects-Mgmt`, folder `C:\dev\dev-mb-5-mgmt` and its `AGENTS.md`; the "Open items" section is deleted (final documents hold no open questions; both items were already stated elsewhere in the file).
- **`claude-code-config.md`** (`mybizz-config-docs`): `Projects-Mgmt` added to the settings files table and the project workspace list; "other four project folders"; "ten folders".
- **`mybizz-structure.md`** (`mybizz-os-docs`): the State column of the suite table removed.
- `mb-doc-check check --root` ended "all clear" on `mybizz-os-docs` and `mybizz-config-docs`.

## Decisions David set

- `Projects-Global` keeps its write access to `C:\dev`, `C:\pdlf`, `C:\mybizz` and `C:\data-mybizz-mgt`, because cross-project document fixes need it.
- `mybizz-structure.md` holds no project state; a project's state lives in the PDLF ledger and the stage order of `mybizz-suite-design.md` section 3.
- `mybizz-suite-design.md` stays unchanged.

## Quirks

- The link check is not run by hand: the `mb-doc-check` hook runs inside every `commit-all.sh` commit; `check --root` is the read-only health report.
- The `Projects-FDA`, `Projects-Subs` and `Projects-Ecom` workspaces load an `AGENTS.md` that does not exist yet; PDLF Step 11 writes it.

## Open

Nothing open from this session.
