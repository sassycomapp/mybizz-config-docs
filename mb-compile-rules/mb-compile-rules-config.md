---
title: "mb-compile-rules-config"
doc-id: "mb-9fcb2ee6"
updated: "2026-12-29"
type: system
tags: ["security", "PDLF"]
aliases: ["mb-9fcb2ee6"]
---
# mb-compile-rules — Configuration

State of the skill. The procedure is its canonical source; the rules themselves are recorded in [[[mybizz-config-docs:cupcake/cupcake-config]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-config.md) (L1).

| Setting | Value |
|---|---|
| Issuer | Mybizz |
| Canonical source | `C:\mybizz\mb-compile-rules\mb-compile-rules.md` |
| Installed copy | `~/.config/opencode/skills/mb-compile-rules/SKILL.md`, reached by Claude Code through the link `~/.claude/skills/mb-compile-rules`. Its body is identical to the source; its front matter holds `name` and `description` |
| Harness | Claude Code |
| Rule sources | `C:\dev\project-library-global\rules-cupcake-global\cup-(name).md` |
| Compiled rules and tests | `C:\dev\project-library-global\rules-cupcake-global\compiled\` |
| In force | `~/.config/cupcake/policies/claude/`, written only by `cupcake-switch.sh` |
| Package of a rule | `cupcake.global.policies.(name)`, with underscores |
| Id of a rule | `MYBIZZ-(NAME)` |
| Programs | `C:\mybizz\scripts\cupcake-gate.py`, `cupcake-test.py`, `cupcake-switch.sh` |

## Links

- **Uses:** [[[mybizz-config-docs:mb-compile-rules/mb-compile-rules-explainer]]](C:/mybizz/mybizz-config-docs/mb-compile-rules/mb-compile-rules-explainer.md) (what the system is and why); [[[mybizz-config-docs:mb-compile-rules/mb-compile-rules-reference]]](C:/mybizz/mybizz-config-docs/mb-compile-rules/mb-compile-rules-reference.md) (procedures and commands); [[[mybizz-config-docs:mb-compile-rules/mb-compile-rules-learnings]]](C:/mybizz/mybizz-config-docs/mb-compile-rules/mb-compile-rules-learnings.md) (what differs and why); [[[mybizz-config-docs:cupcake/cupcake-reference]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-reference.md) (how rules load); [[[mybizz-config-docs:cupcake/cupcake-config]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-config.md) (rules state).
- **Topics:** security; PDLF.
