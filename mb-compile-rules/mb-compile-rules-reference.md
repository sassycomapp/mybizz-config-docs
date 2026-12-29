---
title: "mb-compile-rules-reference"
doc-id: "mb-c2e50820"
updated: "2026-12-29"
type: system
tags: ["security", "PDLF"]
aliases: ["mb-c2e50820"]
---
# mb-compile-rules — Reference

The authoritative procedure is the canonical source, `C:\mybizz\mb-compile-rules\mb-compile-rules.md`. Values: [[[mybizz-config-docs:mb-compile-rules/mb-compile-rules-config]]](C:/mybizz/mybizz-config-docs/mb-compile-rules/mb-compile-rules-config.md). Reasons: [[[mybizz-config-docs:mb-compile-rules/mb-compile-rules-explainer]]](C:/mybizz/mybizz-config-docs/mb-compile-rules/mb-compile-rules-explainer.md).

## Commands

| Purpose | Command | Run by |
|---|---|---|
| Compile one rule | `/mb-compile-rules (rule-name)` | developer, in Claude Code |
| Compile every rule that does not wait | `/mb-compile-rules all` | developer, in Claude Code |
| Check that the rules compile | `opa check --strict` on the folder `compiled\` | agent |
| See the facts of one call | `python3 /mnt/c/mybizz/scripts/cupcake-gate.py --facts`, the call on standard input | agent |
| Test all rules and put them in force | `wsl.exe bash /mnt/c/mybizz/scripts/cupcake-switch.sh install` | developer |

## Changing or removing a rule

1. Correct the source first.
2. Correct the compiled file and its tests.
3. The developer runs `install`. It puts everything back when a test fails.

To remove a rule, remove its compiled file and its tests, and run `install`.

## Checks

| Check | Method | Run by |
|---|---|---|
| Source and installed copy the same | Compare the two bodies, without front matter | agent |
| Compiled rules and rules in force the same | Compare the `cup-*.rego` files of the two folders | agent |
| Every rule in force has tests | `tests.json` holds one refused and one allowed test for each | agent |

## Do not

- Do not run `cupcake` or `cupcake-switch.sh` as an agent, or build a way round that.
- Do not take an OPA preview or a rehearsal for a proof.
- Do not place a rule file in Cupcake's folder by any other way than `cupcake-switch.sh`.
- Do not use `time.*`, `opa.runtime()` or any function that OPA does not build into WASM.

## Links

- **Uses:** [[[mybizz-config-docs:mb-compile-rules/mb-compile-rules-explainer]]](C:/mybizz/mybizz-config-docs/mb-compile-rules/mb-compile-rules-explainer.md) (what the system is and why); [[[mybizz-config-docs:mb-compile-rules/mb-compile-rules-config]]](C:/mybizz/mybizz-config-docs/mb-compile-rules/mb-compile-rules-config.md) (current state); [[[mybizz-config-docs:mb-compile-rules/mb-compile-rules-learnings]]](C:/mybizz/mybizz-config-docs/mb-compile-rules/mb-compile-rules-learnings.md) (what differs and why); [[[mybizz-config-docs:cupcake/cupcake-reference]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-reference.md) (how rules load); [[[mybizz-config-docs:cupcake/cupcake-config]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-config.md) (rules state).
- **Topics:** security; PDLF.
