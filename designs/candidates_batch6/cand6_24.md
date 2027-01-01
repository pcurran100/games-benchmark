# Ebbchart

## Pitch
Two surveyors wade a tidal flat, planting face-down stakes whose value depends on whether the tide covered them at that moment. Every few turns the Almanac reopens a random past turn, or a stretch between two turns, under a freshly drawn rule, and the chart holder must name the region where they led then.

## Components
- A board of 10 columns (A–J) by 9 rows. Row 1 is seaward and row 9 is landward.
- 23 regions: 9 rows, 10 columns, and 4 quadrants (columns A–E or F–J, crossed with rows 1–4 or 5–9).
- Per player: 1 walker, B identical stake bodies, a secret Next Kind chip (Reed, Cairn or Buoy), and a score track.
- Tide: one height 0–9 per column, redrawn every turn.
- Almanac: a Rule (8), an Epoch (Near/Far), a turn T, and a gap g.

## Rules
**Setup.** P1's walker starts on C5 and P2's on H5. Each player has B bodies in supply (B=10 at load 0, 14 otherwise) and a score of 0. Chance draws each player's secret Next Kind: Reed, Cairn or Buoy, each with probability 1/3.

**Turns.** Players alternate turns, P1 first. Turns are numbered 1…N. Each turn:
1. *Tide (chance).* Each column independently receives a height from 0 to 9, uniformly. A cell is **wet** this turn if its row ≤ its column's height; otherwise it is **dry**.
2. *Action (one decision).* Step your walker to one of the 8 neighbouring cells, or stay. You may then act on the walker's resulting cell:
   - **Plant.** Allowed if the cell holds no stake and you have a body in supply. Place a body face-down with your Next Kind. It takes the next instance number (#1, #2, …, shared by both players). Then privately draw a new Next Kind.
   - **Lift.** Your stake on the cell returns to your supply unrevealed.
   - **Uproot.** Target an opponent stake on the cell that is not **guarded**. A stake is guarded while its owner's walker is on its cell or next to it. You then name a kind (a second decision).
     - Right: the stake is revealed, it returns to its owner's supply, and you score 1.
     - Wrong: the stake stays and the opponent scores 1.
3. The board after the action is **the state of turn t**. Walkers may share cells. A cell holds at most one stake.

**Standing.** A stake **stands** at turn t if it is a Cairn, a Reed on a dry cell, or a Buoy on a wet cell.

**Charts.** After every 4th turn a Chart is held, alternately by P2 and then P1. Chance draws:
- a Rule (8, equally likely);
- an Epoch, Near or Far (½ each). T is uniform over the last W turns (Near) or over all turns so far (Far);
- for interval rules (6–8), a gap g from {4, 8, 16, 32}, giving T1 = max(1, T−g) and T2 = T.

The holder then names one region. Both players' measures are computed in that region, and the holder scores max(0, own − opponent).

Measures (yours, in the region):
1. **Reeds** – your standing Reeds at T.
2. **Buoys** – your standing Buoys at T.
3. **Cairns** – your Cairns at T.
4. **Standing** – all your standing stakes at T.
5. **Depth** – for each of your standing Buoys at T, add (its column's height − its row + 1).
6. **Footing** – your stake instances that stayed on the same cell from T1 through T2 and stood at both T1 and T2.
7. **Trail** – distinct cells where your walker ended a turn between T1 and T2 while that cell was dry.
8. **Gain** – your standing stakes at T2 minus your standing stakes at T1.

For rules 1–6 and 8, the result line lists, for each player, every stake instance in the region at each turn used, and whether it counted.

**End.** The game ends after turn N and its Chart. The higher score wins; ties go to P2.

**Observations.** Every event is a public log line, except a player's own Next Kind draws, which only that player sees.

The position shows:
- the board and both walkers;
- all stakes (your own with kind and instance number; the opponent's as blank stakes);
- this turn's tide heights;
- scores, both supply counts, your Next Kind, and the turn number.

## Load parameter
| load | N turns | W | Charts | Decisions (turns + picks + namings) | History tokens |
|---|---|---|---|---|---|
| 0 | 96 | 12 | 24 | 96+24+≈6 ≈ **126** | ≈7k |
| 1 | 400 | 24 | 100 | 400+100+≈22 ≈ **520** | ≈30k |
| 2 | 800 | 48 | 200 | ≈1,040 | ≈60k |
| 3 | 1,560 | 96 | 390 | ≈2,030 | ≈118k |

Token budget per 4-turn block (real tokens, words and cell names):
- Tide lines: 4 × 24 = 96, for example "Tide 117: A3 B0 C4 D9 E2 F5 G1 H7 I2 J6".
- Turn lines: 4 × 26 = 104, for example "Turn 117, P2: walker D4→E5, plants #38 at E5".
- Private draws: ≈14.
- Chart draw: 18.
- Itemised result: ≈55.
- Naming lines: ≈5.

That is ≈292 tokens per ≈5.2 decisions, or **≈56 tokens per decision**. Chance-generated tokens (tides, draws, Almanac) come to ≈128/292 = **44%**.

Load changes only N, W and the number of charts. Each extra turn adds ≈33 bits of tide plus new stake instances, so the relevant record doubles with each load step. Far draws also reach further back.

## Hidden information and chance
- **Hidden:** each player's stake kinds and Next Kind. Kinds are dealt i.i.d. by chance, so the prior on any opponent instance is exactly ⅓ each, whatever the opponent's policy.
- **How kinds are uncovered:** itemised chart results (counted or not, given known wetness), uproot outcomes, and wrong names.
- **Chance draws:** tides, kinds, and the Almanac.
- **Why chance does not decide the winner:** tides and Almanac draws shape what each snapshot looks like and which question is asked. Holders alternate, and about 100 charts average out, so the winner is decided by the board each player built and the quality of their picks.

## Why it is strategically deep
- **Every turn is a lottery ticket.** The board at turn t will be scored by future charts that draw T=t: Near draws soon, Far draws for the rest of the game. Early structure is drawn more often; late structure is drawn soon and in Near epochs.
- **Margins, not totals.** The holder takes their single best region. You want at least one crushing lead in a row, column or quadrant. The opponent dilutes your best lines or uproots there.
- **Tide geometry.** Row r is wet with probability (10−r)/10. Buoys belong seaward, Reeds landward, Cairns anywhere. But you cannot choose your kind, only where and whether to plant it.
- **Walker tension.** The same walker is a guard (it protects a 3×3 block), a raider (uproot needs adjacency), a Trail-scorer (it must roam dry cells) and a planter.
- **Footing versus refresh.** Lifting a stake breaks Footing and forfeits its past exposure, but it hides a stake that a chart result has exposed.
- **Reading the opponent.** This happens through hard deductions only: which of their instances past results proved to be Buoys, and which ones they have since lifted and replanted.

## What a player must remember
| Fact | Appears | Used | Distance |
|---|---|---|---|
| Tide heights of every column at every turn | each turn | a Far chart drawing that turn (rules 1,2,4–8) | up to ≈29k tokens |
| Plant and lift turn and cell of each instance | each turn | Footing, Gain, and the board at T | up to ≈29k |
| Own kinds of instances since removed | private draw | kind rules at old T | up to ≈29k |
| Opponent instance constraints ("#41 not Reed", "#38 Buoy") | results, uproots | naming when uprooting a still-standing stake; picks | typically 5–20k |
| Which of *your* instances the opponent can pin | results | deciding what to lift or guard | 5–20k |
| Walker endpoints | each turn | Trail | up to g=32 turns, at old T |

**Decisions memory informs:**
1. **Chart region pick:** 23 options, against the board at T.
2. **Uproot target and the kind named:** a wrong name gifts the opponent 1.
3. **Lift and guard choices:** what the opponent provably knows about your stakes.

**Re-observation is scarce:**
- Past tides are never shown again, except one region's wet Buoys through a Depth line.
- Kinds are shown only through results and uproots.
- Past positions are re-listed only for the one region a result covers.

**The position does NOT show:** past tides, past stake positions, opponent instance numbers, plant turns, lifted or uprooted history, chart history, wrong names, or walker trails.

## Questions drawn at use time
Each chart draws a question from a large combinatorial space:
- Rule (8) × T (up to 400 at load 1) × gap (4, for rules 6–8) gives about 4,000 distinct questions at load 1.
- Each question is a 23-region vector of margins. Every entry is a function of the stakes present, their kinds, the tide heights at the turn(s) used, and, for intervals, continuity and walker paths.

A precomputed answer table is larger than the raw record:
- Storing the full margin vectors needs 400 × 17 rule/gap variants × 23 regions × ~3 bits ≈ 470 kbit.
- Storing only the argmax region per question still needs ≈30 kbit.

Such a table would also go stale. Later results and uproots change the opponent-kind posteriors, so the expected margins for old T keep changing. For example, learning at turn 380 that #41 was a Buoy re-prices every Depth or Standing question about turns 60–300 in which #41 stood wet.

Only the raw space-time record answers these questions.

## Non-derivable record and the 1,000-token note
Counting at load 1:
- **Tides:** 400 turns × 10 columns × 3.32 bits = 13.3k raw. About 20% is irrelevant (columns without stakes, especially early; coarse cases where only wet/dry matters). That leaves **≈10.6k**.
- **Turn decisions** (walker path plus plant/lift/uproot cells and turns): 400 × ≈3.7 bits ≈ **1.5k**, about 90% relevant → 1.35k.
- **Own past kinds:** ≈85 × 1.58 ≈ 0.13k. **Opponent unary constraints:** ≈0.1k.
- **Total ≈ 12.2 kbit at load 1** (honest range 10–14k), ≈24k at load 2, ≈47k at load 3.

This is **below the 15 kbit target at load 1**. Widening to 12 columns would reach about 14k, at the cost of sparser interaction.

It is not a current-state table. Most of it is i.i.d. uniform tide data, which no sufficient statistic compresses, because any column-turn can become a question.

**The best ~1,000-token note (~7k bits, densely coded)** would hold:
- an instance ledger (≈170 instances × ~22 bits ≈ 3.7k);
- walker endpoints, coarse (≈0.6k);
- ≈2.7k bits of tide, for example the wet/dry status of the seaward-most stake per column-turn.

It drops exact heights and most partition detail. As a result, it cannot answer Depth questions, or Standing, Reeds, Buoys, Gain and Footing questions where several stakes share a column at Far T. That covers about 6 of 8 rules on half of all charts.

Expected cost is about 0.8–1.2 points per affected pick, roughly 20–25 points per game at load 1. That is large relative to the typical ±15 margin in strong self-play.

## Memory value under a uniform opponent model
All memory value rests on hard facts: public tides, public placements and paths, itemised results (unary constraints given the remembered wetness), uproot reveals, and wrong names.

Kinds are dealt i.i.d. by chance, so the uniform-policy prior is *exactly correct*. Nothing depends on reading intent.

The only soft signal is where a player chooses to plant a given Next Kind. The reference player ignores it, which costs it little.

## Reference player and the value of information
IS-MCTS fits this game well. No move buys information for its own sake:
- Information arrives as a by-product of scoring (results) and of removal attempts (uproots), both of which have their own point value.
- Naming is an information-set node. Its value is averaged across sampled kinds, so search credits posterior-correct naming.
- Picks are one-shot evaluations over sampled kinds.
- Guard and lift choices protect against uproots the search itself sees in rollouts.

Concealment skill is small, about 5–10%: players can only avoid planting patterns that correlate kind with location.

A heuristic rollout (plant where exposure is high; pick the best margin under the sample) is needed for 400-turn horizons. No special reference player is required.

## Creativity: competing plans and the strategy book
**Plans:**
1. **Seawall:** Buoys in rows 1–3 with the walker guarding. Strong in Buoys, Depth and Standing; exposed to raids.
2. **Inland garden:** Reeds and Cairns landward, never lifted. Strong in Footing, Cairns and Reeds; weak when wet turns are drawn.
3. **Rover-raider:** the walker roams dry cells for Trail, uproots pinned stakes, and regrows for Gain.
4. **Shape choice:** stack a column (seaward to landward), a row, or a quadrant.

**Open positions:**
- *Turn choice:* plant a Cairn to take column D, raid the opponent's unguarded stake #38 (proved a Buoy 60 turns ago), or step east onto untouched dry cells ahead of Trail charts.
- *Chart pick:* column B (a certain +2) versus quadrant SW (expected +2.3, with two unconstrained opponent stakes).

**Book principles, each with a situation where it is wrong:**
1. *"Buoys seaward, Reeds landward."* Wrong when a landward Buoy is the only way to contest the opponent's Buoy-heavy column under Buoys and Depth.
2. *"Concentrate on a row–column crossing."* Wrong when the opponent's walker sits adjacent and several stakes there are already pinned.
3. *"Never lift an old stake."* Wrong once a result has pinned its kind and it is unguarded.
4. *"Pick the certain margin."* Wrong when behind late: take the high-variance region.
5. *"Uproot only when the kind is certain."* Wrong when the stake anchors the opponent's best column. Denial can outweigh a −⅓ expected value.

## Learning: skill curve and records
**Novice errors:**
- treating charts as scoring the present;
- planting late;
- spreading stakes evenly;
- naming blind;
- leaving pinned stakes unguarded.

Each costs 5–20 points at load 0.

**Lessons that transfer** (the rules and wetness odds are fixed; only deals change):
- exposure arithmetic: early turns are drawn more often;
- margin shaping;
- matching kind to row;
- timing of guarding versus roaming;
- reading which of your own stakes are pinned.

**Records.** A full load-0 log is ≈7k tokens. A record without tide lines is ≈4.5k tokens. It still shows picks and margins, uproot hit rates, lift timing, and cluster shapes.

**Scripted habits to exploit:**
- **(a) Row-typed planter:** it keeps Buoys only in rows 1–3 and Reeds only in rows 6–9. Records show reveals matching row bands. Naming by row wins about 90% of uproots, worth roughly +10 points per game at load 0.
- **(b) Homebound walker:** it never strays more than 2 steps from its largest cluster. Records show a short, looping trail. Its outlying stakes are permanently raidable, and its Trail is negligible, so the learner can ignore Trail defence.

## Tracks served
- **Memory 4/5:** arbitrary old tide and stake facts are asked by freshly drawn rules, but the record is ≈12k bits, below the 15k target.
- **Creativity 3/5:** several real plans and many ties between plant, raid and roam choices, though some turns are routine.
- **Learning 4/5:** clear transferable lessons and record-visible habits.

## Seat balance
- Turns alternate.
- Chart holders alternate, with P2 holding first.
- P1 plants first, which matters because early turns carry the most Far exposure.
- Ties go to P2 as a 0.5-point komi.

If measured P1 win rates exceed 60%, give P2 a starting score of 1.

## Why simple play loses
- **Greedy with a correct posterior:** planting never scores immediately, so it raids constantly and neglects building. It picks optimally but from a thin board, so it loses most games.
- **Random:** it picks regions at random.
- **First-legal move:** it stays put and never plants.

Picks alone are worth ≈1–1.5 points per chart; board building decides the margins available.

## Closest existing games and how this differs
**Published games:**
- *Cartographers*: drawn edicts score your current solo map sheet.
- *El Grande* and *Dominant Species*: scheduled majority scoring of the present.

Ebbchart scores a *random past* turn or interval of a shared board, with a region the holder chooses and a transient tide state that is never visible again.

**Benchmark games:**
- *Belated Salon*: critics judge a *chosen* epoch. Here the epoch and rule are random at use time, and intervals are scored.
- *Scionwood Fair* and *Stewards' Reel*: they replay old seasons or heats. Here there is no replay; the whole board geometry plus tide is the object scored.
- *Crossways Almanac*: pledges on omens. Here there are no pledges.
- *Wrecklight Watch*: scores the present.
- *Silt & Stargazers* and *Crevasse & Splay*: flood mechanics with no past-snapshot scoring.

## Determinization sampler
**Full-history view (exact):**
- Tides, placements and paths are public and known exactly.
- Each opponent instance carries an allowed kind set, the intersection of its unary constraints. Sample each instance uniformly from its set; instances are independent given an i.i.d. prior.
- The opponent's Next Kind is uniform.
- Future chance is drawn fresh.
- Cost ≈0.2 ms per sample (≈100–800 instances, with incrementally maintained sets).

**Subset view (from the last 8k tokens or a note):**
- Keep the remembered lines.
- Tides outside the subset: draw from the prior, rejecting only the column-turns fixed by remembered Depth or Standing lines.
- Stakes now present with unknown plant turns: sample a plant turn geometrically, back to the subset boundary.
- Forgotten removed instances: sample a Poisson count of ghost stakes from empirical plant and lift rates.
- Walker gaps: exact bridge sampling by dynamic programming over 90 cells.
- Cost ≈1–3 ms per sample.

## Size estimate
- **Decisions:** ≈126, 520, 1,040 and 2,030 for loads 0–3.
- **Branching:** turn ≤18 (9 steps × 2 act modes), naming 3, picks 23.
- **Action ids:** 27 movement/act ids + 3 names + 23 regions = **53**.
- **Chance nodes:** 10 tides per turn (10 outcomes each); kind (3); rule (8); epoch (2); T in two base-30 digit nodes; gap (4).
- **Events:** ≈1.6 log lines per decision.
- **Random playout:** load 0 ≈4 ms; load 1 ≈20–30 ms, using per-turn snapshot arrays.

## Risks
1. **The bit count (≈12k) is below the 15k target.** Passing the note test at load 1 then relies on tide incompressibility. A 12-column board is the fallback.
2. **Parallel play.** On 90 cells with one walker each, interaction may be thin. Tune B, the guard radius, or the start cells.
3. **Front-loaded Far exposure** may make openings dominate. If so, weight Far T toward recent turns, for example uniform over the last ⅔ of the game.

## Mechanics tags
past-snapshot scoring; interval scoring; region majority; hidden chance-dealt kinds; tide wetness; guarding walker; uproot-and-name; itemised reveals; load-scaled history
