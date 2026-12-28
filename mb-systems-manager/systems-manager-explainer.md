---
title: "systems-manager-explainer"
updated: "2026-12-28"
doc-id: "mb-fc7b152a"
---
# Systems Manager: Explainer

## What it is

The Systems Manager makes sure that every piece of PDLF work starts from the right documents and ends in agreement with them. It has two halves. The guide is an agent that finds the governing documents and writes them into a job sheet. The lock is a rule in the ledger that refuses to start work without a job sheet, and refuses to close work until the evidence shows that the rules were opened and followed.

## Why it exists

Mybizz keeps its rules in a few thousand linked documents. A session's memory holds only a small part of them, and loses even that when it fills up. A session that relies on what it read earlier misses rules without noticing, and then reports that all is well. So no session relies on its memory: each rule is opened at its source when the work that needs it begins, and the proof comes from the session's record and from tests, never from the session's own word.

## How it works

1. The orchestrator asks the Systems Manager for a step's task map. It cuts the step into tasks that each fit one session.
2. For each task it writes a job sheet: the work, the rules by document and heading, the skills and the checks.
3. The orchestrator chooses the lightest model that does the task well, and starts the session. The ledger lets the task start only with its job sheet.
4. When the work is done, a program compares the job sheet with the session's record and tests the result.
5. The Systems Manager, called fresh, reads the finished work and passes its method. The orchestrator passes its quality. The session that did the work can give neither pass.
6. The ledger closes the task only with all three, on exactly the content that was read. The step closes with its last task.

## Why it is built this way

- **Links first, then the disk, then GBrain.** Links say what a document is to the work. The folders are listed too, so that a missing link cannot hide a document. GBrain finds what neither names.
- **The rule sits in the database.** It holds whatever command an agent uses.
- **The passes come from evidence.** The program reads from Claude Code's own record who gives a pass, and whether that reader opened the work.
- **When the check cannot run, the task stays open.** Only David can release it by hand, and the release is recorded with its reason.
- **It names no product.** The same agent and programs serve every project.

## What it does not prove

It proves that a rule was opened in time and that the tests hold. Whether the sense is right rests on two readers who did not do the work. A person with David's own access to the computer can go around it; it protects against mistakes and shortcuts of agents, not against an attack.

## Links

- **Uses:** [[[mybizz-config-docs:mb-systems-manager/systems-manager-config]]](C:/mybizz/mybizz-config-docs/mb-systems-manager/systems-manager-config.md); [[[mybizz-config-docs:mb-systems-manager/systems-manager-reference]]](C:/mybizz/mybizz-config-docs/mb-systems-manager/systems-manager-reference.md); [[[pdlf:pdlf-library/adr-local/global-content-discovery-and-application-discipline]]](C:/pdlf/pdlf-library/adr-local/global-content-discovery-and-application-discipline.md) (the fault it answers); [[[mybizz-os-docs:os-reference-docs/documentation-linking-explainer]]](C:/mybizz/mybizz-os-docs/os-reference-docs/documentation-linking-explainer.md); [[[mybizz-os-docs:os-reference-docs/projects-explainer]]](C:/mybizz/mybizz-os-docs/os-reference-docs/projects-explainer.md).
- **Topics:** PDLF; documents.
