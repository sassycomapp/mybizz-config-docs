---
title: "project-docs-config"
doc-id: "mb-f7c435e5"
updated: "2026-12-31"
type: system
tags: ["documents", "PDLF"]
aliases: ["mb-f7c435e5"]
---
# mb-project-docs — Config

## Identity

| Field | Value |
|---|---|
| Issuer | MyBizz |
| Installed version | `d5559aa` — the skill declares no version field |
| Standard taken from | `C:\mybizz\mb-project-docs\mb-project-docs.md` at `d5559aa` |
| Last researched | 2026-10-20 |

## Installed surface

| Setting | Issuer standard | MyBizz value | Source | Learning |
|---|---|---|---|---|
| Installed copy | `~/.config/opencode/skills/mb-project-docs/SKILL.md` | same | [[[mybizz-os-docs:os-reference-docs/skills-catalog]]](C:/mybizz/mybizz-os-docs/os-reference-docs/skills-catalog.md) | — |
| Authoritative copy | `C:\mybizz\mb-project-docs\mb-project-docs.md` (GitHub-backed public repository) | same | [[[mybizz-os-docs:os-reference-docs/skills-catalog]]](C:/mybizz/mybizz-os-docs/os-reference-docs/skills-catalog.md); [[[mybizz-os-docs:os-reference-docs/repo-organization]]](C:/mybizz/mybizz-os-docs/os-reference-docs/repo-organization.md) | — |
| Currency check | diff of the two copies' bodies — no version field exists | same; byte-identical below frontmatter | installed `SKILL.md`; source | — |
| Helper script | `C:\mybizz\scripts\agents-from-reference.sh` | same; behaviour verified against its recorded description | [[[mybizz-config-docs:mb-project-docs/project-docs-reference]]](C:/mybizz/mybizz-config-docs/mb-project-docs/project-docs-reference.md) § The copy line | — |

## Form

| Setting | Issuer standard | MyBizz value | Source | Learning |
|---|---|---|---|---|
| Invocation | `/mb-project-docs` — explicit invocation only, never auto-trigger | same | source frontmatter (description) | — |
| Scope of a run | the current project only | same | source, hard rule 1 | — |
| Language | natural-language procedure; no executable code of its own | same | source | — |
| Version field | none — frontmatter holds `name` and `description` only | same | installed `SKILL.md`; source | — |

## Project coverage

| Setting | Issuer standard | MyBizz value | Source | Learning |
|---|---|---|---|---|
| Covered projects | `mb-1-fda`, `mb-2-subs`, `mb-3-cs`, `mb-4-ecom`, `mb-5-mgmt`, `pdlf` | same | source Step 1; [[[mybizz-os-docs:os-reference-docs/repo-organization]]](C:/mybizz/mybizz-os-docs/os-reference-docs/repo-organization.md) § Names | — |
| Documentation repositories | `{slug}-project-library` under `C:\dev\dev-{slug}\`; `pdlf` at `C:\pdlf` | same | source Step 1; [[[mybizz-os-docs:os-reference-docs/repo-organization]]](C:/mybizz/mybizz-os-docs/os-reference-docs/repo-organization.md) | — |
| Code repositories | `{slug}-app1` (the development workspace) and `{slug}-app3`, and `mb-5-mgmt` for Mgmt; none for `pdlf` | same | source Step 1 | — |

## Destination

| Setting | Issuer standard | MyBizz value | Source | Learning |
|---|---|---|---|---|
| Every run | the root of the project's documentation repository, whichever of the project's repositories the session is in | same | source Step 2 | — |
| Code repository | never written: `theme\assets` is public | same | source hard rule 6 | — |

## Files written per project

| Setting | Issuer standard | MyBizz value | Source | Learning |
|---|---|---|---|---|
| `{slug}-config.md` | documentation repository root | same | source Steps 2, 5, 7 | — |
| `{slug}-reference.md` | same, then its body is copied over the agent file and the file deleted | same | source Steps 5, 7 | — |
| `{slug}-explainer.md` | documentation repository root | same | source Steps 2, 5, 7 | — |
| `{folder}-readme.md` | documentation repository root | same | source Step 5 | — |
| `AGENTS.md` / `agents.md` | written only by the developer's terminal line; never by the agent | same | source Step 7, hard rule 5 | — |

## Dependencies

| Setting | Issuer standard | MyBizz value | Source | Learning |
|---|---|---|---|---|
| Governing specification | `C:\mybizz\mybizz-config-docs\mb-sysdoc-creator\doc-suite-specification.md` | same, verified present | source, preamble | — |
| Facts about repositories | `C:\mybizz\mybizz-os-docs\os-reference-docs\repo-organization.md` — pointed to, never repeated | same, verified present | source Step 3 | — |

## Integration

| Setting | Issuer standard | MyBizz value | Source | Learning |
|---|---|---|---|---|
| Close-out | Step 3 of `/mb-close-out` runs the skill to its Step 6 inside the close-out gate, then runs its Step 7 | same, verified live | `~/.config/opencode/skills/mb-close-out/SKILL.md` | — |
| Global `AGENTS.md` | Rule "Project documents": agents read the README and the three files on entering a project | same, verified live | `~/.config/opencode/AGENTS.md` | — |
| Commit hook | covers the documentation repositories; code repositories are outside it | same | [[[mybizz-os-docs:os-reference-docs/repo-organization]]](C:/mybizz/mybizz-os-docs/os-reference-docs/repo-organization.md) § Commit hook | — |
| Git | documentation repositories committed with `commit-all.sh`; code repositories never written; `.gitignore` never touched | same | source Step 7, hard rules 6 and 7; [[[mybizz-os-docs:os-reference-docs/repo-organization]]](C:/mybizz/mybizz-os-docs/os-reference-docs/repo-organization.md) | — |
| Grants (OpenCode only) | a policy block ends in a developer-run `mg-grant` or `net-grant` | same, proved live | [[[mybizz-os-docs:operating-procedures/grant-paths]]](C:/mybizz/mybizz-os-docs/operating-procedures/grant-paths.md) | — |

## Open items

None.

## Links

- **Uses:** [[[mybizz-config-docs:mb-project-docs/project-docs-explainer]]](C:/mybizz/mybizz-config-docs/mb-project-docs/project-docs-explainer.md) (what the system is and why); [[[mybizz-config-docs:mb-project-docs/project-docs-reference]]](C:/mybizz/mybizz-config-docs/mb-project-docs/project-docs-reference.md) (procedures and commands); [[[mybizz-config-docs:mb-project-docs/project-docs-learnings]]](C:/mybizz/mybizz-config-docs/mb-project-docs/project-docs-learnings.md) (what differs and why); [[[mybizz-os-docs:os-reference-docs/skills-catalog]]](C:/mybizz/mybizz-os-docs/os-reference-docs/skills-catalog.md) (skills list); [[[mybizz-os-docs:os-reference-docs/repo-organization]]](C:/mybizz/mybizz-os-docs/os-reference-docs/repo-organization.md) (repositories and sources).
- **Topics:** documents; PDLF.
