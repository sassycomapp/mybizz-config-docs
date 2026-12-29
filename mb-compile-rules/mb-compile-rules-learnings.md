---
title: "mb-compile-rules-learnings"
doc-id: "mb-5bf18b53"
updated: "2026-12-29"
type: system
tags: ["security", "PDLF"]
aliases: ["mb-5bf18b53"]
---
# mb-compile-rules — Learnings

What differs from, or adds to, the standard in the MyBizz setup, and why. Read
in full before any research, examination or proposal for this system.

| ID | Learning | Why it holds | Source |
|---|---|---|---|
| L1 | The rule estate — the plain-language sources in `rules-cupcake-global/` and the deployed rule files — is recorded in [[[mybizz-config-docs:cupcake/cupcake-config]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-config.md), not in this suite. This suite points to it and carries no estate rows. | Cupcake owns its rules; a second record of them here drifts. | Developer decision |
| L2 | A check that runs `cupcake` or `cupcake-switch.sh` belongs to the developer. A check that only reads files belongs to the agent. | The rule `cup-protect-governance-controls` refuses the programs to every agent. | Live tests |

## Links

- **Uses:** [[[mybizz-config-docs:mb-compile-rules/mb-compile-rules-explainer]]](C:/mybizz/mybizz-config-docs/mb-compile-rules/mb-compile-rules-explainer.md) (what the system is and why); [[[mybizz-config-docs:mb-compile-rules/mb-compile-rules-config]]](C:/mybizz/mybizz-config-docs/mb-compile-rules/mb-compile-rules-config.md) (current state); [[[mybizz-config-docs:mb-compile-rules/mb-compile-rules-reference]]](C:/mybizz/mybizz-config-docs/mb-compile-rules/mb-compile-rules-reference.md) (procedures and commands).
- **Topics:** security; PDLF.
