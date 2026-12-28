---
title: "systems-manager-reference"
updated: "2026-12-28"
doc-id: "mb-6dc4bc43"
---
# Systems Manager: Reference

What the Systems Manager does, in order. Agent-facing. Fixed values: [[[mybizz-config-docs:mb-systems-manager/systems-manager-config]]](C:/mybizz/mybizz-config-docs/mb-systems-manager/systems-manager-config.md). What it is and why: [[[mybizz-config-docs:mb-systems-manager/systems-manager-explainer]]](C:/mybizz/mybizz-config-docs/mb-systems-manager/systems-manager-explainer.md). Read [[[mybizz-config-docs:mb-systems-manager/systems-manager-learnings]]](C:/mybizz/mybizz-config-docs/mb-systems-manager/systems-manager-learnings.md) in full first.

Every `pdlf-task.py` and `pdlf-sql.sh` command is run as a command of its own, exactly as written: no `cd`, no variable, no pipe or redirect, nothing joined to it. Written otherwise, it stays in the sandbox and cannot reach the ledger.

## Part 1: Map

The orchestrator names the project, the run, the step and, in the build loop, the ticket.

1. Read the step's configuration, reference and test specification in its phase folder under `/mnt/c/pdlf/app-factory/`.
2. Run the reading list: `python3 /mnt/c/mybizz/scripts/reading-list.py STEP PROJECT RUN`. For a ticket add `--ticket NUMBER`. Read what it says is not found: an output of a later step is no fault; anything else is corrected before the step starts.
3. Open each folder the list names, and add each file that bears on the step. Search GBrain on the step's subject across all sources, and add what the list does not hold. A document found only this way lacks a link: name it to the orchestrator.
4. Cut the step into tasks:
   - A task fits one session. What it must open stays within the limit of the configuration.
   - A broad step is cut by feature or group of features. A narrow, deep step stays whole.
   - Two tasks never write the same part of one file.
   - The last task of a step with several tasks checks all parts together, runs the step's own tests, and writes its receipt.
   - A ticket of the build loop is one task, recorded under Step 39. It covers Steps 35 to 39.
5. Write the map, and record it: `python3 /mnt/c/mybizz/scripts/pdlf-task.py map MAP`.
6. Go on with Part 2 for the first task that has no job sheet.

## Part 2: Sheet

7. Run the reading list for the tickets of the task, with `--sections` to see the headings.
8. For each piece of work the step's reference sets, write an item: what is done, its outputs as full paths, and the rules that govern it, each by document and heading. Open every rule you name, at that heading, and check that it does govern the item.
9. Sort every other document the list gives under "open", "built" and "tests":
   - `full`: the whole of it governs the whole task.
   - `pointers`: opened when the work touches it.
   - `scripts`: only programs use it.
   - `leave_out`: it does not govern this task, and why. Open it before you say so.
10. Name the GBrain searches and the skills.
11. Write the checks. Each names its rule. Where a check program or a test exists, use it; the rest you will read yourself. Every rule an item names has at least one check. Every test of the step's test specification that concerns the task has one.
12. State the difficulty: what makes the task easy or hard. The orchestrator chooses the model and effort from it.
13. Record it: `python3 /mnt/c/mybizz/scripts/pdlf-task.py sheet SHEET`. A refusal names what is missing. Correct the sheet, never by leaving out a document that governs.

A task that grew too big in its session stops at a finished item. Give its job sheet the items that are finished, add a task to the map for the rest, and record both.

## Part 3: Read

The orchestrator names the job sheet of a finished task whose evidence check has passed.

14. Run `python3 /mnt/c/mybizz/scripts/check-task.py work SHEET SESSION --since STARTED`, with the session and the start `pdlf-task.py show` gives. It lists what you must answer, as LOOK lines.
15. Read every output in full, with the Read tool, in parts where it is long. Open the rules at their headings, and compare. Look above all for what no program finds:
    - two documents that disagree, the matrix and the specifications included;
    - a person who may do on a screen what the rules forbid, or may not do what the rules allow;
    - work that is complete in form and wrong in sense;
    - something the scope asks for that nobody made.
16. Write the verdict:
    - `findings`: each with the place, the rule by document and section, and what must change. Empty for a pass.
    - `answers`: one for each LOOK line, copied exactly, with your answer and its source.
17. Record it: `python3 /mnt/c/mybizz/scripts/pdlf-task.py method SHEET VERDICT`. With findings it is refused, and the orchestrator returns the work to the same session. After the correction you are called again and read again.
18. For each finding, name what let it through: a rule nobody named, a missing link, a check that does not exist. The orchestrator has that corrected as well, so that the same fault cannot return.

## Checks of the Systems Manager itself

| Check | Method | Run by |
|---|---|---|
| Installed copy | `cmp /mnt/c/mybizz/scripts/agents/systems-manager.md ~/.claude/agents/systems-manager.md` says nothing | agent |
| The lock and the programs | `bash /mnt/c/mybizz/mybizz-config-docs/mb-systems-manager/tests/run-tests.sh`, outside the sandbox, ends with `OK` | agent |
| The system map | `python3 /mnt/c/mybizz/scripts/build-sysmap.py` says `up to date` | agent |
| The ledger has the lock | `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "SELECT tgname FROM pg_trigger WHERE NOT tgisinternal"` lists `tasks_guard`, `steps_guard` and `steps_reopened` | agent |

## Authoritative sources

| Source | Where |
|---|---|
| Agents of Claude Code | https://code.claude.com/docs/en/sub-agents |
| The programs | `C:\mybizz\scripts\`: `reading-list.py`, `check-task.py`, `check-screens.py`, `pdlf-task.py`, `map-links.py`, `build-sysmap.py`, `pdlf-lock.sql` |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how a step is run and closed).
- **Uses:** [[[mybizz-config-docs:mb-systems-manager/systems-manager-config]]](C:/mybizz/mybizz-config-docs/mb-systems-manager/systems-manager-config.md); [[[mybizz-config-docs:mb-systems-manager/systems-manager-learnings]]](C:/mybizz/mybizz-config-docs/mb-systems-manager/systems-manager-learnings.md); [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md); [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) (the tasks table); [[[mybizz-os-docs:os-reference-docs/documentation-linking-explainer]]](C:/mybizz/mybizz-os-docs/os-reference-docs/documentation-linking-explainer.md) (links and their kinds); [[[mybizz-os-docs:os-reference-docs/sysmap]]](C:/mybizz/mybizz-os-docs/os-reference-docs/sysmap.md).
- **Topics:** PDLF; documents.
