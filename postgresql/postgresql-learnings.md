---
title: "postgresql-learnings"
doc-id: "mb-9b586d8e"
updated: "2026-12-28"
type: system
tags: ["database", "security"]
aliases: ["mb-9b586d8e"]
---
# PostgreSQL — Learnings

What differs from, or adds to, the standard in the MyBizz setup, and why.
Read in full before any research, review or proposal for this system.

| ID | Learning | Why it holds | Source |
|---|---|---|---|
| L1 | Instance A listens on 5433, not the issuer's default port, because Windows port 5432 belongs to WSL's localhost relay to Instance B; every Instance A command carries `-p 5433` explicitly. | The only MyBizz setting that departs from an issuer-set value: the relay makes the default port serve Instance B on both sides of the WSL boundary, so an unnamed port silently reaches the wrong server. | Live port-listener checks; the issuer's documented default port in the PostgreSQL runtime configuration ([[[mybizz-config-docs:postgresql/postgresql-config\|Configuration]]](C:/mybizz/mybizz-config-docs/postgresql/postgresql-config.md), Instance A port row) |

## Links

- **Uses:** [[[mybizz-config-docs:postgresql/postgresql-explainer]]](C:/mybizz/mybizz-config-docs/postgresql/postgresql-explainer.md) (what the system is and why); [[[mybizz-config-docs:postgresql/postgresql-config]]](C:/mybizz/mybizz-config-docs/postgresql/postgresql-config.md) (current state); [[[mybizz-config-docs:postgresql/postgresql-reference]]](C:/mybizz/mybizz-config-docs/postgresql/postgresql-reference.md) (procedures and commands).
- **Topics:** database; security.
