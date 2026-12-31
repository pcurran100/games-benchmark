# Canker & Comb

## Pitch (2 sentences)
Two rival beekeepers share one row of fruit trees for a long campaign of seasons. Each tree carries a hidden rot level and a hidden blight strain that grow, heal and spread by fixed public rules, and every score depends on how well a player projects old, scattered evidence forward through those rules.

## Components
- A row of N tree spots. Each spot holds a living tree or a stump.
- Each tree instance has a hidden **rot** (an integer, 0 and up) and a hidden **strain** (Copper or Sulphur).
- Two keeper pawns.
- H hives per player.
- k secret patron cards per player.
- Fruit/honey score track, hidden patron tallies, a weather marker and a season/turn marker.

## Rules
**Bands.** A tree is *clean* at rot 0–2, *pale* at rot 3 and *sporing* at rot 4 or more. A hive on spot h *covers* spots h−1, h and h+1 (clipped to the row).

**Setup.** Chance deals every spot a tree with rot 0–4 (weights 3,3,2,1,1) and a strain (50/50). Both values are hidden. P1's keeper starts on spot 1 and P2's on spot N. All hives start in their owners' sheds. P2 receives a komi of 0.5.

**Season s = 1..S.** Chance announces the weather: Dry, Copper-damp or Sulphur-damp (1/3 each). P1 starts the odd seasons and P2 the even ones. The players then alternate turns until each has taken T turns.

**Turn.** A turn is one action out of 25: a keeper step d ∈ {−2,−1,0,+1,+2} (the keeper must stay on the row) combined with one act on the keeper's new spot.
- **Scout:** you privately learn the tree's rot, and also its strain if rot ≥1. Scouting is legal on a stump, where it learns nothing.
- **Copper spray / Sulphur spray** (living tree): if the strain matches the spray, rot −2 (minimum 0). Nobody is told whether it worked.
- **Harvest** (living tree, not yet harvested this season): you gain 3/3/2/1/0 fruit for rot 0/1/2/3/4+, and the amount is announced. The tree then gains +1 rot.
- **Hive** (living tree with no hive on it): place a hive from your shed here. If your shed is empty, move your longest-placed hive here instead.

*Hum:* after any act on spot x, every hive covering x announces its clean count and its sporing count.

*Gusts:* chance then picks two spots w (uniformly, one after the other). For each, the game announces the number of clean, pale and sporing trees among the living trees on spots w−1..w+1, plus the strain of every sporing tree there.

**Season end.** All steps use the values at the start of this phase.
1. Each hive, in spot order: if any living tree it covers is sporing, the hive is *dusted*, and the announcement names the sporing strains. Otherwise its owner scores honey equal to its clean count, and that is announced.
2. From season 3 onward, each player privately learns which of their own patron spots hold a clean living tree. Each such spot gives that player +2 hidden points.
3. Every living tree's rot changes by the sum of these terms (minimum 0):
   - +1 for each dusted hive covering it whose announced strains include its strain;
   - +1 for each adjacent stump;
   - +1 if the weather matches its strain and its rot is ≥1;
   - +1 if its rot is ≥3;
   - −1 if its rot is ≤2 and at least one undusted hive covers it.
4. Trees at rot ≥6 wither into stumps, and this is announced. Any hive on a withered tree returns to its owner's shed. A stump that withered two season-ends ago sprouts a sapling: chance deals it rot 0–2 and a strain (all uniform), and only the sprouting itself is announced.
5. Harvest marks are cleared.

**Patrons.** After season 2 ends, each player secretly picks k distinct spots, one decision per spot. P1 picks first and P2 second, and neither sees the other's picks. Both players may pick the same spot.

**Observations.** Everyone sees all actions, weather, gust spots, hums, honey, dust, withering and sprouting. Only the acting player sees their scout results. Only the owner sees their own patron spots, patron lines and patron tally.

**End.** After season S, both players reveal their patron cards and tallies. The higher total of fruit + honey + patron points + komi wins. Ties cannot happen.

**Bound.** A game has exactly 2·S·T + 2k decisions.

## Load parameter
| load | N | H | k | S | T | decisions |
|---|---|---|---|---|---|---|
| 0 | 10 | 2 | 1 | 10 | 6 | 120+2 = 122 |
| 1 | 14 | 3 | 2 | 36 | 7 | 504+4 = 508 |
| 2 | 18 | 4 | 3 | 62 | 8 | 992+6 = 998 |
| 3 | 24 | 5 | 4 | 98 | 10 | 1960+8 = 1968 |

**Log per turn** (characters / 4 ≈ tokens):
- action line, e.g. "S12.05 P2: keeper 8>10, harvest 10: 2 fruit.": 50 characters;
- hums, about 1.3 lines × 48 characters: 62;
- two gust lines, e.g. "S12.05 gust@6 (5-7): 1 clean, 1 pale, 1 sporing [copper].": 100;
- private scout lines, amortised: 5;
- total about 217 characters.

**Log per season end:** a weather line (35), 2H hive lines (×50), k patron lines (×40) and about 2 wither/sprout lines (×30).
- Load 1: about 460 characters over 14 decisions, so +33 per decision. That gives about 250 characters ≈ 62.5 tokens per decision. 508 × 62.5 ≈ **31.8k tokens**.
- Load 2: season end about 615 / 16 = +38, so about 64.5 tokens per decision. 998 × 64.5 ≈ **64.4k**.
- Load 3: about 785 / 20 = +39, so about 65 tokens per decision. 1968 × 65 ≈ **128k**.
- Load 0: about 122 × 60 ≈ 7.3k.

Load scales the number of trees, hives and patrons, which is the size of the joint hidden state. It also scales the number of seasons, which sets how long a strain fact or trajectory must be carried and projected. The rules themselves do not change.

## Hidden information and chance
- **Hidden world:** rot and strain of every tree instance, both the initial trees and every sapling. Values evolve deterministically from the public events.
- **Hidden per player:** own scout results, own patron spots and own patron lines and tally.
- **Chance nodes:**
  - initial trees: 10 outcomes each;
  - weather: 3;
  - each gust spot: N ≤ 24;
  - each sapling: 6.
- Chance decides what players learn (gust windows, which trees start sick, sapling values). The world is shared and symmetric, and patrons are chosen rather than dealt, so chance does not hand either player an advantage.

Every inter-tree effect, namely dust strains, stumps and hive coverage, is announced publicly. As a result each tree's trajectory is a function of only its own hidden pair and the public history.

## Why it is strategically deep
**Bistable trees.** At rot ≤2 under an undusted hive a tree heals. At rot ≥3 it grows toward death. Harvesting adds +1, so harvesting a rot-2 tree starts its death spiral, while harvesting a rot-0 tree is safe. Exact rot inside the clean band therefore drives every harvest decision.

**Viable plans:**
- *Apiarist:* build hives on clean clusters for honey every season and pollination healing.
- *Reaper:* take tempo-heavy harvests and deny fruit.
- *Physician:* scout and spray precisely to save valuable trees.
- *Saboteur:* place a hive whose window joins a sporing tree with a suspected enemy patron of the same strain. The dust spreads rot to that patron, but the saboteur gives up that hive's honey.

**Tensions:**
- Scouting costs one of only T turns.
- Spraying blind wastes half its uses, and a spray helps a tree both players can harvest.
- Hives are slow to move: the rule moves your oldest hive.
- Keeper steps of ±2 make reach positional, so you cannot be everywhere.
- Saving your patrons also signals where they are.

**Reading the opponent:**
- An opponent who scouts a tree and then sprays Copper on it probably saw a Copper strain.
- An opponent who walks past an unharvested tree probably knows it sits at rot 2.
- Protective acts that pay the opponent no fruit or honey point to their patron spots.

## What a player must remember
At load 1, one season is about 880 tokens, so the last 8k tokens cover only about 9 seasons.

1. **Strains seen while a tree was infected.** These come from a scout at rot ≥1, from a gust naming a sporing tree's strain, or from a spray followed by a hum change.
   - Scouts cannot show the strain once the tree heals to rot 0, so the fact may be unobservable later.
   - It is used whenever that tree faces matching weather, dust or a spray choice, often 10–30 seasons later (9k–26k tokens).
   - Forgetting it costs a 50% wasted spray, a wrong weather projection, or a death spiral nobody saw coming.
2. **Exact-rot anchors plus everything since.** An anchor is a scout, a harvest yield or a patron line. "Everything since" means every later harvest on the tree, every season's hive coverage and dust status, adjacent stumps, weather and sprays.
   - The position shows only the current hives. Coverage history, weather history and spray history exist only in the log.
   - This matters for every harvest decision.
   - Forgetting it means harvesting rot-2 trees into the spiral, or leaving free rot-0 harvests unpicked.
3. **Sprout times.** Old observations at a spot describe a dead predecessor tree. A player who mixes up which observation belongs to which instance mis-projects that spot.
4. **Window constraints that are not yet resolved.** Gust and hum counts over three trees become exact only when a later scout, harvest or wither pins one member. The resolution can arrive many seasons after the count.
5. **Opponent scouts and their follow-ups.** You must remember what the opponent learned and when, in order to infer what they know and their patrons.
   - Patron evidence builds up over 30+ seasons.
   - Misidentifying patrons wastes sabotage, or makes you protect the opponent's spots.
6. **Your own patron lines.** These are free exact facts each season ("clean or not") for projecting your own trees.

**The position does NOT show:**
- any rot or strain;
- tree ages or sprout times;
- past hive positions;
- past weather, sprays or harvests (beyond this season's harvest marks);
- past hums, gusts, honey, dust or withers;
- the opponent's scouting history;
- your past scout results;
- the opponent's patrons.

The position does show: trees and stumps, current hives (your own in placement order), keepers, this season's weather and harvest marks, the fruit/honey scores, your patron spots and your patron tally.

## Why it is hard to summarise
**The best note (~1,200 tokens)** would contain:
- for each current tree, a rot range and a strain probability ("7: rot 1–2, Cu 90%"), about 300 tokens;
- the last hum per hive;
- about 30 recent unresolved window constraints rewritten in current terms, about 450 tokens;
- an opponent knowledge list (trees scouted and when, which spray followed);
- patron suspicion scores.

**What the note loses:**
- **Joint structure.** The posterior is a product of hundreds of three-tree factors, filtered through threshold dynamics that branch: heal versus grow, weather that applies only at rot ≥1, clipping at 0. Per-tree marginals discard the correlations. When a tree withers at season 20 under a known public history, its initial pair is often pinned exactly. With the full history, that propagates back into every window it ever shared, and then forward to its neighbours' current values. A note that kept marginals or dropped old constraints cannot redo that propagation. This is the "later reveal re-interprets earlier events" mechanism, and it happens every time a tree withers.
- **Contextual evidence.** A spray followed by a hum is informative only together with the previous hum of the same hive and the events in between. An opponent's harvest or skip is informative only together with what they had scouted and what else they could reach. The note writer cannot know which of hundreds of such micro-situations will matter.
- **Order and timing.** The same events in a different order produce a different rot, because of thresholds and clipping.

**A memory-aid table** (last scout per tree, last harvest yield, last hum per hive, sprout and wither times, strains named in gusts) would capture perhaps half the value. Honestly, at load 1 a strong note plus such a table may come close to full history. The table still:
- does not project anything forward;
- omits window constraints;
- omits the record of what the opponent knew.

The gap should widen at loads 2–3. There the number of live trees, unresolved factors and opponent interactions grows past what 1,500 tokens can hold, and strains of long-healthy trees must be carried across 60–98 seasons.

## Seat balance
- The start player alternates every season and S is even, so each player starts S/2 seasons.
- Harvest priority and last-turn-before-scoring therefore alternate too.
- Keepers start at mirrored ends of the row.
- Patron picks are hidden, so picking first or second gives no information.
- The residual edge is P1 acting first in season 1. Komi 0.5 removes ties, and it will be retuned (expected range 0.5–2.5) so that P1 wins 40–60% in strong self-play.

## Why simple play loses
- **Greedy one-step player.** It harvests every turn for 2–3 fruit and never places hives. A hive is worth about 2 honey per season for dozens of seasons, against at most 3 fruit now. Greedy also never protects patrons (2 per season each). Its wounds push trees to rot 3 and kill them, and its later yields fall. Expected deficit at load 1 is well over 100 points.
- **Random player.** It wastes steps, sprays the wrong strain and wounds rot-2 trees.
- **First-legal-move player.** It always plays "step −2, Scout", which earns nothing.
- **Shallow search.** It misreads the slow thresholds. Value comes 2–10 seasons after an action (a hive built or a tree spiralling), so 1000-simulation search with good rollouts beats 10 simulations.

## Closest existing games and how this differs
- **Pandemic** (spread to neighbours, outbreaks). Pandemic is cooperative and its infection levels are public. Here rot is hidden, strains are hidden, and spread is triggered by players' hives. It is played competitively for points.
- **Minesweeper** (window counts). Minesweeper's hidden values are static and solitaire. Here they evolve every season and turn, and counts must be projected through dynamics.
- **Spirit Island** (blight cascade). Its state is public, and it is cooperative.
- **Silt & Stargazers** (this benchmark). That game has a hidden static flood order with paid surveys. Here the hidden state is a living ecology with strains, bistable thresholds and spread through hives. Information arrives mostly as public joint window counts, and the hidden objectives are chosen, not dealt.

No betting, bidding, bluff-calling or forced reveals are involved. The only reveal of hidden items is the automatic end-of-game patron reveal.

## Determinization sampler
For player i's view:
1. **Build the variables.** Each tree instance (initial trees and saplings) has a pair (r0, strain), with 10 or 6 values. For each value, simulate that instance's trajectory under the public history. This is cheap: about 40 seasons × a few operations.
2. **Prune with one-tree facts.** These are your scouts, harvest yields, wither times (exact season), your patron lines and the absence of a wither.
3. **Chain DP over the row.** A spot's variable is the tuple of its pruned instance values. Three-spot window factors come from hums, gusts, honey and dust, each at its exact time. Run forward filtering with pair state (x_{i−1}, x_i) and backward-sample.
   - Cost is Σ D³ with numpy, where D is typically ≤20.
   - Forward messages are cached and updated incrementally as the log grows, so one sample takes about 1 ms.
   - If D exceeds 64 at some spot (several poorly pinned instances), fall back to block-Gibbs sweeps over that region (near-exact).
4. **Opponent patrons:** a uniform k-subset of spots. Patron points are hidden and appear in no public line, so this is exact apart from inference about the opponent's policy.
5. **Derived quantities:** the opponent's scout results follow from the sampled world. Future weather, gusts and saplings are drawn fresh.

**Forgetful sampler.** A forgotten observation simply drops its factor. Forgotten gust spots are redrawn, and their results are recomputed from the sampled world. If an opponent action is forgotten and redrawn, the public history changes, so the trajectories and caches are rebuilt for that history (about 10–30 ms). Because all chance is explicit and replayable, this stays exact for the history as it was redrawn.

## Size estimate
- **Decisions:** 122 / 508 / 998 / 1968.
- **Branching:** turns have 15–25 legal options (fewer at the row's edges). Patron picks have N−j options.
- **Action ids:** 25 turn ids plus 24 spot ids, 49 in total.
- **Chance outcomes:** at most 24 per node.
- **Events per decision:** about 4 lines (action, about 1.3 hums, 2 gusts), plus amortised season-end lines.
- **Playout cost:** a load-1 game is about 1,500 nodes (decisions plus chance), at roughly 20–30 µs each with array state. That is about 25–40 ms in Python, and load 3 takes about 4× as long.

## Risks
1. **Recency may be enough.** Two gusts per turn might let a player with only the last ~9 seasons re-estimate the bands well. Then only strains of trees healed to rot 0, exact rot within the clean band, and patron reads would need old memory. Mitigations: lower the gust rate, coarsen gusts to the sporing count only, or have hums report the clean count only.
2. **Degenerate ecology.** Tuning could tip into an orchard that collapses (everything dies, so memory of strains is pointless) or a static one (everything sits at rot 0 and strains never matter). The weather rate, dust strength and sapling rot distribution must be tuned so that about 20–40% of trees are at rot ≥1 at any time.
3. **Long horizon and sampler blow-up.** At 36–98 seasons, MCTS may undervalue hives and patrons. A spot with many sparsely observed instances inflates D. This needs rollout heuristics, and it needs the old-instance marginalisation in the DP cache to work as planned.

## Mechanics tags
multi-season campaign; evolving hidden ecology; deterministic public dynamics on hidden values; bistable thresholds; strain-specific spread; window-count deduction; private scouting; hidden chosen objectives (patrons); spatial keeper movement; tempo vs information; opponent-knowledge inference; vector sabotage
