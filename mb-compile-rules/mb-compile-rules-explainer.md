---
title: "mb-compile-rules-explainer"
doc-id: "mb-3c93f17d"
updated: "2026-12-29"
type: system
tags: ["security", "PDLF"]
aliases: ["mb-3c93f17d"]
---
# mb-compile-rules — Explainer

## What it is

This skill turns a rule written in plain language into a tested Cupcake rule for Claude Code. A rule an agent is told is a request. A rule Cupcake enforces holds every time. This skill is the only way from the first to the second.

## What it can do

- Write the compiled rule from its source, and the tests that try to break it.
- Preview the rule with OPA, on the tests and on real past tool calls.
- Hand the developer one command that has Cupcake judge every test and puts the rules in force only when all pass.

## Suitability

**Best for:** an action that must never happen, and that can be recognised from the action alone.

**Good for:** changing a rule, with every other rule tested again in the same run.

**Not good for:** judging whether work is good. That is the QC's inspection. The skill also never decides what should be blocked: the source does.

## Why it works this way

**The source is the rule.** The developer reads and approves plain language. The compiled file does what the source says, no more and no less.

**The agent never runs Cupcake.** An agent that could run its own guard could weaken it. The developer's run is the only proof.

**A preview is not a proof.** OPA judges the rule, but only Cupcake shows how Cupcake loads it. A rule with a wrong package name loads without a fault and never fires.

**All or nothing.** The rules go in force together, after every test has passed. When one fails, everything is put back, so Claude Code never works under a half-installed set.

**Facts, not words.** The gate works out what a call writes, reads, starts and contacts. Rules judge those facts, so another wording of the same action meets the same answer.

**Rules are controls themselves.** Nothing new is trusted before it is reviewed: [[[default:security-global/principles/sec-review-before-trust]]](C:/dev/project-library-global/security-global/principles/sec-review-before-trust.md), [[[default:security-global/principles/sec-defense-in-depth]]](C:/dev/project-library-global/security-global/principles/sec-defense-in-depth.md) and [[[default:security-global/infrastructure/sec-local-filesystem-access-boundary]]](C:/dev/project-library-global/security-global/infrastructure/sec-local-filesystem-access-boundary.md).

## What has to happen

- The developer approves the source, and runs the one command.
- The installed copy of the skill stays identical in body to its source.
- A rule whose source names something that is not in place waits for it.

## Links

- **Uses:** [[[mybizz-config-docs:mb-compile-rules/mb-compile-rules-config]]](C:/mybizz/mybizz-config-docs/mb-compile-rules/mb-compile-rules-config.md) (current state); [[[mybizz-config-docs:mb-compile-rules/mb-compile-rules-reference]]](C:/mybizz/mybizz-config-docs/mb-compile-rules/mb-compile-rules-reference.md) (procedures and commands); [[[mybizz-config-docs:mb-compile-rules/mb-compile-rules-learnings]]](C:/mybizz/mybizz-config-docs/mb-compile-rules/mb-compile-rules-learnings.md) (what differs and why); [[[mybizz-config-docs:cupcake/cupcake-reference]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-reference.md) (how rules load); [[[mybizz-config-docs:cupcake/cupcake-config]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-config.md) (rules state).
- **Topics:** security; PDLF.
