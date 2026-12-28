---
title: "systems-manager-config"
updated: "2026-12-28"
doc-id: "mb-258af7f5"
---
# Systems Manager: Configuration

The fixed values of the Systems Manager and the lock. Agent-facing. What it does, in order: [[[mybizz-config-docs:mb-systems-manager/systems-manager-reference]]](C:/mybizz/mybizz-config-docs/mb-systems-manager/systems-manager-reference.md). What it is and why: [[[mybizz-config-docs:mb-systems-manager/systems-manager-explainer]]](C:/mybizz/mybizz-config-docs/mb-systems-manager/systems-manager-explainer.md).

## Identity

| Item | Value |
|---|---|
| Issuer | Mybizz |
| What it is | An agent of Claude Code, called with the Agent tool as `systems-manager` |
| Source | `C:\mybizz\scripts\agents\systems-manager.md` |
| Installed copy | `~/.claude/agents/systems-manager.md`, put in place by David with `install-pdlf-lock.sh` |
| Called by | The orchestrator, PDLF's leading session, fresh for every map, sheet and reading |
| Model | `opus`, because its judgement decides what every other session reads |

## The programs

| Program | What it does | Who runs it |
|---|---|---|
| `reading-list.py` | The documents that govern a step or tickets, for one project and run | Any agent |
| `map-links.py` | The links of one document, and which projects use it | Any agent |
| `check-screens.py` | Tests screen requirements against their rules | Any agent; a job sheet names it as a check |
| `check-task.py` | Compares a job sheet with the session's record, and tests the finished work | Any agent; it records nothing |
| `pdlf-task.py` | Records maps, sheets, starts, passes and closes in the ledger, from evidence | As the table below |
| `pdlf-release.sh` | Releases one task by hand | David only |
| `build-sysmap.py` | Builds the system map | Any agent with leave to write there |
| `install-pdlf-lock.sh` | Puts the lock, the agent and the settings in place | David only |

All are in `/mnt/c/mybizz/scripts/`. `pdlf-task.py` reaches the ledger as `pdlf_checker`, whose password Windows holds and no agent reads.

| Command of `pdlf-task.py` | Run by |
|---|---|
| `map`, `sheet`, `method` | The Systems Manager; refused for any other agent |
| `start`, `check`, `close` | The session that does the task |
| `quality` | The orchestrator; for a task the leading session did itself, a fresh helper |
| `show` | Any agent |

## Files

All are in the project library, `pdlf-outputs\{step folder}\tasks\`; for a ticket, `pdlf-outputs\e39\tasks\`. `{part}` is empty, or the ticket followed by a hyphen.

| File | Name |
|---|---|
| Task map | `{slug}-{step folder}-{run}-{part}map.yaml` |
| Job sheet | `{slug}-{step folder}-{run}-{part}task-{nn}.yaml` |
| Verdict of the method | `{slug}-{step folder}-{run}-{part}task-{nn}-method.yaml` |
| Verdict of the quality | `{slug}-{step folder}-{run}-{part}task-{nn}-quality.yaml` |

The fields of a job sheet are listed at the head of `check-task.py`; those of a map and a verdict at the head of `pdlf-task.py`.

## Limits

| Item | Value |
|---|---|
| What a task must open | At most 400,000 characters, about a third of a session's memory. `check-task.py` refuses a larger job sheet |
| A line counts as opened | When its text is in the session's record. Lines of 40 characters or more are counted |
| A rule counts as opened in time | When all its lines reached the session before the first writing of the output it governs, and again after each clearing of the session's memory in which that output is written |
| Check programs a job sheet may run | `check-screens.py`. A new one is added to `PROGRAMS` in `check-task.py`, with its tests |

## The lock

| Item | Value |
|---|---|
| Where | The ledger, table `tasks` and the rules `tasks_guard`, `steps_guard` and `steps_reopened`, from `pdlf-lock.sql` |
| A task starts | Only with a recorded job sheet |
| A task closes | Only with the evidence check, the method and the quality passed on the same content, by three different hands, and no open finding. A finding that waits for something that does not exist yet has the label `ready-for-human` and is named in a file of `planned-work` |
| A step closes or is skipped | Only when every task of its map is closed. Steps 02 to 10 are David's own answers and have no task |
| Steps 35 to 38A, 40 and 40B of a ticket | Close while the ticket's task is under way; Step 39 closes when that task has closed |
| A step opened again | Loses its tasks, which are done again |
| Released by hand | `bash /mnt/c/mybizz/scripts/pdlf-release.sh {slug} {run} {step} {task} "{reason}" [{ticket}]`, by David, with the password of `pdlf_developer` |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) (the ledger); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (closing a step).
- **Uses:** [[[mybizz-config-docs:mb-systems-manager/systems-manager-reference]]](C:/mybizz/mybizz-config-docs/mb-systems-manager/systems-manager-reference.md); [[[mybizz-config-docs:mb-systems-manager/systems-manager-explainer]]](C:/mybizz/mybizz-config-docs/mb-systems-manager/systems-manager-explainer.md); [[[mybizz-config-docs:claude-code/claude-code-config]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-config.md) (settings and workspaces).
- **Topics:** PDLF; documents; database.
