# Lampblack Bond

## Pitch (2 sentences)
Two smuggling houses share a dark bonded warehouse. Each turn a house must crack open one of its own crates, exposing the top bale. Only a crate that was just opened may move, and moving shuts it again. Customs later audits arbitrary past nights: "who stood in my lantern's light at the end of turn 23, and what did they carry?"

## Components
- **Board.** 6 columns (1–6) × 7 rows (A–G) of bays. Row A is the Quay. Above each column is a Dock.
- **Docks.** Each Dock has a demand queue of goods cards (Tea, Silk, Spice, Indigo). The current card and the next two are visible.
- **Crates.** Identical crates in two colours. Each holds an ordered stack of B bales. Goods are Tea, Silk, Spice, Indigo (21% each) and Black (16%).
- **Lanterns.** One per player.
- **Markers.** Chalk ticks (one per opened bale) and lid labels.

## Rules
**Parameters by load:** B (bales per crate), N (crate quota), T (turns, even, a multiple of 10), L (ledger entries per turn), S (shifts per turn), K (calls per audit).

**Setup**
- Chance deals each Dock queue card by card.
- A **lot** is 2 crates. Chance deals its 2B bales one at a time into the two ordered stacks. The owner sees both stacks.
- The public log records only the lot's **manifest**: its owner and the multiset of its 2B bales.
- Each player receives N/2 lots. Players alternate placing crates (P1 first) on empty bays in rows D–G.
- Lanterns start on D2 (P1) and D5 (P2).

**Light.** A lantern lights every bay in its row and its column. Lanterns never block and may share bays.

**Turn.** Players alternate, P1 first.
0. **Refill.** If you own fewer than N−1 crates, a new lot arrives. Place its crates on empty bays in rows F–G (rows D–E if those are full).
1. **Show (mandatory).** Choose one of your crates. Its top bale is revealed and removed, the crate gains a tick, and it becomes **open**: its lid shows the goods just revealed.
   - Row A, goods matching that Dock's demand: **delivered**, +3. The Dock advances one card.
   - Black in row A, bay not lit by the opponent: delivered, +5.
   - Otherwise the bale is **spoiled**.
   - If the bay is lit by the opponent's lantern, the opponent gains +1. A Black bale opened there is **seized** instead of delivered or spoiled: opponent +4.
   - A crate with no bales left is removed.
2. **Move (mandatory, choose one).**
   - (a) Slide the crate just opened 1–3 bays in a straight line through empty bays. It closes.
   - (b) Leave it open.
   - (c) Move your lantern 1–2 bays orthogonally.

   No other crate may move.
3. **Shifts.** S times, chance picks a closed crate (alternating owners: P1's crate first) and an empty orthogonal neighbour, and moves it there. Open crates are never shifted.
4. **Night ledger.** L entries. For each entry, chance draws:
   - a completed turn t′ that has at least one surviving crate;
   - a row or column containing a crate that stood there at the end of t′ and is still on board;
   - a goods g.

   For every such crate, the log gives its bay at the end of t′ and whether it then held an unopened g.

**Audit.** After every 10th turn there is an audit. Auditors alternate, P2 first.
- Chance draws a turn t ≤ now−10. The log states which row and column the auditor's lantern lit at the end of t.
- The auditor makes up to K calls. Each call is a lit bay (12 options) then a goods g, or Stop.
- Let C be the opponent's crate on that bay at the end of t. The call is resolved in order:
  1. C still exists, is closed now, and holds an unopened g: the topmost g is **seized**. Auditor +3 (Black +5).
  2. Otherwise, if C held an unopened g at the end of t and such a bale was later delivered: **back-duty**. Auditor +2 (Black +4).
  3. Otherwise the call **fails**: opponent +2.

  Every outcome is logged.

**Observation**
- Everything is public except the stack contents. Each player sees their own stacks.
- Log lines name crates only by their bay at that time.

**End.** The game ends after T turns. P2 adds 1.5 (komi). The higher score wins, so draws are impossible.

## Load parameter

| load | T | B | N | L | S | K | decisions |
|---|---|---|---|---|---|---|---|
| 0 | 50 | 3 | 6 | 1 | 1 | 1 | 100 turn + 12 placement + ~8 arrival + 5×3 audit ≈ **135** |
| 1 | 180 | 6 | 8 | 3 | 2 | 2 | 360 + 16 + ~20 + 18×5 ≈ **486** |
| 2 | 360 | 9 | 10 | 3 | 2 | 2 | 720 + 20 + ~40 + 36×5 ≈ **960** |
| 3 | 720 | 12 | 12 | 3 | 2 | 2 | 1440 + 24 + ~70 + 72×5 ≈ **1,894** |

**Tokens per turn at load 1 (real-tokenizer estimates; bay names cost about 2 tokens each):**

| Line | Example | Tokens per turn |
|---|---|---|
| Show | "T57 P2 opens crate A3 (bale 2/6): Tea, delivered Dock 3, P2 +3; Dock 3 next Indigo." | ~26 average |
| Move | | ~14 |
| Shifts | 2 × ~12 | 24 |
| Ledger | "Ledger: end T21, column 4, Spice: C4 yes, E4 no." 3 × ~32 | 96 |
| Fees, Dock changes | | ~7 |
| Arrivals | ~40 tokens per lot | ~5 |
| Audits | ~70 tokens each, every 10 turns | ~7 |

- Total: about 179 tokens per turn, or about 66 tokens per decision.
- History at the last decision:
  - load 1: 180 × 179 ≈ **32k**
  - load 2: 360 × 179 ≈ 64k, a little more from longer manifests
  - load 3: ≈ **128k**
- What grows with load: crate lifetimes (about N·B own turns: 48 → 90 → 144), lot sizes, and the span of the past that audits and ledgers can reference.

## Hidden information and chance
**Hidden information**
- Each lot's split between its two crates.
- The order of each stack.
- The full content of lots not yet opened.

**Chance decides**
- Bale deals.
- Demand cards.
- Shifts: one step each, symmetric between owners.
- Ledger draws.
- Audit turns.

**Effect on knowledge and on results.** Ledger entries and audit dates mainly decide what players know. Shifts add small, symmetric positional noise. Scoring depends on routing, timing, lantern placement and audit play.

## Why it is strategically deep
**Moving costs bales.** A crate moves only on the turn it is opened. Every off-Quay opening spoils a bale, so getting from the gate to the Quay costs 2–3 bales. Routes must be planned so that a matching bale is on top on arrival.

**Open or shut?**
- An open crate is immune to seizure and is never shifted, which is good for holding a Quay bay.
- But it cannot travel until it is opened again.
- Moving it re-hides it and exposes it to shifts.

**Lantern tempo.**
- Moving your lantern costs your crate's move.
- A lantern placed over the opponent's traffic and Quay columns:
  - taxes their openings;
  - blocks Black deliveries;
  - creates **future warrants**, because back-duty bills any lit crate that later delivers.
- Each house therefore routes around the rival lantern while steering its own.

**Racing the Docks.** Demand advances on every fill. Knowing that a rival Quay crate still holds an unopened Tea (from its manifest, its openings and ledger entries) tells you whether to race them for Dock 3, block the bay, or light it.

**Three plans compete.**
- **Quay-sitter:** park open crates at the Quay.
- **Runner:** cycle fresh crates quickly.
- **Warden:** heavy lantern play plus audits.

## What a player must remember
At load 1, 1 turn ≈ 179 tokens.

| Fact | Appears | Used | Cost if forgotten |
|---|---|---|---|
| Lot manifests (pairing + multiset) | On arrival | Until both crates die, ~50–100 turns (9–18k tokens) | No bounds on rival contents; seizure calls become guesses |
| Every opening (crate, turn, goods, fate) | Each turn | Any later audit or ledger entry about that crate, up to 170 turns (30k tokens) | Cannot compute "held g at t" or back-duty |
| Every slide and shift | Each turn, ~2.5 per turn | Mapping ledger and audit bays at time t to crates, alive or dead | An audit names a bay at t; without the trajectory you do not know which crate that was |
| Delivery times | Each turn | Back-duty on crates that are now dead | Losing about 2 points per call |
| Ledger entries, failed calls | Each turn, each audit | Contents of living lots | Weaker seizure and racing |
| What the rival knows about your own crates | Derived from all of the above | Choosing which crate to open, which to keep open before rival audits | Feeding seizures |

**What the position does not show:**
- manifests and lot pairings;
- crate identities and past positions;
- past lantern positions;
- opened goods (except lids that are currently open);
- ledger entries;
- audit history;
- the opponent's stacks.

**What it does show:**
- crates with owner, open or closed state, ticks and open lids;
- lanterns;
- Dock cards;
- scores, turn number and the next auditor;
- your own stacks.

**Re-observation:**
- Each bale's goods is public exactly once (at its opening or seizure).
- A crate's identity is never re-shown; only tick counts help.
- Past positions resurface only inside ledger or audit lines, which themselves need old positions to interpret.

## Late-reference mechanism
**Two sources.**
- **Audits** draw a turn t uniformly from all turns at least 10 back. They rule on the crate that stood on a lit bay then, including crates that have since emptied (back-duty).
- **Ledger entries** draw t′ uniformly from the whole past, three times a turn.

**Why relevance cannot be known in advance.** When a crate slides through D4 at turn 23, nobody can know whether turn 23, row D or column 4 will be drawn. Every move, shift, opening and delivery of every crate stays potentially decisive for the whole game.

**Window test.** The last 8k tokens are about 45 turns. About 80% of audits and 75% of ledger referents fall before that window.

## Sufficient statistic and the 1,000-token note
**Minimal decision-sufficient summary at load 1, in a dense custom encoding:**
- **Per-turn record:** irreducible events are 1 opening (~5 tokens), ~0.55 slides and 2 shifts (~4 tokens each). That is ≈15 tokens per turn × 180 ≈ **2,700**. It cannot be pruned to living crates, because back-duty reaches dead crates. Pruning to crates that ever stood in the rival's light saves about 25%.
- **Living-lot posteriors:** these reduce to per-goods count bounds, about 20 tokens × 16 lots ≈ 320.
- **Current crate-to-lot map:** ≈100.
- **Total:** ≈ **3,100 at load 1**, ≈6,300 at load 2, ≈12,500 at load 3. Natural-language notes are about 1.5× larger.

**Is it a state table?** The lot-bound part is a state table and can be updated incrementally. The dominant part is a time-indexed record of positions and fates. Nothing collapses it, because the query (t, lines, g) is random.

**Best 1,000-token note at load 1:**
- Lot bounds and the current map (~420 tokens).
- About 580 tokens of trajectory and fate records, prioritising rival crates that were in the note-keeper's own lantern lines with deliveries still to come.
- It drops about 75% of the audit-relevant record and most ledger mapping.

**Expected cost of the note:**
- About 1.2 sure calls lost per own audit, ≈2.5 points × 9 audits ≈ **20–25 points**.
- Plus weaker racing.
- Against a typical total of about 140 points, that should land near 0.65–0.70 for full memory.

**Printed memory-aids table.** A table of living crates with lot and known bounds keeps racing and seizure inference (≈35% of memory value). It loses back-duty and the mapping of old ledger entries.

**Honest caveat:** the load-1 margin over 3,000 tokens is modest.

## Memory value under a uniform opponent model
All memory value comes from hard, public, replayable facts: manifests, openings, slides, shifts, deliveries, ledger entries and audit outcomes. The rival's choices are never needed as evidence.

- A back-duty call is certain given the record.
- A seizure call is certain given the manifest, the openings and the ledger bounds.

## Forced reveal: what the choice does
**Mechanical effects of a reveal**
- It delivers or spoils (bale burn).
- It may pay the opponent a fee, or forfeit Black.
- It decides which single crate can move this turn.
- It leaves that crate open (immune to seizure and shifts) unless it moves.
- It shortens that crate's life.
- It tightens the public bounds on its lot, making the sibling seizable.

**Why the safest reveal is often unavailable**
- The crate you need to move must be the one you open.
- Tops are often soon-demanded goods or Black.
- The rival lantern lights about 29% of bays and moves toward your traffic.
- Opening one crate can pin its sibling's remaining Spice for the next audit.

**What the opponent learns through hard constraints:** goods, timing, count bounds.

**What it learns only through "why that one?":** for example, that your Quay crate's top probably does not match its Dock.

## Reference player
**What IS-MCTS sees.** It sees every mechanical effect above. Multiple-observer IS-MCTS also captures the bound-pinning effect, because the opponent's sampler uses those bounds.

**Estimated split of reveal skill:**
- about **85%** visible to search;
- about **15%** pure signalling or concealment, such as avoiding informative non-deliveries.

**Small exactly solvable version (Micro-Bond):**
- 3×4 board, 2 crates per player, 2 bales over 3 goods, 6 turns, 1 audit, no shifts.
- About 2×10⁵ information sets, solvable with MCCFR.

**Memory filters.** These run with search unchanged (see the sampler section).

## Seat balance
| Source of edge | Neutraliser |
|---|---|
| P1 opens first: first Quay access and deliveries | Komi 1.5 to P2; tune in 0.5 steps by self-play |
| Who audits first | P2 audits first; audits alternate, 9 each at load 1 |
| Last move | Turns are even (T/2 each) and the final audit follows turn T |
| Shift luck | Shifts alternate owners |

## Why simple play loses
**Greedy player**
- Never moves its lantern and never routes, since approaching the Quay scores 0 now.
- Spoils good bales.
- Audits are ≈ ±0 at best.

**Random player**
- Spoils, pays fees.
- Fails about 80% of its calls (−2 each).

**First-legal-move player**
- Opens the same crates and calls the first lit bay, so its calls usually fail.

**Strong search.** It plans 3–6-turn routes against the demand cards, contests Docks, and builds lantern warrants.

## Closest existing games and how this differs
**Published games**
- **Geister:** hidden good/evil pieces escape through exits. Lampblack Bond has no captures; its reveals are forced, owner-chosen and repeated per piece. Movement is licensed by revealing.
- **Sheriff of Nottingham:** smuggling past inspection. That game is a bluffing loop; here reveals are truthful and inspection rules on past snapshots.
- **Stratego and shell games:** crates never fight, and every movement is public.

**Benchmark games**
- **Bonded Relay:** crates on a fixed clocked road with tampering. Here there is free 2D movement, a forced own-reveal per turn, and no tampering.
- **Lamplight Ledger:** a beam over a ring, peeks and swaps. Here lanterns define warrants and fees, and there are no peeks.
- **Writ & Tithe:** audits of contracts from goods flows. Here there are no contracts; audits name a past bay and turn.
- **Hagmoss:** walks are inferred from anonymous tracks. Here trajectories are fully public and the burden is remembering them.
- **Spurious Hands / Leat Assize:** these share the late-reference idea but have different core loops.

## Determinization sampler
**Full view**
1. Replay the public log to get crate identities, lots, prefixes of opened bales, and per-turn board snapshots.
2. For each living rival lot, enumerate crate A's initial count vector. There are at most C(B+4,4) vectors: 210 at load 1, 1,820 at load 3.
3. Filter by count constraints from the manifest, ledger presence or absence at each t′, failed calls and seizures. All of these are linear in the initial counts, given the public opening times.
4. Weight each vector by multinomial(A remaining) × multinomial(B remaining). This is exact for i.i.d. deals.
5. Sample one vector, then shuffle the remaining orders uniformly.
6. Lots are independent, so the sample is exact and factorised.
7. Feasible lists are cached and filtered incrementally.
8. Cost: about 10 lots × 10 µs plus a state copy, about **0.2 ms per sample**.
9. Future chance is sampled live.

**Partial view (present only, last 8k tokens, or a structured note)**
- Crates whose arrival is outside the window get i.i.d. contents.
  - The size is set by the visible ticks.
  - The contents are conditioned on in-window facts tracked forward from the window start.
  - This uses per-crate enumeration.
- Pre-window snapshots needed by in-tree audits use a stationary approximation: each surviving crate is assumed to have stood where it was at the window start, and dead crates are absent.
- This is approximate, explicit and fast.

## Size estimate
**Decisions per game:** 135 / 486 / 960 / 1,894 at loads 0 / 1 / 2 / 3.

**Branching factor**
| Decision | Options |
|---|---|
| Show | ≤N (≤12) |
| Move | ≤21 |
| Placement | ≤24 |
| Call | 13, then 5 |

**Distinct action ids: 69.** These are 42 bay ids (shared by shows, placements and calls), 12 slides, Stay, 8 lantern moves, Stop and 5 goods.

**Chance nodes per turn:** about 16 (shifts 2×2, ledger 3×4, with t′ split into two base-30 digits). Every node has at most 30 outcomes.

**Events per decision:** about 2.5 log lines.

**Playout cost:** a load-1 random playout takes about 25–35 ms in Python, using prefix arrays for "held g at t" and per-turn 42-cell snapshots.

## Risks
1. **The recall quiz may dominate.** Audit points (about 25% of the total) could swamp judgement.
   - Knobs: K, the back-duty value and audit frequency.
   - Verify that a perfect-memory greedy player still loses.
2. **The load-1 note margin is thin.** The summary is only about 3k tokens in a dense encoding. If the reviewer's summariser packs trajectories tighter, the 1,000-token note test is at risk.
   - Mitigation: S = 3 shifts.
3. **Ledger volume could flatten the hidden information.** If it reveals too much, contents become effectively public to full-memory players and strategy thins.
   - Mitigation: lower L and lengthen lines.
   - Playout time sits close to budget.

## Mechanics tags
forced own-piece reveal · reveal-licensed movement · re-hiding on move · grid routing to demand docks · lantern line control · warrants on past snapshots · back-duty · chance ledger of past states · factorised lot deduction · late reference
