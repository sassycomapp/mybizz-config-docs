---
title: "2026-12-16-feature-organisation-and-scoping-operation"
doc-id: "mb-52737465"
updated: "2026-12-16"
type: record
aliases: ["mb-52737465"]
---
# Session 2026-12-16 — Feature organisation standard and the scoping operation

Workspace: `Projects-Global` (cross-project).

## What was done, with evidence

- **Phase 1, standard and register.** New `docstd-feature-organisation` (`project-library-global/docs-standard-global`): shared features in `shared-features/shared-f-nnn`, project features in `{slug}-project-library/features/{slug}-f-nnn`, adaptations in `-a` folders holding only the difference. One register, `mybizz-feature-register.md`, numbering f-001 to f-069 (old G-, FDA-, SUB-, CS-, ECOM- numbers renumbered everywhere). `mybizz-feature-list.md` deleted; the client-facing feature lists of FDA, Subs and CS moved to `data-mybizz-mgt/business/`. Template, PDLF Step 11 and learning L13 updated.
- **Phase 2, feature folders.** The schema split into 51 feature `schema.md` files; `authoritative-schema.md` now holds only rules, column types and 8 unowned tables. Schema scope files deleted; whole tables are applied. 21 specifications, policies, research files and ADRs moved into feature folders; project feature sections moved into `specification.md` / `scope.md`. PDLF Step 17 builds from feature `schema.md` files.
- **Phase 3, names.** "App 5" as a product name replaced by Mgmt in 202 files (kept as a position in the five-app structure); product uses of "shop" replaced by Ecom; shared tables renamed `sales_orders`, `selling_settings`, `selling_counters`, column `selling_open`; settings `mgmt_endpoint`, `mgmt_bearer_token`.
- **Phase 4, screens and tickets.** Screen requirements move from per-form `ui\` files to one `screens.md` per feature (model `docstd-screens-model`); tickets named `{nn}-f-nnn-{name}.md`. PDLF Steps 19, 22, 23, 26, 31, 34, 35–37, `spec-ui-standards`, `spec-nomenclature` and `mb-form-builder` updated; template `ui\` removed.
- **Fixes.** Template matrix pointed to the deleted `templates-global`; now points to `spec-ui-standards` section 3. `project-template` added to `commit-all.sh` (no commit hook, on purpose).
- **Scoping operation.** David handed Claude ownership. Tracker `project-library-global/planned-work/scoping-operation.md` created; `docstd-feature-scoping` and the new `/plan-feature f-nnn` written; decision 14 recorded. Stage 0 done.
- `mb-doc-check` reported no broken links in any changed repository after each phase; every commit-all run was clean.

## Decisions David set

- Adaptations hold only the difference from the shared feature.
- "Shop" and "App 5" are banned as product names only.
- Order: four products (mb-3-cs first), then mb-5-mgmt, then shared features, then project features; one product or feature per session (decision 14).
- Tracker updates need no approval; content changes are approved once per product or feature; intent questions go in batches with a recommendation.

## Quirks

- `~/.claude/CLAUDE.md` and `~/.claude/commands/*` are links to `data-mybizz-mgt/claude-files`; one copy serves both.
- The live Cloudflare DNS records `mb-3-cs-app5` and `mb-4-ecom-app5` keep their names; documents name them as they are.
- mb-3-cs material (old numbers, `ui\`, schema scope file) is left for its stage 1 rescoping.

## Open

- Next action is in the tracker, section 7: stage 1 with `mb-3-cs`. Open issues are in its section 6.
