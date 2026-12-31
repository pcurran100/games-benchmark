# Scionwood Fair

## Pitch
Two orchardists plant and graft face-down scions in shared orchard rows. Wandering bees carry pollen from tree to tree, and the only public trace of each flight is each grower's fruit total. Every ten seasons a Fair names one random past season and a pollen mark, and growers crop or levy trees according to what that long-gone season's bees, neighbours and scions produced.

## Components
- **Orchard:** R rows (A, B, …) × 8 plots (1–8).
- **Scion tiles:** six varieties. Each variety is a pair of pollen marks from {1,2,3,4}: Amber 12, Briar 13, Codlin 14, Damson 23, Elder 24, Fennel 34. Draws are with replacement.
- **Tree markers:** each tree shows its owner and whether it is a sapling or mature.
- **Other:** score track, season marker, Fair markers (s, m, levy tokens).

## Rules
**Setup.** Compatibility is c(X,Y) = 2 − (number of shared marks):
- identical varieties: 0;
- complementary pairs (Amber–Fennel, Briar–Elder, Codlin–Damson): 2;
- all other pairs: 1.

Every tile draw is a chance node, uniform over the six varieties. Each player draws 3 private tiles. Scores start at 0, and P1 receives komi 0.5.

**Season t = 1…N.** The planting row is row ((t−1) mod R)+1.

1. **Orchard.** The season leader (P1 in odd seasons, P2 in even) acts first, then the other player. Each player either **Rests**, or picks a hand tile and then a plot in the planting row:
   - *Empty plot* → **Plant.** The tile goes face-down as the owner's sapling. It is mature from season t+M onward.
   - *Own mature tree* → **Graft.** The old tile is shown to both players and discarded. The new tile goes face-down, and the tree stays mature.

   Then the player refills to 3 tiles. Log lines: "S31: P2 plants at D5." / "S31: P1 grafts D5; Codlin removed." / "S31: P2 rests." The actor's own copy names the planted tile.

2. **Bees** (from season M+1). For each row in order, chance picks one of 30 equally likely flights: 3, 4 or 5 consecutive plots, flown east (increasing) or west.
   - A mature tree in the flight receives fruit if its upstream neighbour (the previous plot in flight direction) is also in the flight and holds a mature tree.
   - The fruit it receives is c(upstream scion, its own scion). That upstream tree is its *pollinator* for the season.
   - Log: "S31 Row D: bees 2–6 east; fruit P1 3, P2 1." The numbers are each owner's total fruit received in that flight. Fruit itself scores nothing.

**Fairs.** After every season t divisible by 10, from 40 onward:
- Chance draws a season s, uniform on M+1…t, and a mark m ∈ 1–4. Log: "Fair 70: season 23, mark 3."
- **Yield** Y(X) of a tree is the fruit X received in season s, doubled if its season-s pollinator carried mark m. Scions are taken as they were in season s.
- Players alternate Fair actions, starting with the Fair leader (P2 at odd-numbered Fairs, P1 at even). Each player takes at most 2 actions. Choosing Stop ends that player's actions.

Fair actions:
- **Crop** an own mature tree X: show X's tile, score 1+Y(X), and remove X.
- **Levy** an opponent's mature tree X that has not been levied this Fair: show X's tile, then turn it face-down again.
  - If X's season-s pollinator was your tree and Y(X) > 0, you score Y(X), and X cannot be cropped this Fair.
  - Otherwise you lose 2.

Any own mature tree may be cropped, and any opponent mature tree may be levied. Legality never depends on s. Log: "Fair 70: P1 crops B6 (Briar), +5." / "Fair 70: P2 levies C3 (Elder), fails, −2."

**End.** The game ends after the Fair that follows season N. The higher score wins.

**Position shown:**
- the grid, with each tree's owner and sapling/mature status;
- your own tiles on the board and in hand;
- both scores, the season number and the planting row;
- during a Fair: s, m, levy tokens and actions left.

**Not shown:**
- past flights or fruit totals;
- planting and graft seasons;
- former occupants of plots;
- any tile that was shown and then hidden or discarded (graft removals, crops, levies);
- your own trees' former scions.

## Load parameter
| load | rows×plots | N | M | Fairs | decisions | flight lines | history at last decision |
|---|---|---|---|---|---|---|---|
| 0 | 4×6 | 30 | 6 | after 12,18,24,30 | ~141 | 96 | ~3k |
| 1 | 14×8 | 110 | 12 | 40,50…110 (8) | ~457 | 1,372 | ~32k |
| 2 | 18×8 | 170 | 12 | 40…170 (14) | ~721 | 2,844 | ~65k |
| 3 | 24×8 | 260 | 12 | 40…260 (23) | ~1,117 | 5,952 | ~133k |

Load 0 uses flights of 3–5 plots in a 6-plot row, which gives 18 outcomes.

**Decisions.**
- Per season, each player takes ~1.75 decisions: Rest is 1 decision, Plant or Graft is 2.
- A Fair takes ~9 decisions: up to 4 actions × 2 decisions (row, then plot), plus Stops.
- Load 1: 110×3.5 = 385, plus 8×9 = 72, giving 457.
- Load 2: 595 + 126 = 721.
- Load 3: 910 + 207 = 1,117.

**Tokens.** A flight line ("S31 Row D: bees 2–6 east; fruit P1 3, P2 1.") is about 21 tokens. Flights are logged from season M+1.
- Load 1:
  - 98 seasons × 14 rows = 1,372 lines × 21 = 28.8k;
  - orchard lines: 220 × 11 = 2.4k;
  - Fair lines: 8 × ~100 = 0.8k;
  - total ≈ 32k, about 70 tokens per decision.
- Load 2: 2,844×21 = 59.7k + 3.7k + 1.4k ≈ 65k.
- Load 3: 5,952×21 = 125k + 5.7k + 2.3k ≈ 133k.

**What load scales.** Higher load adds rows (more trees and pollinator chains), more seasons (older draws, more graft epochs per tree) and more Fairs. Decision-relevant information grows with load, not just the length of the log.

## Hidden information and chance
- **Hidden from the opponent:** each player's 3-tile hand and the current scion of each of their trees. The owner sees both.
- **Chance:**
  - tile draws (6 outcomes each);
  - flights (30 outcomes per row per season);
  - Fair season (two-stage: block, then season, each ≤30 outcomes) and Fair mark (4 outcomes).

Chance mostly decides what players learn. Fruit totals are two linear constraints per flight over the scions in a window of ≤5 plots. Flights and Fair draws act on both orchards symmetrically. Over 8+ Fairs, orchard quality and Fair play decide the winner, not individual draws.

## Why it is strategically deep
Several viable plans compete:
- **Fortress rows.** Alternate complementary pairs, so every own–own edge is worth 2. Spread different pairs over rows so that every mark m doubles somewhere. Own–own edges cannot be levied.
- **Pollinator parasitism.** Plant complementary scions next to opponent trees. This gives levy rights on them, but it also feeds their crops: a race decided by Fair order.
- **Denial.** Put an identical scion beside a key opponent tree. This zeroes the contested edge in both directions. It needs a confident inference of their scion.
- **Graft tempo.** Re-scion a tree once its neighbours are inferred. This helps only future seasons, since past seasons keep the old scion, and it publicly reveals the removed tile. Grafting early buys more draw-eligible seasons.
- **Fair sequencing.** You face a choice:
  - crop your best tree;
  - levy their best tree first, which is worth up to a 9-point swing;
  - hold back a strong pollinator whose removal would hurt your neighbours' future record.

**Reading the opponent** means solving their current scions from fruit sums, crop and levy reveals and graft removals. Each later reveal reinterprets dozens of old sums.

**Costs.** Information that only matters later has a price now:
- grafts and crops reveal tiles;
- levies risk −2;
- planting next to the opponent shares value with them.

## What a player must remember
1. **Flight geometry (row, segment, direction) of every row-season.**
   - Appears: every season.
   - Used: at any later Fair, up to ~95 seasons (~30k tokens) later.
   - Why: it decides which trees had a pollinator in season s.
   - Forgetting it: crops become blind (expected 1+0.6 instead of ~5), and levies become −EV, so they are abandoned. About 8 points per Fair.
   - Re-observed: never.
2. **Occupancy history (planting season per plot, crop seasons).**
   - Used: to know which tree sat upstream at s and whether it was mature.
   - The position shows only current trees, with no planting seasons.
3. **Graft epochs and removed scions,** including your own trees' former scions.
   - Used: Y depends on the scions present at s.
   - Re-observed: never; each removed scion is shown once.
4. **Crop and levy reveals.**
   - A crop reveal fixes the variety of a donor that has since been removed, for all old seasons it served.
   - A levy reveal is the only re-view of a living opponent scion: at most once per Fair, at risk of −2.
5. **Fruit totals.**
   - Constraints on current opponent scions.
   - They need geometry and occupancy to decode, and they gain meaning when neighbours are later revealed.

**Cheap re-observation limits.** Current opponent scions are partly rebuildable from recent fruit sums. Geometry, occupancy timing and old scions are not. At load 1, a last-8k-token player (~27 seasons) is blind on about 45% of Fair draws (0% at Fair 40, 71% at Fair 110). A present-only player is blind on all of them and also lacks scion beliefs.

## Late-reference mechanism
Each Fair draws an arbitrary past season s and a mark m. Every crop and levy decision then hinges on that season's raw lines:
- the flight segment and direction in each row;
- who stood where, and whether they were mature;
- which scion each tree carried then, including since-grafted or since-cropped donors;
- the decoded compatibility of mixed edges.

When a flight line is logged, it has only about a 21% chance of ever being drawn (summed over later Fairs), and the mark is unknown, so a single "value per tree-season" cannot be precomputed. A crop that reveals a donor at season 90 retroactively changes the yields of its neighbours at seasons 20–89.

## Sufficient statistic and the 1,000-token note
**Load 1 minimal content:**
| component | bits |
|---|---|
| flights: 1,372 × log2 30 | ≈6,700 |
| orchard actions and occupancy | ≈1,100 |
| reveals | ≈300 |
| per-row joint posterior over current opponent scions | ≈500 |
| total | ≈8,600 |

About 85% of these bits are still relevant, because few trees are ever cropped. Under an aggressive dense code this is about 2,700–3,400 tokens. Any legible row-season table needs ≥5,000 tokens.
- Load 2: ≈17k bits.
- Load 3: ≈34k bits.

**Not a current-state table.** The geometry is a log, not a state. The scion posterior is a joint set over chains, not marginals.

**Best 1,000-token note (load 1):**
- current trees with planting seasons and graft epochs (~250 tokens);
- opponent-scion beliefs (~150 tokens);
- ~600 tokens of sparse "high-value events": own tree X received c=2 at season s from a donor carrying marks ab, plus opponent trees fed by mine.

Strong fortress orchards produce about 1,200 such events, so the note keeps roughly 15–25% of them. It must drop most geometry and the raw sums needed to re-decode mixed edges after later reveals. The estimated cost is ~5–7 points per Fair, roughly 45 points per game, with an expected win rate of ~30% for the note-keeper.

**Printed "memory aids" table.** It would list current trees, planting seasons, epochs, revealed scions and marginals (~400 tokens). It captures occupancy but not the flights, which are about 80% of the decision-relevant bits.

## Memory value under a uniform opponent model
All memory value comes from hard data:
- chance flights;
- fruit totals, which are deterministic functions of scions;
- reveals at graft, crop and levy;
- Fair outcomes.

Opponent tile choices can be treated as uninformative, because priors are i.i.d. uniform per tile. Nothing relies on reading intent. Concealment is impossible: scions are fixed by the tiles drawn, and fruit is reported automatically.

## Seat balance
- The season leader alternates.
- With R even, each player leads planting in R/2 rows.
- The Fair leader alternates. P2 leads the first Fair, which gives a 4–4 split at load 1 and 7–7 at load 2. At load 3 (23 Fairs) P2 leads 12, and komi is raised accordingly.
- Komi starts at 0.5, which also removes draws, and will be tuned to keep P1 at 40–60% in strong self-play.
- No end-of-game last-mover edge: the final Fair has the same structure as the others.

## Why simple play loses
- **Greedy:** no points are scored outside Fairs, so a greedy player plants arbitrarily. That gives few c=2 own edges, many contested edges, and no mark diversity. At Fairs it crops the highest immediate yield but loses levy races and removes key pollinators.
- **Random:** levies frequently (−2) and builds a random orchard. The expected best crop is about 2 instead of 5.
- **First-legal:** always plants tile 1 at the lowest plot, creating predictable, levy-exposed chains.
- **Search depth:** deep search wins by building fortresses, valuing graft timing and sequencing Fair races.

## Closest existing games and how this differs
- **Photosynthesis:** trees grow and score over time, but all information is public and the sun is deterministic. There are no hidden compatibilities and no retroactive judging.
- **Arboretum:** rows of trees with hand-dependent scoring, but it is a single static evaluation with no temporal record.
- **Benchmark designs:**
  - *Belated Salon* also judges a past epoch, but there the epoch is chosen by hidden critics, and the judged quantity is visible hanging. Here the epoch is drawn by chance, and the judged quantity is a pairwise compatibility recoverable only from geometry plus sum constraints, with contested levies.
  - *Canker & Comb* (an orchard with evolving rot and window counts) has no pollinator graph and no past-season Fairs.
  - *Seedline* has no breeding or orders; allele pairs here only define a compatibility metric.
  - *Leat Assize* and *Spurious Hands* revisit one random old item. Here a whole season of a multi-row network is revisited.
- **Not repeated:** this is not recycling (Homing), public contracts (Monsoon Forwards) or permutation deduction (Wreck Almanac).

## Determinization sampler
**Belief state.**
- The rows are independent, because draws are i.i.d.
- For each row, keep the exact set of consistent assignments to that row's current unrevealed opponent scions, with uniform weights.
- Updates:
  - opponent tree matures: multiply the set by 6 (saplings are independent until mature);
  - flight: filter by its two sums, a local factor over ≤5 plots;
  - graft, crop or levy reveal: condition on the revealed tile, then add a fresh variable for a new scion.

**Sampling a world.**
- Draw one assignment per row.
- Draw the opponent's hand as i.i.d. uniform.
- Draw future chance from the rules.
- If a row set exceeds 50k, switch that row to exact forward filtering over a 4-plot window state (1,296 states).
- Cost ≈ 14 × (index draw) + hand ≈ 0.1 ms per sample. Upkeep is ~14 numpy filters per season.

**Subset views.** For a view built from part of the history:
- Start from the current position: current trees, unknown scions uniform, and planting seasons unknown (sampled uniformly before the window).
- Replay only the remembered lines.
- Forgotten flights are independent of the remembered lines once their fruit lines are also forgotten, so sample them uniformly from the 30 outcomes.
- Rebuilding takes ~10 ms per decision.

## Size estimate
| load | decisions | events per decision |
|---|---|---|
| 1 | ~457 | ~3.4 lines |
| 2 | ~721 | — |
| 3 | ~1,117 | — |

**Branching factor:**
- tile choice: ≤4;
- plot: ≤8;
- Fair row: ≤R+1 (≤25);
- Fair plot: ≤8.

**Action ids:** Rest + 3 tiles + 8 plots + 24 rows + Stop = 37.

**Playout (load 1):** ≈1,600 chance nodes plus 460 decisions, about 2,100 steps at ~10 µs each, so ≈25–30 ms.

## Risks
1. **Recall dominance.** Fair choices may reward memory so strongly that a perfect-memory weak planner beats a strong one. Mitigations: tune the crop cap, the levy penalty and doubling, so that fortress quality decides how many high-yield trees exist.
2. **Compression and the window.** Current scions can be rebuilt from recent sums, so the memory edge rests on draws older than the window (~45% of Fairs at load 1). A dense flight code might fit more than estimated. Fallbacks: start Fairs later, or bias s toward older seasons.
3. **Sampler and speed.** Row sets with many weakly constrained opponent trees, or the 14 flight nodes per season, may push the per-sample time and playout budget.

## Mechanics tags
Long-term hidden projects; tile placement in shared rows; hidden pairwise compatibility; sum-constraint inference; chance-drawn past-season scoring (late reference); grafting with reveal; contested levies; alternating Fair sequencing; komi.
