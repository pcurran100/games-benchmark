# Decisions and open questions (15 Dec 2026)

The full, dated log is `docs/DECISIONS.md` (always kept up to date). This page lists what is **waiting for you**,
then a short summary of what was decided.

## 1. Waiting for your decision

| # | question | options | recommendation |
|---|---|---|---|
| 1 | Context setups for scbench v0.1 | A memory budgets; B own reasoning kept across moves; C match play; D library of annotated games | **A + B**, D optional, C later |
| 2 | Learning rate as a third track? | yes (own agent/spec/log) / fold into membench / later | **Yes, third track** |
| 3 | Where idea (b) "progressive revelation" lives | design axis in both benchmarks / separate set | **Design axis**, tag existing games |
| 4 | Start the memory-methods work now? | prompt compression + local open-weights model for KV eviction | **Yes**; needs GPU access (server/cloud) |
| 5 | Homing Season failed seat balance (0.66), strong otherwise | one documented revision / drop | **One revision** (same rule as other games) |
| 6 | Brimful: if it passes the tests despite the "Grower mostly passes" flaw | flag / one revision / drop | **Flag or one revision**, not a clean pass |
| 7 | membench phase B (design batch) | after reviewing phase A results | review first |
| 8 | API key and budget for the LLM pilot | — | needed to test anything with LLMs |
| 9 | Compute: server / cloud? | laptop only / Linux server / cloud with GPU | **Server or cloud with GPU** (also needed for KV eviction) |
| 10 | Commit a git checkpoint of all work since 10 Dec | — | yes, after your review |

## 2. Decided (summary; details and reasons in `docs/DECISIONS.md`)
* Old novelty metric removed; novelty v2 adopted (13 Dec).
* Relevance filters (d) room for creativity, (e) hidden information, (f) skill depth added (13 Dec).
* Lamplight Ledger and Tidepress kept with flags (13 Dec); Lamplight later passed everything.
* One documented revision per failed game; only new-mechanic unused designs implemented (13 Dec).
* Large gap-targeted design batch 3 with a memory-relevance requirement (13 Dec).
* Memory aids off by default (14 Dec).
* Reference player upgraded to guided search; all games re-evaluated (14 Dec).
* Test (a) weak side 10 simulations (14 Dec); near-miss rule extended to (a) and (c) (14 Dec, disclosed).
* Finish the current set as scbench v0.1 (15 Dec).
* Regenerate all books with the new player (15 Dec).
* Two benchmarks: scbench (creativity + books) and membench (retaining game history); separate agent for
  membench (15 Dec).
* Ideas recorded: games that get harder over time; progressive revelation (15 Dec).
* Always record significant decisions and ideas in `docs/DECISIONS.md` (15 Dec).
