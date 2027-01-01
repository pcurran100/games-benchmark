# Glisten Glebe

## Pitch (2 sentences)
Two snail-keepers crawl a Day snail and a secret Night snail across a parish slate, leaving slime that dries out of sight within three rounds. Parish surveys then score a randomly chosen square and a randomly chosen old span of rounds, using only that span's trail geometry: who crossed whom last, which untouched cells were ringed, and which spores fell before the slime sealed them.

## Components
- A 9×9 slate, columns A–I and rows 1–9.
- Per player: one Day snail (public) and one Night snail (hidden).
- Chance spores in four species (moss, cup, rime, lichen), each with value 1–3.
- A score track and the public survey schedule.

## Rules
**Setup.** P1's Day snail starts on A5 and P2's Day snail on I5. Chance privately places each Night snail on a random cell of its owner's second column (P1: column B, P2: column H); only the owner sees this. The public schedule gives R rounds and a survey after every S-th round (see Load parameter). Scores start at 0.

**Round.** Each player takes one turn. P1 moves first in odd rounds and P2 moves first in even rounds.
- On a turn, choose one of your snails, a direction (N/E/S/W) and a length of 1–3.
- The snail crawls that many cells in a straight line and must stay on the slate.
- Every cell it enters receives a trail step, recorded as (player, snail, round, turn order).
- Cells can hold any number of steps, and snails may share cells.

After both turns, chance drops 7 spores one at a time. Each spore gets a cell (row, then column), a species and a value (1–3), all uniform.

**Wet steps.** A step is wet during the round it is laid and the next two rounds. After that it is dry.

**Crossings.** A crossing happens when a snail enters a cell holding a wet step of an opponent's Night snail, or when a Night snail enters a cell holding any wet opponent step. The crossing is announced with:
- the moving snail,
- the cell,
- the crossed snail,
- the round in which the crossed step was laid.

Day-on-Day crossings are not announced, because both trails are public.

**Observations.**
- Day moves are announced with their full path.
- For a Night move, the owner sees the path. The opponent sees only "Night snail crawls" plus any crossings.
- Spores are announced to both players.

**Survey.** After rounds S, 2S, …:
1. **Draw.** Chance draws three Bounds and three Epochs.
   - Each Bound is a 5×5 square, given by a top-left anchor in A–E × 1–5, plus a species.
   - Epochs X and Y are L consecutive rounds starting at a uniform round in [1, now−L+1].
   - Epoch Z runs from a uniform round among the last 3L rounds up to now.
2. **Strikes.** The leader is P1 at odd surveys and P2 at even surveys. The strikes go in this order:
   - the leader strikes a Bound,
   - the other player strikes an Epoch,
   - the leader strikes an Epoch,
   - the other player strikes a Bound.

   One Bound B (with its species σ) and one Epoch E remain.
3. **Reading.** Every step laid inside B during E is announced (cell, player, snail, round).
4. **Scoring.**
   - *Owned:* a cell of B with at least one step in E belongs to whoever laid the latest of those steps, and scores that player 1.
   - *Enclosed:* take an orthogonally connected group of cells of B that have no step in E. If the group touches no border cell of B, and all its orthogonal neighbours are owned by the same player, that player scores 3 per cell.
   - *Spores:* each σ-spore that landed in B during E scores its value in two cases:
     - it lies on an owned cell and landed in a round earlier than the owner's last step there (it is sealed), or
     - it lies on an enclosed cell, in which case it scores for the encloser.

     All other spores score nothing.

**End.** The game ends after round R and its survey. The highest total wins, and ties go to P2.

**Position shown.** A player sees:
- both Day snails, their own Night snail, and all wet steps except the opponent's Night steps,
- this round's spores,
- scores, the round number and the schedule,
- the current survey's candidates and strikes.

## Load parameter

| load | R | S | surveys | L | decisions | history tokens at end |
|---|---|---|---|---|---|---|
| 0 | 56 | 8 | 7 | 12 | 112+28 = 140 | ~7k |
| 1 | 208 | 13 | 16 | 24 | 416+64 = 480 | ~30k |
| 2 | 416 | 13 | 32 | 24 | 832+128 = 960 | ~60k |
| 3 | 832 | 13 | 64 | 24 | 1664+256 = 1920 | ~120k |

**Token arithmetic for one observer at load 1.** These are word-level estimates; each log line is a readable event.

| Item | Tokens | Count | Total |
|---|---|---|---|
| Own move line | ~22 | per round | |
| Opponent move line (Day ~24, Night ~12) | ~17 | per round | |
| Crossing lines (~0.8 per round × 15) | ~12 | per round | |
| Spore line (7 × 7 + header) | ~55 | per round | |
| **Per round** | **~106** | × 208 | **≈ 22.0k** |
| Draw line | ~45 | per survey | |
| Strike lines | ~40 | per survey | |
| Reading (~30–45 steps × 6) | ~250 | per survey | |
| Score line | ~30 | per survey | |
| **Per survey** | **~365** | × 16 | **≈ 5.8k** |

- The sum is ≈ 27.8k. The digit-heavy real tokenizer adds roughly 10–20%, giving ≈ 31–33k tokens, or about 65 tokens per decision.
- **Chance-generated share:** spores 11.4k + draws 0.7k ≈ 12.1k of 27.8k ≈ **44%**.
- If measured totals miss the target, tune spores per round (6–8).
- **What higher loads add:** more rounds on the same slate. Span epochs X and Y are drawn from the entire history, so the number of askable old rounds (and the bits that matter) grows linearly with load.

## Hidden information and chance
**Hidden.**
- Each opponent's Night path: its start cell and every move.
- It is uncovered gradually through wet crossings (a by-product of moving) and through survey readings, which reveal every Night step inside the surviving bound and epoch, and by implication its absence from that bound at those times.

**Chance.**
- Spores: 7 per round, each with ~9.9 bits.
- Survey candidates.
- Night start cells.

Spores are public and symmetric, and the candidates are public before the strikes. Chance therefore mostly decides what must be remembered and what is asked, not who wins. Sixteen or more surveys average out the draw variance.

## Why it is strategically deep
- **Last step wins a cell, but only within the epoch.** Overlaying a rival's walls now pays only in epochs that end after your overlay.
- **Fallow versus seal.** Stepping on a cell seals its old spores for you, but destroys its openness. An untouched patch accumulates spores that only a ring can capture, and capture pays 3 per cell plus every spore in the epoch.
- **Spoiling.** One step into the rival's fallow patch ruins their ring for every epoch that covers that step. This costs a tempo and might reveal you if their trail there is wet.
- **Night stealth versus speed.** A Night snail overlaying wet trails gets revealed immediately. Waiting for the slime to dry is stealthy but slow, and the rival may revisit.
- **Reading the opponent** rests on hard evidence: crossings, readings and the public choice of which snail moved. Their Night trail affects every strike and every overlay decision.

## What a player must remember
**Old spores.**
- Example: "Round 31: moss 3 at E5."
- Used when deciding to ring E5 at round 100 (about 7k tokens later), which pays only if E5 has stayed unvisited.
- Used again at strikes whenever a candidate epoch covers round 31, which can happen up to the end of the game (up to ~30k tokens later).

**Old visits.**
- The order and owner of every step, because last-in-epoch ownership changes with the epoch's end.
- Only the last 3 rounds are visible.

**Night evidence.**
- A round-69 crossing at F2 combines with a round-80–103 reading showing no Night steps in C3–G7.
- Together they constrain the Night path's geometry over dozens of rounds.

**Decisions that memory informs.**
1. **Movement:** where to ring (fallow age and spore history), where to overlay (old rival walls and the likely Night trail), and where to spoil.
2. **Strikes:** evaluating up to nine bound × epoch pairs against old geometry and spores.

**What forgetting costs.**
- Rings get built on cells visited 40 rounds ago.
- Strikes become coin flips on old epochs.
- The Night posterior collapses to uniform.

**Re-observation is rare.**
- A spore is never re-shown.
- A step is re-shown only if a reading happens to cover it (about 25/81 of the board × a 24-round window).

**What the position does not show:** dry steps, old spores, the opponent's Night snail and trail, past readings, past candidates, or per-cell totals of any kind.

## Questions drawn at use time
- Each survey draws 3 bounds out of 25 anchors × 4 species, and 3 epochs out of ~185 span starts plus 72 open starts.
- The strikes then pick one (bound, species, epoch) triple out of roughly 100 × 257 ≈ 25,700.
- The answer to each triple depends on:
  - the order of all steps in a 5×5 × 24-round window,
  - connectivity of the open cells,
  - spore-versus-step timing.
- A table of scores for all triples costs about 25,700 × 2 players × 6 bits ≈ 300 kbit, which is far larger than the raw log.
- Open epochs (Z) also depend on moves not yet made, so they cannot be pre-answered at all.
- Per-step verdicts do not work either: whether a step owns a cell depends on which epoch end is drawn later.

## Non-derivable record and the 1,000-token note
**Load 1, counted from one observer's view.** These are all needed before the final survey, because span epochs can start at any old round.

| Record | Calculation | Bits |
|---|---|---|
| Spores | 1,456 × (cell 6.3 + species 2 + value 1.6) − last round visible | ≈ 14.3 kbit |
| Public move choices (both Day snails, own Night) | ~310 × 4.6 | ≈ 1.4 kbit |
| Opponent Night evidence (crossings and readings) | ~100 facts × ~10 | ≈ 1.0 kbit |
| **Total** | | **≈ 16.7 kbit** |

Load 2 ≈ 33 kbit; load 3 ≈ 66 kbit. **Honest discount:** the value of individual spores varies, so the decision-relevant core is perhaps 60–80% of the total, about 10–13 kbit at load 1.

**This is not a current-state table.** Ownership depends on where the epoch ends, and spore credit depends on spore timing relative to the last step.

**The best ~1,000-token note (~6–8 kbit) at load 1:**
- Keep the per-cell last owner in each 24-round block (~1.5 kbit).
- Keep the Night posterior as a few likely corridors (~0.5 kbit).
- Keep spore totals per cell and species for coarse blocks only (~4 kbit).

It must drop within-block ordering and exact spore timing. That misjudges sealed spores, block-straddling epochs and fallow ages. The expected full-history-versus-note win rate is about 0.60–0.65. This is a **risk**, not a certainty.

## Memory value under a uniform opponent model
All the memory value rests on hard facts:
- spores (chance),
- public Day paths,
- which snail moved each turn,
- crossing announcements,
- survey readings.

None of it relies on soft evidence from opponent choices. Night moves are sampled with uniform legal (direction, length) transitions.

## Reference player and the value of information
- **How information appears.** It comes as a by-product of moves that already score: a Day sweep owns cells and also detects wet Night steps.
- **What search credits.** Inside a sampled world, search credits the overlay gain on that world's Night trail, so averaging over samples steers it toward likely Night areas. Strike decisions are exact evaluations inside each sample.
- **Horizon.** Survey payoffs arrive up to 26 plies away, so the search needs a guided evaluation: expected survey score over randomly drawn candidates on the current history (cheap, exact per sample).
- **Concealment.** The Night snail's wet-trail avoidance is worth an estimated 15% of the skill, which a uniform-model search underrates.
- **Verdict:** no special reference player is needed, but the evaluation function is essential.

## Creativity: competing plans and the strategy book
**Plans.**
- **Sealer:** long Day sweeps, overlaying rival walls and sealing spore-rich cells.
- **Fallow farmer:** leave a patch untouched, then ring it late with precise 1-steps.
- **Night poacher:** stealthy overlays of dry rival ring walls, or hidden rings.
- **Hunter:** Day sweeps across the likely Night corridor, gaining cells and crossings.

**Open positions.**
- A 3-step seal of a moss cluster versus a 1-step ring extension versus spoiling the rival's fallow patch, all within about a point.
- At strikes, two epochs can be equally bad for you in different ways.

**Strategy-book principles, each with a situation where it is wrong.**
1. *Be the last to step on spore-rich cells.* Wrong when the cell sits inside your own near-finished ring.
2. *Keep the Night snail off wet trails.* Wrong just before a survey whose reading will expose it anyway, or when the overlay breaks a ring in time for the survey.
3. *Spoil every rival fallow patch.* Wrong when the patch touches no plausible bound's interior, or the step reveals your Night snail.
4. *Strike the epoch covering the rival's best ring.* Wrong when your sealed spores in that epoch outweigh the ring.
5. *Move in 3-steps for coverage.* Wrong near a ring, where 1-steps place walls exactly.

## Learning: skill curve and records
**What first-time players get wrong, and what it costs.**
- They trample their own fallow patches and reveal their Night snail constantly.
- They seal spore-free cells.
- They strike by today's board rather than the epoch's.
- Together this costs about 30–40% of the points.

**Lessons from 3–10 games, which transfer across deals because they concern geometry and timing rather than specific spore positions.**
- Fallow age pays.
- A ring needs only the 4 orthogonal neighbours of each cell.
- Dry overlays are stealthy.
- Evaluate strikes per epoch.
- Spoil early.

**Records.** A load-0 record (moves, crossings, strikes, readings and scores, with spores aggregated per survey) is about 4–4.5k tokens; the full log is about 7k.

**Fixed opponent habits a scripted opponent could have.**
- **H1: Night snail always crawls 3 cells and turns clockwise when blocked.** Its crossings then trace a predictable corridor. Exploit it by hunting and overlaying that corridor, for +10 or more points per game.
- **H2: Always strikes the epoch with the most recent start.** The records show Z struck almost every time. Exploit it by investing in old-epoch rings and seals, for about +8 points per survey cycle.

## Tracks served
- **Memory 4:** arbitrary old spans and spores are queried after combinatorial draws, with a large non-derivable record; note resistance is plausible but unproven.
- **Creativity 4:** four plans with real trade-offs, and the book's rules each have clear exceptions.
- **Learning 4:** a visible geometric skill curve, and the opponent habits show clearly in records.

## Seat balance
- Move order within a round alternates, and survey leadership alternates.
- The leader gets the last epoch strike; the other player gets the last bound strike.
- Ties go to P2 (in effect half a point of komi), because P1 moves first in round 1.
- Komi should be re-measured in self-play and adjusted by ±2 points if P1's win rate leaves 45–55%.

## Why simple play loses
- **Greedy (even with a correct posterior):**
  - maximises the value of a hypothetical survey now,
  - so it seals constantly, trampling fallow cells that would have paid 3+,
  - and crosses wet trails, revealing its Night snail.
  - It never builds rings, whose value appears only several turns later.
- **Random and first-legal players** build no walls and no rings, so each should score ≤35%.

## Closest existing games and how this differs
**Published games.**
- *Fury of Dracula / Letters from Whitechapel* (hidden trails revealed on contact): those are asymmetric chases with capture. Here both sides are hidden, and trails matter as scoring geometry over windows.
- *Go / Dots and Boxes / Splix-type games* (enclosure): here enclosure is judged only within a chance-chosen past span, with last-step ownership.
- *Tron:* trails do not block here.

**Benchmark games.**
- *Hagmoss* raids caches via anonymous footprints; here there are no caches, and crossings are attributed.
- *Belated Salon* judges a chosen epoch of hanging history; here it is trail geometry plus a bound/epoch strike protocol.
- *Crossways Almanac* and *Scionwood Fair* score traffic or flights in an old season; here enclosure, ordering and spore sealing are spatial and temporal at once.

## Determinization sampler
**Opponent Night snail: an exact HMM.**
- The state is its cell (81 states). There is one transition per opponent Night turn, over ≤12 legal (direction, length) moves, uniform.
- Each piece of evidence attaches to a single transition through that move's path cells:
  - crossings announced during the move,
  - no-crossing facts along the path, checked against the observer's wet steps,
  - the observer's later crossings, or non-crossings, of that move's steps in the next 2 rounds,
  - readings: exact in-bound steps, and no other in-bound cells during the epoch.
- Run forward filtering and backward sampling.
  - The forward pass costs about 100 × 81 × 12 ≈ 100k operations.
  - It is recomputed from the earliest move affected by new evidence.
- Sampling costs about 0.3–1 ms per sample.
- Spores and own moves are known and fixed.

**Views from a subset of the history.**
- Every snail, own ones included, becomes an HMM with evidence only from the retained lines plus visible wet steps and positions.
- Forgotten spores are drawn i.i.d. from the prior.
- Score totals are ignored as a constraint (an approximation).
- Cost is about 2–4 ms per sample.

## Size estimate
- **Decisions per game:** 140 / 480 / 960 / 1920.
- **Branching:** moves 8–24 (about 16 on average); strikes 3, 3, 2, 2.
- **Action ids:** 24 moves + 3 strikes = 27.
- **Chance nodes:** 21 per round (row, column, species×value, over 7 spores), plus survey draws with ≤25 outcomes each.
- **Events per decision:** about 2.
- **Playout cost:** an internal fast simulator (direct sampling, bitboard flood fills) gives about 25 ms at load 1 and about 6 ms at load 0.

## Risks
1. Spores dominate the bit count, but individually carry little value, so a coarse aggregate note may pass the summary test.
2. Search horizon: without a good evaluation, MCTS may not value rings or fallow timing, and greedy may keep pace.
3. Plan balance: sealing spam may dominate if spore sealing outweighs rings. Tune the ring value (3/cell) and spores per round.

## Mechanics tags
trail geometry; last-step ownership; windowed enclosure; hidden movement revealed at crossings; drying trails; chance spores; retrospective epoch surveys; strike protocol; HMM determinization
