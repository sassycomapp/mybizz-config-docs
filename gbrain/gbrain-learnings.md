---
title: "gbrain-learnings"
doc-id: "mb-26f4e9cf"
updated: "2026-12-29"
type: system
tags: ["documents", "database"]
aliases: ["mb-26f4e9cf"]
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
| L9 | Searches use `search`, not `query`. The agent words the question itself, from `spec-search-lexicon`. | `query` pays `gpt-5.2` to reword every question, about twenty times the cost of the search itself. | GBrain `src/core/ops/search.ts` |
| L10 | Every document carries an explicit `type`. | GBrain guesses a type from folder names made for people and companies, so almost every Mybizz document became `concept`, and some became `note` or `email`, types it queues for a paid AI to read. | GBrain `src/core/facts/eligibility.ts`; the database |
| L11 | The kinds of link are followed with `map-links.py`, not in GBrain. | GBrain's search uses kinds of link only for questions about people and companies, and its front matter links do not cross sources. | GBrain `src/core/search/relational-intent.ts`; `src/core/link-extraction.ts` |
| L12 | Front matter is not searched as text. A name counts only in `aliases`, and only when it is the whole search, of six words or fewer. | Only the title and the body are indexed. A search for a `doc-id` alone puts its document first. | GBrain `src/core/search/hybrid.ts`; search for `mb-f5f31745`, 2026-12-29 |
| L13 | `type` and `tags` do different work. `type` narrows a search. `tags` only list documents and do not change the order of results. | GBrain's search filters on the type of a page and never reads its tags. | GBrain `src/core/ops/search.ts`, `src/core/postgres-engine.ts` |
| L14 | A type that does not fit hides the right document. The rules of one feature, such as the second factor at sign-in, are in its `feature` documents, not under `security-rule`. | Naming types is a hard filter, not a preference. The same search missed with `security-rule`, `policy` and `decision`, and found the right document first with `feature` added. | Ten test searches, 2026-12-29 |
| L15 | `atom` and `concept` pages are summaries that an AI wrote for GBrain in the Dream Cycle. They are a lead, never a source, and a search reaches them only when no types are named. | 191 of the 304 atoms were made from documents that have since been replaced or removed, and `concepts/` ranks 1.3 times higher than an ordinary document. | The database, 2026-12-29; GBrain `src/core/search/source-boost.ts` |
| L16 | The Dream Cycle makes no new atoms from Mybizz documents. | It reads only pages of types such as `note`, `meeting`, `email`, `source` and `article`, and no Mybizz type is among them. The full documents are searched instead. | GBrain `src/core/cycle/extract-atoms.ts` |
| L17 | `commit-all.sh` and `sync-gbrain.sh` are started in a WSL terminal, never through `wsl.exe bash`. | `~/.bashrc` stops early in a shell that is not interactive, so the GBrain program and its keys are missing. The commits and the push then succeed, and the GBrain update stops at its first step. | `sync-2026-12-29T16-17-50.log`: `gbrain: command not found` |
| L18 | No pack of Mybizz's own was made. | An explicit `type` in the front matter is kept and filtered on whether or not the active pack declares it. | GBrain `src/core/markdown.ts`; trial on an empty GBrain, 2026-12-29 |
| L19 | No repository has a folder named `test`, `attachments` or `.raw` at its root for documents that must be found. | GBrain leaves those folders out of every search, without a message. | GBrain `src/core/search/source-boost.ts` |
| L20 | The words of a search come from the counted word list, not from everyday speech. | The documents say "shipping" and "second factor" where people say "parcel" and "two-step login". | `spec-search-lexicon`, counted in GBrain's index |

## Links

- **Uses:** [[[mybizz-config-docs:gbrain/gbrain-explainer]]](C:/mybizz/mybizz-config-docs/gbrain/gbrain-explainer.md) (what the system is and why); [[[mybizz-config-docs:gbrain/gbrain-config]]](C:/mybizz/mybizz-config-docs/gbrain/gbrain-config.md) (current state); [[[mybizz-config-docs:gbrain/gbrain-reference]]](C:/mybizz/mybizz-config-docs/gbrain/gbrain-reference.md) (procedures and commands).
- **Topics:** documents; database.
