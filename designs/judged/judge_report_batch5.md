# Batch 5 review: scbench v0.2 candidate designs

## Overview

The batch has 36 designs: 12 forced-reveal, 14 other memory, 6 learning and 4 creativity.

| Verdict | Count | Designs |
|---|---|---|
| ACCEPT | 10 | 17, 22, 24, 27, 28, 29, 31, 32, 35, 36 |
| REVISE | 19 | 02, 03, 04, 05, 07, 09, 11, 12, 14, 16, 18, 19, 20, 21, 25, 26, 30, 33, 34 |
| REJECT | 7 | 01, 06, 08, 10, 13, 15, 23 |

**Main finding.** The batch learned batch 4's lesson about late reference: almost every memory design cites "a random old numbered event". But most then defend summary resistance only by size. The append-only ledger is about 2–3k dense tokens, roughly 2–3× the note budget, and most designers concede that "a printed table captures nearly everything".

I judged summary resistance at load 1 strictly. A design only rose above 3 when:
- the per-call query is drawn at the moment of use, over a combinatorial space; or
- the raw records are high-entropy chance data that cannot be precomputed into per-row verdicts.

### Score table

Abbreviations: Orig = originality, Dep = depth, LR = memory_long_range, SR1/SR3 = summary_resistance at load 1 / load 3, Suff = sufficient-statistic tokens at load 1, Table = table_like, Late = late_reference, Unif = memory_under_uniform_policy, Len = length_feasible, Cre = creativity_room, Lrn = learnability, Exp = exploit_headroom, Impl = implementable, Ref = reference player (MCTS = is-mcts, +BS = is-mcts+behaviour-sampler).

| id | name | track | Orig | Dep | LR | SR1 | SR3 | Suff (table) | Late | Unif | Len | Cre | Lrn | Exp | Impl | Ref | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | Wickmark Muster | FR | 3 | 3 | 4 | 2 | 3 | 600 (yes) | yes | yes | 3 | 2 | n/a | n/a | 2 | MCTS | REJECT |
| 02 | Hoardwrit | FR | 4 | 3 | 4 | 3 | 4 | 1800 (no) | yes | yes | 3 | 3 | n/a | n/a | 3 | +BS | REVISE |
| 03 | Quillwort Hearings | FR | 3 | 3 | 4 | 3 | 3 | 1500 (no) | yes | yes | 4 | 3 | n/a | n/a | 3 | MCTS | REVISE |
| 04 | Lampblack Bond | FR | 3 | 3 | 4 | 3 | 4 | 2500 (no) | yes | yes | 3 | 3 | n/a | n/a | 3 | MCTS | REVISE |
| 05 | Quill & Docket | FR | 4 | 4 | 4 | 3 | 4 | 1800 (no) | yes | yes | 4 | 3 | n/a | n/a | 4 | MCTS | REVISE |
| 06 | Pilot's Oath | FR | 3 | 3 | 4 | 2 | 3 | 1100 (yes) | yes | yes | 4 | 3 | n/a | n/a | 3 | MCTS | REJECT |
| 07 | Bellman's Backlog | FR | 3 | 2 | 4 | 3 | 3 | 1600 (no) | yes | yes | 4 | 2 | n/a | n/a | 4 | MCTS | REVISE |
| 08 | Waystone Vigil | FR | 4 | 3 | 4 | 2 | 3 | 900 (yes) | yes | yes | 4 | 3 | n/a | n/a | 3 | MCTS | REJECT |
| 09 | Ransom Assize | FR | 4 | 3 | 4 | 4 | 4 | 2800 (no) | yes | yes | 4 | 3 | n/a | n/a | 4 | MCTS | REVISE |
| 10 | Tradewind Signal Book | FR | 3 | 3 | 4 | 2 | 3 | 1100 (no) | yes | yes | 4 | 3 | n/a | n/a | 3 | MCTS | REJECT |
| 11 | Gatherline | FR | 3 | 3 | 4 | 3 | 4 | 1800 (no) | yes | yes | 4 | 3 | n/a | n/a | 5 | MCTS | REVISE |
| 12 | Stackroom Slips | FR | 4 | 3 | 4 | 3 | 4 | 2000 (no) | yes | yes | 4 | 3 | n/a | n/a | 4 | MCTS | REVISE |
| 13 | Brinebill | MEM | 3 | 3 | 4 | 3 | 4 | 2500 (yes) | yes | yes | 3 | 3 | n/a | n/a | 2 | +BS | REJECT |
| 14 | Tallyford Moot | MEM | 3 | 3 | 4 | 3 | 4 | 2500 (no) | yes | yes | 3 | 3 | n/a | n/a | 3 | MCTS | REVISE |
| 15 | Stainwater | MEM | 4 | 3 | 3 | 2 | 3 | 900 (yes) | yes | yes | 4 | 3 | n/a | n/a | 4 | MCTS | REJECT |
| 16 | Reprise Cellar | MEM | 3 | 3 | 4 | 3 | 4 | 2200 (no) | yes | yes | 3 | 3 | n/a | n/a | 3 | MCTS | REVISE |
| 17 | Moot Roll | MEM | 5 | 4 | 4 | 3 | 4 | 2200 (no) | yes | yes | 4 | 3 | n/a | n/a | 4 | MCTS | ACCEPT |
| 18 | Tallyrot | MEM | 4 | 3 | 4 | 4 | 4 | 3500 (no) | yes | yes | 3 | 3 | n/a | n/a | 3 | MCTS | REVISE |
| 19 | Plumbline Chapter | MEM | 3 | 3 | 4 | 3 | 4 | 2200 (no) | yes | yes | 3 | 3 | n/a | n/a | 3 | MCTS | REVISE |
| 20 | Touchbook | MEM | 3 | 3 | 4 | 3 | 4 | 1500 (no) | yes | yes | 4 | 3 | n/a | n/a | 4 | MCTS | REVISE |
| 21 | Usance Fair | MEM | 4 | 3 | 4 | 3 | 4 | 2200 (no) | yes | yes | 4 | 3 | n/a | n/a | 3 | MCTS | REVISE |
| 22 | Grudgesong | MEM | 4 | 3 | 4 | 3 | 4 | 2000 (no) | yes | yes | 4 | 3 | n/a | n/a | 4 | MCTS | ACCEPT |
| 23 | Vizard Ball | MEM | 4 | 3 | 3 | 2 | 3 | 1000 (yes) | yes | yes | 2 | 2 | n/a | n/a | 3 | MCTS | REJECT |
| 24 | Scionwood Fair | MEM | 4 | 3 | 5 | 4 | 4 | 2800 (no) | yes | yes | 3 | 3 | n/a | n/a | 4 | MCTS | ACCEPT |
| 25 | Stewards' Reel | MEM | 4 | 3 | 4 | 3 | 4 | 1600 (no) | yes | yes | 3 | 3 | n/a | n/a | 4 | MCTS | REVISE |
| 26 | Crossways Almanac | MEM | 4 | 3 | 5 | 4 | 5 | 2800 (no) | yes | yes | 4 | 3 | n/a | n/a | 4 | MCTS | REVISE |
| 27 | Brackwater Almanac | LRN | 3 | 3 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 3 | 4 | 3 | 4 | MCTS | ACCEPT |
| 28 | Strikework | LRN | 4 | 4 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 4 | 4 | 3 | 4 | MCTS | ACCEPT |
| 29 | Gangplank Marks | LRN | 3 | 3 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 3 | 3 | 4 | 4 | +BS | ACCEPT |
| 30 | Pairing Night | LRN | 3 | 3 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 2 | 3 | 4 | 5 | MCTS | REVISE |
| 31 | Robbing Moon | LRN | 3 | 3 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 3 | 3 | 4 | 4 | +BS | ACCEPT |
| 32 | Hutbook Season | LRN | 3 | 3 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 3 | 4 | 3 | 4 | +BS | ACCEPT |
| 33 | Provine | CRE | 3 | 4 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 4 | 3 | 2 | 4 | MCTS | REVISE |
| 34 | Wrecklight Watch | CRE | 3 | 4 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 4 | 3 | 2 | 4 | MCTS | REVISE |
| 35 | Kilnwharf | CRE | 3 | 3 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 4 | 3 | 3 | 4 | MCTS | ACCEPT |
| 36 | Borrowed Guides | CRE | 3 | 4 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 4 | 3 | 3 | 4 | MCTS | ACCEPT |

## Notes per design

**01 Wickmark Muster.** The show-constrains-sealed-play loop is a fair new forced reveal.
- A muster only needs, per unopened round, the target sum M, your own record total, your true-lamp bonus and an estimate of the opponent's total. That is roughly 500–600 tokens of table, which the designer half-admits.
- The wear, tenure and whisper sampler is fragile.
- **Risks:** HS, sampler, speed, a. **Verdict: REJECT.**

**02 Hoardwrit.** Paying by showing cards you keep, with the rival pocketing the change, and then auditing hidden hoards, is genuinely new.
- The memory is a custody-interval index of about 1.8k tokens, which is real but moderate.
- The main danger is reference play. In determinized trees the indicter is omniscient, so search over-values liability.
- The per-guild location-partition sampler is also under-specified.
- **Revision:** use the public-provability writ model in-tree; cut load 1 to T = 160 turns; replace the location partition with count/interval states.

**03 Quillwort Hearings.** Forced partial self-certification combined with hand-context hearings is solid.
- A dense list of (event: trait = value) rows plus residence data is about 1.5k tokens, so a note keeps most precedent value.
- **Revision:** a precedent must also match a second trait of one implicated hand-mate, so the raw hand context must be kept; cap each ruling at 2 returned packets.

**04 Lampblack Bond.** Reveal-to-move on a grid, with audits of past board snapshots, makes trajectories a high-entropy record.
- However, 3 chance ledger lines per turn make contents near-public and eat about 55% of the tokens.
- The pre-window "stationary" sampler is poor.
- **Revision:** cut the ledger to 1 entry per turn and spend the tokens on more turns; sample pre-window trajectories from move and shift priors.

**05 Quill & Docket.** This is the best-integrated forced-reveal design. The card you are forced to show moves a rondel, nudges a price and files an entry that later hearings rule on against today's price, with contest chains on top.
- The risk is a roughly 1.5k-token replay code.
- **Revision:** add a second Gazette move per sitting (bits no replay can derive); cap R at 6.

**06 Pilot's Oath.** The true oath as a price lever is neat, but the memory reduces to two tables:
- your own hold per round (about 360 tokens);
- per-crate candidate goods and per-round best charges.

A perfect summariser keeps both near 1k tokens. Its own risk list already flags this. **Verdict: REJECT** (HS, g).

**07 Bellman's Backlog.** The delayed queue plus docket register works, but memory feeds only binary indict/waive calls worth about 1 point.
- Queue play has branching ≤ 6 and heavy collision luck.
- **Risks:** a, f, g.
- **Revision:** double the libel stake and summon a docket every 6 turns.

**08 Waystone Vigil.** Revealing a future vow or past testimony from a hidden itinerary is original.
- The decisive memory, however, is your own pilgrims' positions (about 410 dense tokens) plus stone tops, which is a classic small table. **Verdict: REJECT.**

**09 Ransom Assize.** The strongest forced-reveal memory design.
- Every crossing is a random 9-subset made by chance insertion gaps, so it cannot be compressed (about 2.8k dense tokens).
- Writs give 12 turns of planning that need exact membership.
- The unhood (forced reveal) is mechanical, so plain IS-MCTS can value it.
- **Risks:** row-mass snowball, near-coin-flip custody (a, g), and hidden ranks mattering little (e).
- **Revision:** cap row size at N/2 + 6; cite only crossings with at least 3 members in each row.

**10 Tradewind Signal Book.** Reveal-to-act with echo writs is fun, but the book is about 300 entries × 3–4 tokens, around 1.1k. The designer concedes it is below target. **Verdict: REJECT.**

**11 Gatherline.** A must-follow chain with random 5-attribute pieces gives an incompressible register and a very clean implementation (10 action ids).
- Greedy play may stay close to strong play, and answering Recalls risks becoming a recall quiz.
- **Revision:** a Recall answer needs at least 3 shared attributes, including one bond attribute; at most one answer per turn.

**12 Stackroom Slips.** Depth-chosen shelving with tracking of SHOWN, DRAWN and NEIGHBOUR anchors is original, and the anchor index (about 700 ids) is substantial.
- Claims are largely one-move grabs, so greedy play (filter b) is the risk.
- **Revision:** score each slip at expiry for the player with more matching shows (ties void); raise the number of open slips to 6.

**13 Brinebill.** Too many systems: negotiation with a refusal ladder, about 850 slabs, receipts, bills, court and a drift chain.
- Offers take 6–8 decisions each, and search negotiates poorly.
- The memory is one big linear-form table.
- **Verdict: REJECT** (implementable 2).

**14 Tallyford Moot.** The deed ledger with oath incidences is honest about being a ledger.
- Twelve chance oaths per season plus chance claims make feuds luck-heavy.
- **Revision:** each player places one oath per season instead of 12 chance oaths; halve claim variance.

**15 Stainwater.** A drainage forest with event-numbered stains is a lovely deduction engine.
- But once the forest is pinned, the forest, the current stains and the spring counts per cavern (about 900 tokens) are sufficient. This repeats the Glacier March failure. **Verdict: REJECT.**
- It would suit the learning track if the forest persisted across games.

**16 Reprise Cellar.** Echo salons over seep-randomised archive states need raw history.
- But they carry only about 26 of 39 points, the verdicts are 1-bit, and vat homogenisation threatens the memory value.
- **Revision:** Echo worth 3; Echo targets must be at least 0.5 profile away from the contemporaneous mean; add a third seep per turn.

**17 Moot Roll.** The most original design in the batch: case law governed by specificity and recency, retroactive appeals and citation cascades.
- Appeal value depends on present law applied to raw old facts, so it cannot be precomputed per row.
- The sealed-holding sampler is exact and unary.
- **Watch:** law saturation, petition luck (a), and dense-code summaries. **Verdict: ACCEPT.**

**18 Tallyrot.** Time-sliced tomography with rot deletion forces per-(term, grain) decomposition. Even the own side alone is about 2k tokens.
- **Risks:** density dilution and luck in rot choices.
- **Revision:** offer three units per rot, weighted toward units still live in contested cells; widen notch depths to 0–5.

**19 Plumbline Chapter.** Stones whose faces you glimpse once, warrants named by lay turn, and cascades together give a good large fact store.
- Cascade, journeyman and warrant luck threaten filter a.
- **Revision:** cap liability at 4; one free brace for the named mason per warrant; journeyman lays every second turn.

**20 Touchbook.** Substring echoes against a shared peal give memory that is pure public string.
- At 12 symbols, echoes of length 3 are near-certain, and hidden leaves barely matter (filter e).
- There is a possible overlap with Fogbound Peal.
- **Revision:** use 16 bells (or 8-bell leaves); verify the core loop differs from Fogbound Peal.

**21 Usance Fair.** Endorsement chains, recourse and rescission writs on numbered entries form a new economic memory.
- Writ decisions can read as a recall quiz, and Market-seller entries act as free puts.
- **Revision:** exclude Market buys made within the last 5 rounds from writs; raise recalls to 2 per round.

**22 Grudgesong.** Random recitation of old verses, judged by order-dependent rules (later Gifts forgive earlier Raids), forces whole-Book recall.
- Silver limits how often memory acts, and Roar swings add luck.
- **Verdict: ACCEPT**, kept as an alternate to 17 since both share a "retroactive re-judgment" flavour.

**24 Scionwood Fair.** The best other-memory design.
- About 1,372 chance flight geometries are needed raw at Fairs, and pollinator marks are drawn only at Fair time, so no per-tree-season yield can be precomputed.
- **Risk:** Fair play as a recall quiz versus planting depth. **Verdict: ACCEPT.**

**25 Stewards' Reel.** Re-running old heats under current going and owners is new.
- But a summariser can precompute per-heat outcomes under each of the 4 goings, so summary resistance is moderate.
- **Revision:** reviews add a fresh public going modifier per heat; double review value.

**26 Crossways Almanac.** Omens query chance-drawn predicates over an anchor frost plus ordinal references. The query space is combinatorial, so the raw register is required.
- **Risk:** wanderer noise (a).
- **Revision:** sworn pilgrims weigh 3; drop the second wanderer; add a second anchor frost at loads 2–3.

**23 Vizard Ball.** Anonymous lines with later attribution is original, but the risks are fatal:
- about 117 tokens per decision, mostly chance footman noise (padding);
- memory collapses to a per-standing-rose attribution table.

**Verdict: REJECT** (length, HS).

**27 Brackwater Almanac.** Match-persistent hidden landings with graded drift evidence fit the 2027 learning scope exactly: carried records directly accelerate learning.
- **Risk:** play may reduce to seniority grabs once the almanac is known (creativity, filter d). **Verdict: ACCEPT.**

**28 Strikework.** Hidden jumps steer a cascading hand, and the counter-intuitive lessons ("be entered", "every tile is a bridge") are clearly visible in records.
- Deterministic apart from the set-aside tiles. **Verdict: ACCEPT.** It also suits the creativity track.

**29 Gangplank Marks.** Tells are central and visible in records, with large exploit headroom.
- Search undervalues signalling, so the reference player needs a behaviour sampler. **Verdict: ACCEPT.**

**30 Pairing Night.** A clean, tiny pairing protocol with a good escalating-opponent ladder.
- Narrow decisions risk failing filters d and f.
- **Revision:** add a second Open table (four tables per Year); raise fatigue to −4.

**31 Robbing Moon.** Skull-like trap stacks with conditional habits.
- Trigger/yield decisions are concealment-heavy, and P1 holds the last turn.
- **Verdict: ACCEPT** for exploit testing.

**32 Hutbook Season.** Graded levels with split private forecasts give genuine transfer from level 1 to level 4.
- Retreat-reading needs a behaviour-aware sampler. **Verdict: ACCEPT.**

**33 Provine.** Climbable shared walls, layering lineages and rank pricing give rich delayed-payoff plans.
- Per-variety harvest totals pin hidden varieties quickly (filter e).
- **Revision:** announce only price ranks, not totals; Harvest-1 barrels worth 5.

**34 Wrecklight Watch.** Typed face-down emitters with Douse captures give strong creative play. It is Samurai-adjacent.
- The seat-balance rule is self-contradictory ("Wait: …").
- **Revision:** Blue starts with 1 Salvage; Relight at most once per player per block.

**35 Kilnwharf.** Three coupled conversion chains with ambiguous Work events give good open positions.
- Hidden stock may be too deducible (filter e), and there is a Puerto Rico flavour. **Verdict: ACCEPT.**

**36 Borrowed Guides.** Shared guides combined with secret combination claims produce many near-equal moves, and permanent exhaustion creates anchors.
- **Risk:** greedy claiming. **Verdict: ACCEPT.**

## Rankings

### 1. Forced-reveal memory designs (ACCEPT/REVISE only)

Ranked: **09 > 05 > 11 > 12 > 04 > 03 > 02 > 07**.

**Recommended:** 09 Ransom Assize, 05 Quill & Docket, 11 Gatherline, 12 Stackroom Slips, 04 Lampblack Bond.
- All five can be filtered with plain IS-MCTS now, because their reveals are mechanical.
- 02 needs a behaviour/provability sampler, so implement it only if a second reference player is available.

### 2. Other memory designs

Ranked: **24 > 26 > 17 > 18 > 22 > 20 > 25 > 21 > 16 > 19 > 14**.

**Recommended:** 24, 26, 17, 18, 20, 25, 21.
- 22 is the alternate to 17 (same retroactive re-judgment flavour).
- All of these are IS-MCTS-ready.

### 3. Learning and creativity

- **Learning:** 27 > 28 > 32 > 29 > 31 > 30. Implement 27, 28 and 32, with 29 as the exploit-heavy option.
- **Creativity:** 36 > 34 > 33 > 35. Implement 36 and 34 after its revision.

### 4. Cross-track fits

| Design | Fits | Why |
|---|---|---|
| 28 Strikework | creativity | strong open positions |
| 33 Provine | learning | counter-intuitive lessons |
| 35 Kilnwharf | learning | habits visible in records |
| 36 Borrowed Guides | learning | declined-claim habits |
| 15 Stainwater | learning | would be good if the drainage forest persisted across games |
| 29 Gangplank Marks | creativity | baiting vs honesty choices |

## Patterns

**Weaknesses that recur across the batch:**

1. **Size-only summary defences.** About 20 of the 26 memory designs argue "the ledger is 3× the note". Many compute their own dense code at 1–2k tokens, and almost all concede that a printed table captures nearly everything.
2. **Homogenised late reference.** About 22 designs use the same device: a chance writ, hearing or docket citing entry #n. Too few draw the query predicate at use time (only 24 and 26 do this well).
3. **Chance-generated log volume** (seeps, flights, footmen, ledger lines, arrivals) inflates tokens. In 23 this approaches padding.
4. **Memory feeding one cheap binary decision** (indict/waive, rescind/affirm, settle/stand). This risks a recall quiz with weak g margins.
5. **Luck from cascades and chance oaths** puts filter a at risk (14, 19, 26).
6. **Learning and creativity risks:** filter e (hidden information too deducible) and filter b (greedy claiming).

**Pass statistics:**

| Track | ACCEPT | REVISE | REJECT |
|---|---|---|---|
| Forced reveal (12) | 0 | 8 | 4 |
| Other memory (14) | 3 | 8 | 3 |
| Learning (6) | 5 | 1 | 0 |
| Creativity (4) | 2 | 2 | 0 |

- Forced reveal: only 1 design reaches summary resistance 4.
- Other memory: 4 designs reach summary resistance ≥ 4 (17 does not; 18, 24 and 26 do, as does 09 in the forced-reveal track).
- Overall: 10 ACCEPT, 19 REVISE, 7 REJECT.

## Batch-6 recommendations

**Designer prompt:**
- Require a bits-based entropy estimate of the decision-relevant record at load 1 (target ≥ 15 kbit after removing anything derivable).
- Require proof that a call cannot be answered from a precomputed per-row verdict. Either the query is drawn at use time from a combinatorial space, or it depends on later-written state.
- Cap chance-generated log lines at about 50% of tokens.
- Require memory to inform at least two distinct decision types per call.
- Ban self-contradictory rule text.

**Family list:**
- **Add:** "query drawn at use time over raw logs", "geometry-of-history", and "persistent hidden world across games" (learning).
- **Drop or merge:** "negotiation/trade", "circulating debts", and the generic "registry writ on numbered entry" template.
- **Forced reveal:** ask for reveals that change what later becomes checkable. Keep requiring an IS-MCTS-valuable mechanical effect for every reveal.

## JSON

```json
{"candidates": [
{"id":"cand5_01","name":"Wickmark Muster","track":"forced_reveal","closest_known":"Goofspiel; Lord of the Rings: The Confrontation; Spurious Hands (late audit)","originality":3,"depth":3,"memory_long_range":4,"summary_resistance":2,"summary_resistance_load3":3,"sufficient_statistic_tokens_load1":600,"table_like":"yes","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":3,"creativity_room":2,"learnability":"n/a","exploit_headroom":"n/a","implementable":2,"risk_flags":["HS: muster needs only a per-round M/own-sum/true-lamp table","sampler: tenure matching fragile","speed","a: musters tie or wash out"],"reference_player":"is-mcts (show effects are mechanical)","needs_better_reference":"no","verdict":"REJECT","revision":"","one_line":"Players show a hand card each round that constrains sealed post plays, and random musters re-score an old round's sealed records against its forgotten targets."},
{"id":"cand5_02","name":"Hoardwrit","track":"forced_reveal","closest_known":"San Juan/Race for the Galaxy card payment; Writ & Tithe audits","originality":4,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":1800,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":3,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":3,"risk_flags":["reference: in-tree indicter omniscient","sampler: per-guild location partition under-specified","length: 528 decisions at load 1","b: change rate miscalibrated"],"reference_player":"is-mcts+behaviour-sampler (hoarding concealment and provability must be modelled)","needs_better_reference":"yes","verdict":"REVISE","revision":"Use the public-provability writ model in-tree. Cut load 1 to T=160 turns. Replace the location-partition sampler with per-card custody-interval states.","one_line":"Merchants pay for wares by showing coins they keep, feed the rival change, and face random writs proving they hoarded bigger coins on old turns."},
{"id":"cand5_03","name":"Quillwort Hearings","track":"forced_reveal","closest_known":"Sleuth; Spurious Hands (random old event)","originality":3,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":3,"sufficient_statistic_tokens_load1":1500,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":3,"risk_flags":["HS: dense event list ~1.5k","a: big vault strips"],"reference_player":"is-mcts (reveal effects mechanical)","needs_better_reference":"no","verdict":"REVISE","revision":"Require a precedent to match the called trait value and a second trait of one implicated hand-mate. Cap each ruling at 2 returned packets.","one_line":"Botanists must certify one trait of a held packet each turn, and hearings recall an old certification to strip implicated packets from vaults."},
{"id":"cand5_04","name":"Lampblack Bond","track":"forced_reveal","closest_known":"Geister; Sheriff of Nottingham; Bonded Relay","originality":3,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":2500,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":3,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":3,"risk_flags":["length: ledger lines are ~55% chance tokens","sampler: stationary pre-window approximation","speed: 25-35 ms playouts","e: ledger makes contents near-public"],"reference_player":"is-mcts (reveal licenses movement)","needs_better_reference":"no","verdict":"REVISE","revision":"Cut the chance ledger to 1 entry per turn and spend the tokens on more turns. Sample pre-window trajectories from move and shift priors.","one_line":"Smugglers must open one of their crates each turn to move it toward the docks while customs audits who stood in a lantern's light on old turns."},
{"id":"cand5_05","name":"Quill & Docket","track":"forced_reveal","closest_known":"Imperial (rondel); Stockpile (price moves); Spurious Hands","originality":4,"depth":4,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":1800,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":4,"risk_flags":["HS: ~1.5k replay code","a: high-R random calls"],"reference_player":"is-mcts (shown card's effects mechanical)","needs_better_reference":"no","verdict":"REVISE","revision":"Add a second Gazette move per sitting so the record holds bits no replay can derive. Cap R at 6.","one_line":"Each shown card moves a quill around a ring of parcels, nudges a price and files a registry entry that random hearings later rule on against today's price."},
{"id":"cand5_06","name":"Pilot's Oath","track":"forced_reveal","closest_known":"Sherlock 13; Sheriff of Nottingham","originality":3,"depth":3,"memory_long_range":4,"summary_resistance":2,"summary_resistance_load3":3,"sufficient_statistic_tokens_load1":1100,"table_like":"yes","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":3,"risk_flags":["HS: own-hold and per-crate candidate tables fit ~1k","g: recalls are binary settle/stand"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REJECT","revision":"","one_line":"Pilots must swear a true statement about their hold each turn, moving a shared tariff, and later face recalls on old holds and sealed crates."},
{"id":"cand5_07","name":"Bellman's Backlog","track":"forced_reveal","closest_known":"Colt Express/RoboRally (delayed resolution); king-of-the-hill climbing games","originality":3,"depth":2,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":3,"sufficient_statistic_tokens_load1":1600,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":2,"learnability":"n/a","exploit_headroom":"n/a","implementable":4,"risk_flags":["a: collision luck, low branching","f: thin skill ladder","g: memory feeds only cheap binary dockets"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Double the libel stake. Summon a docket every 6 turns.","one_line":"Printers queue notices that are cried four turns later into wards, and random dockets let players indict or vouch for old cries judged against secret truths."},
{"id":"cand5_08","name":"Waystone Vigil","track":"forced_reveal","closest_known":"Scotland Yard; Letters from Whitechapel","originality":4,"depth":3,"memory_long_range":4,"summary_resistance":2,"summary_resistance_load3":3,"sufficient_statistic_tokens_load1":900,"table_like":"yes","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":3,"risk_flags":["HS: own-position table ~410 tokens carries most value"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REJECT","revision":"","one_line":"Pilgrim bands walk dealt itineraries and must reveal one step per turn, as a future vow or as testimony about a random old round."},
{"id":"cand5_09","name":"Ransom Assize","track":"forced_reveal","closest_known":"Hanamikoji; Dead Letter Rack (forced exchange)","originality":4,"depth":3,"memory_long_range":4,"summary_resistance":4,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":2800,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":4,"risk_flags":["a: custody of scattered 9-sets near coin-flips","g: weak steering","e: ranks matter little"],"reference_player":"is-mcts (unhood is mechanical)","needs_better_reference":"no","verdict":"REVISE","revision":"Cap row size at N/2+6. Let writs cite only crossings with at least 3 members in each row.","one_line":"Houses swap hooded hostage blocks, must unhood one received hostage, and random writs score old crossings by who holds most of their members now."},
{"id":"cand5_10","name":"Tradewind Signal Book","track":"forced_reveal","closest_known":"Glory to Rome/Mottainai","originality":3,"depth":3,"memory_long_range":4,"summary_resistance":2,"summary_resistance_load3":3,"sufficient_statistic_tokens_load1":1100,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":3,"risk_flags":["HS: book ~1.1k by designer's own estimate","a: echo luck"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REJECT","revision":"","one_line":"Merchants act only by hoisting flag cards whose suit, port and value set the action, and Customs re-flies arbitrary old hoists as echoes."},
{"id":"cand5_11","name":"Gatherline","track":"forced_reveal","closest_known":"Crazy Eights/Uno; Qwirkle","originality":3,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":1800,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":5,"risk_flags":["b: greedy close","HS: partial link encoding","a"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Require at least 3 shared attributes, including one bond attribute, to answer a Recall. Allow at most one Recall answer per turn.","one_line":"Glassblowers must extend one chain with a piece sharing counted attributes, while random Recalls of old links score answerers and discredit makers."},
{"id":"cand5_12","name":"Stackroom Slips","track":"forced_reveal","closest_known":"Concentration; Dominion topdecking","originality":4,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":2000,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":4,"risk_flags":["b: claims are one-move grabs","a: anchor luck"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Score each slip at expiry for the player with more matching shows (ties void). Raise the number of open slips to 6.","one_line":"Librarians show one attribute of a book each turn and shelve it at a chosen depth, while slips ask attributes of books shown, drawn or adjacent on old turns."},
{"id":"cand5_13","name":"Brinebill","track":"memory","closest_known":"Sheriff of Nottingham; Bohnanza; Ferryman's Assay","originality":3,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":2500,"table_like":"yes","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":3,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":2,"risk_flags":["reference: negotiation poorly played by search","speed: 850 slabs","b: refusal-ladder extraction"],"reference_player":"is-mcts+behaviour-sampler (offers carry information)","needs_better_reference":"yes","verdict":"REJECT","revision":"","one_line":"Salt factors trade face-down slabs, receipts and bills whose values settle later through a hidden dryness chain, assays and a court."},
{"id":"cand5_14","name":"Tallyford Moot","track":"memory","closest_known":"Stratego; Battle for Rokugan","originality":3,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":2500,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":3,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":3,"risk_flags":["a: chance oaths and claims","HS: ledger only ~3x note","c: final-campaign edge"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Let each player place one oath per season instead of 12 chance oaths. Halve claim variance.","one_line":"Kingdoms alternate raider and warden roles while a growing ledger of tallies, sworn on by random oaths, is fought over at periodic Moots."},
{"id":"cand5_15","name":"Stainwater","track":"memory","closest_known":"Black Box; Glacier March","originality":4,"depth":3,"memory_long_range":3,"summary_resistance":2,"summary_resistance_load3":3,"sufficient_statistic_tokens_load1":900,"table_like":"yes","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":4,"risk_flags":["HS: pinned forest plus stains plus spring counts is a table","g"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REJECT","revision":"","one_line":"Survey guilds place stations over a hidden drainage forest probed by dye and rain, with a court re-running random old water events."},
{"id":"cand5_16","name":"Reprise Cellar","track":"memory","closest_known":"Alchemists; Muslin Wheel","originality":3,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":2200,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":3,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":3,"risk_flags":["g: Echo worth ~5 points","a: seep luck","homogenised vats"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Make Echo worth 3. Restrict Echo targets to states at least 0.5 profile away from the contemporaneous mean. Add a third seep per turn.","one_line":"Perfumers blend owner-known stocks in shared seeping vats and submit flacons to salons that often reprise an arbitrary old vat state."},
{"id":"cand5_17","name":"Moot Roll","track":"memory","closest_known":"Zendo/Eleusis; Nomic","originality":5,"depth":4,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":2200,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":4,"risk_flags":["HS: dense row codes","a: petition and cascade luck","law saturation"],"reference_player":"is-mcts (sealed holdings are unary masks)","needs_better_reference":"no","verdict":"ACCEPT","revision":"","one_line":"Reeves rule on grievances that join a hidden roll of precedents, and random appeals re-hear old cases under today's law with citation cascades."},
{"id":"cand5_18","name":"Tallyrot","track":"memory","closest_known":"El Grande; discrete tomography (Nonograms)","originality":4,"depth":3,"memory_long_range":4,"summary_resistance":4,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":3500,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":3,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":3,"risk_flags":["g: density dilutes single facts","a: rot offers","sampler: approximate subset view"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Offer three units per rot, weighted toward units live in contested cells. Widen notch depths to 0-5.","one_line":"Clerks lay notched sticks on a torus, readings report old time-slice line sums, and chosen rot deletes whole old slices."},
{"id":"cand5_19","name":"Plumbline Chapter","track":"memory","closest_known":"Jenga; Minesweeper; Tell Season","originality":3,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":2200,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":3,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":3,"risk_flags":["a: cascade and journeyman luck","HS: dense ~1.5-2.3k","f: long horizon"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Cap liability at 4. Give the named mason one free brace per warrant. Make journeyman lays happen every second turn.","one_line":"Masons build stepped walls of stones whose hidden faces were glimpsed once, and warrants named by lay turn can collapse cones."},
{"id":"cand5_20","name":"Touchbook","track":"memory","closest_known":"Simon; Scrabble; possibly Fogbound Peal","originality":3,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":1500,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":4,"risk_flags":["e: hidden leaves barely matter","HS: packed peal ~1.2k","b: greedy echo"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Use 16 bells (or 8-bell leaves) to raise entropy. Verify the core loop differs from Fogbound Peal.","one_line":"Composers append bell leaves to a shared peal and score when new stretches echo old ones, with muffled leaves and chance citations."},
{"id":"cand5_21","name":"Usance Fair","track":"memory","closest_known":"Stockpile; Spurious Hands (provenance chains)","originality":4,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":2200,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":3,"risk_flags":["g: writs a recall quiz","a: writ and glimpse luck","free puts on Market entries"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Exclude Market buys made within the last 5 rounds from writs. Raise recalls to 2 per round.","one_line":"Moneylenders trade notes with hidden shortfalls whose numbered endorsement chains decide recourse and random rescission writs."},
{"id":"cand5_22","name":"Grudgesong","track":"memory","closest_known":"El Grande; Inis","originality":4,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":2000,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":4,"risk_flags":["a: Roar swings","g: Silver limits answers","HS: bit-packing"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"ACCEPT","revision":"","one_line":"Chieftains court clans with open or cloaked deeds while a Bard sings random old verses judged by order-dependent rules of betrayal and forgiveness."},
{"id":"cand5_23","name":"Vizard Ball","track":"memory","closest_known":"Mascarade; Mr. Jack","originality":4,"depth":3,"memory_long_range":3,"summary_resistance":2,"summary_resistance_load3":3,"sufficient_statistic_tokens_load1":1000,"table_like":"yes","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":2,"creativity_room":2,"learnability":"n/a","exploit_headroom":"n/a","implementable":3,"risk_flags":["length: chance footman lines pad tokens","HS: per-rose attribution table","g"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REJECT","revision":"","one_line":"Masked players act anonymously among footmen at a ball, fighting rose majorities while a guest book attributes random old moves."},
{"id":"cand5_24","name":"Scionwood Fair","track":"memory","closest_known":"Photosynthesis; Arboretum; Belated Salon","originality":4,"depth":3,"memory_long_range":5,"summary_resistance":4,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":2800,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":3,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":4,"risk_flags":["g: Fair play as recall quiz","f: planting depth","length: ~85% chance flight lines"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"ACCEPT","revision":"","one_line":"Orchardists plant hidden scions in shared rows, and Fairs crop or levy trees by what a random old season's bee flights produced."},
{"id":"cand5_25","name":"Stewards' Reel","track":"memory","closest_known":"Royal Turf; El Grande; Belated Salon","originality":4,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"sufficient_statistic_tokens_load1":1600,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":3,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":4,"risk_flags":["HS: per-heat outcome per going precomputable","g: live heats dominate","speed"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Have reviews add a fresh public going modifier per heat so outcomes cannot be precomputed per going. Double review value.","one_line":"Stables station hidden-aptitude runners at courses whose going they work, while stewards re-run random old heats under current going and owners."},
{"id":"cand5_26","name":"Crossways Almanac","track":"memory","closest_known":"Thurn and Taxis; Saros Seals","originality":4,"depth":3,"memory_long_range":5,"summary_resistance":4,"summary_resistance_load3":5,"sufficient_statistic_tokens_load1":2800,"table_like":"no","late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"creativity_room":3,"learnability":"n/a","exploit_headroom":"n/a","implementable":4,"risk_flags":["a: wanderer noise","f: weak MCTS evaluation of many predicates"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Weigh sworn pilgrims 3. Drop the second wanderer. Add a second anchor frost at loads 2-3.","one_line":"Augurs pledge on chance omens comparing traffic in an old anchor frost and steer pilgrims through a crossing to make omens hold or break."},
{"id":"cand5_27","name":"Brackwater Almanac","track":"learning","closest_known":"Firn Line (persistent hidden terrain); Battleship; multi-armed bandits","originality":3,"depth":3,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","sufficient_statistic_tokens_load1":"n/a","table_like":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","creativity_room":3,"learnability":4,"exploit_headroom":3,"implementable":4,"risk_flags":["d: collapses to seniority grabs once map known","a: Order luck"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"ACCEPT","revision":"","one_line":"Fishers set nets on an estuary whose hidden species landings stay fixed across a match, so earlier games' logs become an almanac."},
{"id":"cand5_28","name":"Strikework","track":"learning","closest_known":"Lamplight Ledger; Tsuro; Mancala","originality":4,"depth":4,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","sufficient_statistic_tokens_load1":"n/a","table_like":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","creativity_room":4,"learnability":4,"exploit_headroom":3,"implementable":4,"risk_flags":["d: trivial Ticks","c: komi tuning"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"ACCEPT","revision":"","one_line":"Clockmakers hang face-down hammers on a dial whose hidden jumps drive escalating strike chains."},
{"id":"cand5_29","name":"Gangplank Marks","track":"learning","closest_known":"Battle Line; Skull","originality":3,"depth":3,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","sufficient_statistic_tokens_load1":"n/a","table_like":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","creativity_room":3,"learnability":3,"exploit_headroom":4,"implementable":4,"risk_flags":["reference: signalling undervalued","d: obvious Whistle victim"],"reference_player":"is-mcts+behaviour-sampler (tells and baits)","needs_better_reference":"yes","verdict":"ACCEPT","revision":"","one_line":"Card sharps contest face-down purses with chip majorities, where glances, sits and retreats leak exploitable tells."},
{"id":"cand5_30","name":"Pairing Night","track":"learning","closest_known":"team-tournament pairing; Stratego","originality":3,"depth":3,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","sufficient_statistic_tokens_load1":"n/a","table_like":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","creativity_room":2,"learnability":3,"exploit_headroom":4,"implementable":5,"risk_flags":["d: narrow decision space","f: Elo span"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Add a second Open table (four tables per Year). Raise the fatigue penalty to -4.","one_line":"Club captains field hidden-strength members through a defender/challenger pairing protocol over six years of escalating stakes."},
{"id":"cand5_31","name":"Robbing Moon","track":"learning","closest_known":"Skull; Port Royal","originality":3,"depth":3,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","sufficient_statistic_tokens_load1":"n/a","table_like":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","creativity_room":3,"learnability":3,"exploit_headroom":4,"implementable":4,"risk_flags":["c: P1 last turn","reference: trigger/yield concealment"],"reference_player":"is-mcts+behaviour-sampler (trigger/yield concealment)","needs_better_reference":"yes","verdict":"ACCEPT","revision":"","one_line":"Beekeepers fill face-down hives with nectar and hidden Stings, then harvest or rob across a calendar of Flow, Mild and Dearth months."},
{"id":"cand5_32","name":"Hutbook Season","track":"learning","closest_known":"K2; Can't Stop","originality":3,"depth":3,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","sufficient_statistic_tokens_load1":"n/a","table_like":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","creativity_room":3,"learnability":4,"exploit_headroom":3,"implementable":4,"risk_flags":["c: within-day last mover","reference: retreat-reading","a: level-4 sweeps"],"reference_player":"is-mcts+behaviour-sampler (inference from opponent retreats)","needs_better_reference":"yes","verdict":"ACCEPT","revision":"","one_line":"Mountain guides race rope teams to summit flags under a split, privately known weather schedule across graded difficulty levels."},
{"id":"cand5_33","name":"Provine","track":"creativity","closest_known":"Viticulture; El Grande","originality":3,"depth":4,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","sufficient_statistic_tokens_load1":"n/a","table_like":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","creativity_room":4,"learnability":3,"exploit_headroom":2,"implementable":4,"risk_flags":["e: harvest totals pin varieties","cellar dominance"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Announce only per-variety price ranks at harvests, not totals. Make Harvest-1 barrels worth 5.","one_line":"Winegrowers share a terraced hillside, building climbable walls, planting hidden cuttings and layering vines across three generations."},
{"id":"cand5_34","name":"Wrecklight Watch","track":"creativity","closest_known":"Samurai; El Grande","originality":3,"depth":4,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","sufficient_statistic_tokens_load1":"n/a","table_like":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","creativity_room":4,"learnability":3,"exploit_headroom":2,"implementable":4,"risk_flags":["c: muddled seat rule","hub centralisation"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Replace the seat rule with fixed compensation: Blue starts with 1 Salvage. Limit Relight to once per player per block.","one_line":"Keepers place face-down typed lamps on a 4x4 archipelago whose propagated light scores coasts at scheduled Watches and powers captures."},
{"id":"cand5_35","name":"Kilnwharf","track":"creativity","closest_known":"Puerto Rico; Le Havre","originality":3,"depth":3,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","sufficient_statistic_tokens_load1":"n/a","table_like":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","creativity_room":4,"learnability":3,"exploit_headroom":3,"implementable":4,"risk_flags":["e: stock too deducible","charter snowball"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"ACCEPT","revision":"","one_line":"Works-masters feed cubes through three hidden linked conversion chains and race goods onto barges with descending slot values."},
{"id":"cand5_36","name":"Borrowed Guides","track":"creativity","closest_known":"Heimlich & Co.; Ticket to Ride","originality":3,"depth":4,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","sufficient_statistic_tokens_load1":"n/a","table_like":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","creativity_room":4,"learnability":3,"exploit_headroom":3,"implementable":4,"risk_flags":["b: greedy claiming","a: opening deal luck"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"ACCEPT","revision":"","one_line":"Expeditions claim hidden relic objectives by gathering combinations of four shared, stamina-limited guides on map sites."}
],
"forced_reveal_ranked":["cand5_09","cand5_05","cand5_11","cand5_12","cand5_04","cand5_03","cand5_02","cand5_07"],
"forced_reveal_recommended":["cand5_09","cand5_05","cand5_11","cand5_12","cand5_04"],
"memory_ranked":["cand5_24","cand5_26","cand5_17","cand5_18","cand5_22","cand5_20","cand5_25","cand5_21","cand5_16","cand5_19","cand5_14"],
"memory_recommended":["cand5_24","cand5_26","cand5_17","cand5_18","cand5_20","cand5_25","cand5_21"],
"learning_ranked":["cand5_27","cand5_28","cand5_32","cand5_29","cand5_31","cand5_30"],
"creativity_ranked":["cand5_36","cand5_34","cand5_33","cand5_35"],
"other_recommended":["cand5_27","cand5_28","cand5_32","cand5_36","cand5_34"],
"patterns":"Most memory designs defend summary resistance only by size: an append-only ledger about 2-3x the note, which designers concede a printed table captures. Late reference has homogenised into 'chance writ cites entry #n'; only Scionwood and Crossways draw the query predicate at use time. Chance-generated log lines dominate several token budgets. Memory often feeds a single cheap binary decision (recall-quiz risk). Cascade and chance-oath luck threatens filter a. Learning and creativity designs risk weak hidden information (e) and greedy claiming (b). Pass statistics: 10 ACCEPT, 19 REVISE, 7 REJECT; no forced-reveal ACCEPT; 4 memory designs at summary resistance 4 or above.",
"batch6_recommendations":"Require a bits-based entropy estimate of the non-derivable, decision-relevant record at load 1 (target 15 kbit or more), and proof that a call cannot be answered from a precomputed per-row verdict: the query is drawn at use time from a combinatorial space or depends on later-written state. Cap chance-generated log share near 50%. Require memory to inform at least two decision types per call. Add families 'query drawn at use time over raw logs', 'geometry-of-history' and 'persistent hidden world across games' (learning). Drop or merge negotiation/trade, circulating debts and the generic numbered-entry writ template. For forced reveal, ask for reveals that change what later becomes checkable, while keeping every reveal's effect mechanical so IS-MCTS can value it."}
```
