---
title: "gbrain-learnings"
doc-id: "mb-26f4e9cf"
updated: "2026-12-28"
---
# GBrain — Learnings

What differs from, or adds to, the standard in the MyBizz setup, and why. Read
in full before any research, examination or proposal for this system.

| ID | Learning | Why it holds | Source |
|---|---|---|---|
| L1 | The reranker is on, using `voyage:rerank-2.5`. | GBrain ships with it off; reranking puts the right document first far more often. | `gbrain doctor` reranker_health; Voyage rerank documentation |
| L2 | `search.reranker.timeout_ms` is `20000`. | Voyage answers full requests in up to about ten seconds; GBrain's default of 5000 cuts them off. | GBrain `src/core/search/mode.ts` |
| L3 | `GBRAIN_QUERY_EMBED_TIMEOUT_MS` is `15000`. | OpenAI's first embedding call can take about seven seconds; GBrain's default of 6000 cuts it off. | GBrain `src/core/search/hybrid.ts` |
| L4 | WSL tries IPv4 addresses first (`/etc/gai.conf`). | WSL has no IPv6 route; Bun tries IPv6 first and hangs about ten seconds. | Measured with `curl -6` and Bun `fetch` |
| L5 | `systemd-timesyncd` is disabled in WSL. | Two time services made the WSL clock jump, which fired timeouts early. | `journalctl` "Clock change detected" |
| L6 | The Voyage payment method sits on the organization that holds the API key. | Voyage limits keys in any organization without one to 3 requests a minute. | Voyage rate-limits documentation |
| L7 | `gbrain delete` and every other command-line page write are refused with `owner_unavailable`, from WSL, OpenCode and Claude Code alike. A page with no file behind it is removed in two rounds. A full resync of its source writes the page out as a file, commit-all commits that file, then the file is deleted, committed, and the source is fully resynced again. Ownership is never claimed. | The writer and ownership model is not adopted (gbrain-config standing decision); claiming a source stops ordinary sync until activation is complete, so it waits for the next planned GBrain upgrade. The refusal comes from GBrain itself, so changing the tool that sends the command changes nothing. GBrain keeps a page that was never committed, rather than deleting it, and the first resync writes it out as a file. | `gbrain delete` refusal and the skills-catalog v3 to v5 removal, 2026-12-13; `gbrain-config.md` standing decision |
| L8 | Claude Code reaches GBrain through the `gbrain` MCP server registered once at user scope (`claude mcp add --scope user`), with `OPENAI_API_KEY`, `VOYAGE_API_KEY` and `GBRAIN_QUERY_EMBED_TIMEOUT_MS` in the server's environment. A conversation gets the GBrain tools only when it starts. | Claude Code's own shell does not run `~/.bashrc` past its non-interactive guard, so the `gbrain` command run there has no keys and falls back to keyword search; a server registered for one folder only is missing in every other folder. | `claude mcp list` "gbrain ✔ Connected", 2026-12-13; `~/.bashrc` lines 6 to 8 |

## Links

- **Uses:** [[[mybizz-config-docs:gbrain/gbrain-explainer]]](C:/mybizz/mybizz-config-docs/gbrain/gbrain-explainer.md) (what the system is and why); [[[mybizz-config-docs:gbrain/gbrain-config]]](C:/mybizz/mybizz-config-docs/gbrain/gbrain-config.md) (current state); [[[mybizz-config-docs:gbrain/gbrain-reference]]](C:/mybizz/mybizz-config-docs/gbrain/gbrain-reference.md) (procedures and commands).
- **Topics:** documents; database.
