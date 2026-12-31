# Crevasse & Splay

## Pitch (2 sentences)
Two farmers share a river delta. They claim plots, hide levee tiles of unknown height in the mud, and each round's flood shows whose walls were real, where the held-back water spills, and whose fields gain rich silt by drowning first.

## Components
- A board of 5 columns (A–E) by 4 rows (row 1 at the apex, row 4 at the sea), giving 20 plots. Each plot has a silt track from 0 to 3.
- For each player: 5 claim markers, 2 breach tokens, and a private bag of 8 levee tiles valued 0, 0, 1, 1, 2, 2, 3, 3. The bag's contents are public.
- 6 crest cards, each naming one random column.
- A score track.

## Rules
**Setup.** All plots start with silt 0. Each player secretly draws 4 tiles from their own bag. Reveal the crest cards for rounds 1 and 2. P2 starts with 1 point.

**Rounds.** There are six rounds. The base flow is 1 in rounds 1–2, 2 in rounds 3–4, and 3 in rounds 5–6.

1. **Draw.** In rounds 2–5, each player secretly draws 1 tile. In rounds 2–5, reveal the crest card for the following round.
2. **Actions.** P1 starts odd rounds and P2 starts even rounds. Players alternate until each has taken two actions. An action is one of:
   - **Claim:** put a marker on an unclaimed plot.
   - **Levee:** put a tile from your hand face-down on an unclaimed plot or a plot you claim. You choose the tile first, then the plot.
   - **Breach:** spend a breach token. Discard the highest face-up tile from a plot that is orthogonally next to a plot you claim.
   - **Pass.**
3. **Flood.** Each column gets inflow equal to the base flow, plus 2 in the crest column. The water enters that column's row-1 plot. Resolve rows 1 to 4 in order, and within a row from A to E. When water w > 0 reaches a plot, flip all its tiles face-up. The plot's wall W is the sum of its tiles.
   - If w > W, the plot **floods**. Discard its tiles and add 1 silt (maximum 3). Then w−1 flows to the plot directly below.
   - If w ≤ W, the plot **holds**. Its tiles stay face-up. The plot's controller sends all w to the plot diagonally down-left or down-right. At an edge, only one direction exists.
   - The controller is the owner if the plot is claimed. Otherwise it is the player whose tiles there total more, with ties going to whoever placed there first.
   - Water arriving at a plot from several sources adds together. Water leaving row 4 drains to the sea.
4. **Harvest.** Each claimed plot that did not flood this round scores 1 + its silt for its owner.

**End.** The game ends after the round-6 harvest, and the higher score wins. Ties go first to more total silt on claimed plots, then to P1.

**Observations.** Both players see all public events. You privately see your hand, your bag draws, and the values of your own face-down tiles. You see the opponent's hand count, bag count and face-down positions, but not their values. Every flipped or discarded tile is public.

## Hidden information and chance
- **Each player's hidden reserve.** You never see which tiles are in the opponent's hand or under their face-down levees. Because the 8-tile multiset is public, elimination counting tightens over time: once both of a player's 3s are revealed, their remaining face-down tiles total at most 2 each.
- **Gradual uncovering.** Tiles flip only when water actually reaches them. Hidden walls on plots that stay dry can stay unknown all game, so a 0-tile decoy can protect a plot simply by deterring deflection.
- **Chance decides knowledge, not outcome.**
  - Bag draws decide only *when* each player's identical set arrives. Everyone holds all 8 by round 5.
  - Crest cards are forecast one round ahead, so they change plans rather than settle games.
  - No die resolves a contest. Floods are fully deterministic given the walls.

## Why it is strategically deep
The flood is a deterministic cascade, but its inputs are partly hidden. Each choice interacts with the cascade in several ways:
- **Holding a plot relocates water instead of stopping it.** A wall at B1 protects B1, then throws full-strength water onto A2 or C2, where it merges with other streams.
- **Flooding is not pure loss.** A drowned plot gains silt and becomes worth up to 4 per round later.
- **Walls you build can be used against you.** A neutral wall you build upstream may be claimed by the opponent, who then controls its spill.
- **Revealed walls are breach targets.** A wall that holds becomes public, and the opponent can breach it.

Players therefore balance three things:
- Exposure now against silt later.
- Spending hidden tiles against the deterrent value of keeping them hidden.
- Action tempo against keeping reserves in hand, since there are 2 actions per round for 13 resources.

## Competing plans and room for creativity
1. **Seaward spread.** Claim rows 3–4 early and spend few tiles. This gives steady 1-point harvests and leaves tiles free to defend against spills.
2. **Drown-then-wall (silt farming).** Claim row-1 or row-2 plots early and let them flood in rounds 1–2. Then hide walls just ahead of the rising base flow, producing 3–4 points per round late.
3. **Spillmaster.** Put levees on unclaimed upstream plots to gain spill control. Then steer held water, often merging two streams, onto the opponent's plots, and breach their revealed walls.
4. **Late grab.** Keep claim markers while unclaimed plots silt up. In round 3 or 4, claim a silt-3 plot and wall it in the same round.

**Typical open positions.**
- *Round 3, base 2, crest forecast on D.* "Hidden 2 on my silted B1" and "claim the silt-2 unclaimed C2 below the opponent's revealed C1 wall" are about equally strong. The first secures 3 per round. The second gambles that the opponent spills left.
- *Spill decision.* Sending water onto the opponent's walled plot can make them flip a decoy. Sending it onto your own already-flooded plot adds silt there. Both are reasonable.
- *Pass versus place.* Passing keeps a 3 hidden until the crest round. Placing it now buys deterrence. Both can be right.

**Where a strong player deviates.**
- A strong player will leave their own row-1 plot unwalled in round 4 when the crest falls elsewhere, giving up 3 points to reach silt 3.
- A strong player will deliberately spill onto the opponent's *unclaimed* neighbour plot when a soaked plot is worth less to the opponent than the flood it absorbs.

## What a strategy book would say
1. **"Claim early; every round unclaimed is lost harvest."**
   - *Exception:* unclaimed row-1 plots silt up for free. A marker held until round 3 can buy a 4-point-per-round plot.
2. **"Let upstream plots flood twice, then wall."**
   - *Exception:* when the opponent controls a wall diagonally above you, merged water will exceed any wall you can afford. Sell the plot early, or fortify the controller's plot.
3. **"Keep walls hidden; revealed walls invite breaches."**
   - *Exception:* once the opponent's breaches are spent, a visible 3 is perfectly safe. Revealing it also signals that your other face-down tiles are weaker, which can bait a wasted deflection.
4. **"Always spill toward the opponent."**
   - *Exception:* if the spill would flood an unclaimed plot the opponent wants to claim, you are giving them silt. Spilling onto your own walled plot can be better.
5. **"Count the opponent's bag; after both 3s show, their face-down tiles are bluffs."**
   - *Exception:* before round 5 some tiles are still undrawn. A tile counted as "missing" may be in the bag rather than on the board.
6. **"Never pass."**
   - *Exception:* in rounds 1–2, passing can keep tile identities secret until the crest is forecast. Late in the game, passing denies the opponent information about where you will commit.
7. **"Don't put levees on unclaimed plots."**
   - *Exception:* a single 1-tile on an unclaimed plot above the opponent's silt farm gives you spill control there for the rest of the game.

## Seat balance
- The start player alternates every round.
- P2 receives 1 starting point, which is tunable from 0 to 2 in self-play to reach a 40–60% first-player win rate.
- Spill controllers are fixed by board state, not by seat.

## Why simple play loses
- **Greedy one-ply play** claims seaward and walls whatever is threatened now. It never farms silt and is exploited by merged spills.
- **Random play** wastes tiles on plots that never see water.
- **First-legal-move play** claims A1, A2, … in order and floods out.
- Strong play typically scores 30–40 against about 15–20, and 1000-simulation search understands rounds 5–6 far better than 10-simulation search.

## Closest existing games and how this differs
- **Stratego:** hidden-value pieces revealed on contact. Here nothing moves or captures. Hidden values are walls tested by a shared deterministic cascade, and holding *redirects* force onto third plots.
- **Downfall of Pompeii:** placement followed by a flowing hazard. In that game the hazard is drawn and players' items are removed. Here flow is computed from player walls, and flooding *improves* land.
- **Tigris & Euphrates:** a positional shared board. It has no hidden values and no flow.
- None of these has spill control, silt timing, or a public-multiset count of hidden walls.

## Determinization sampler
This sampler is exact. From one player's view:
1. Take the opponent's multiset {0,0,1,1,2,2,3,3} and remove every opponent tile already seen face-up or discarded.
2. The remainder exactly fills three sets of slots with known counts: the opponent's face-down board slots (known positions), their hand, and their bag.
3. Shuffle the remainder uniformly and deal it into those slots.

Untested face-down tiles carry no other constraint, so no rejection is needed. Future crest cards are ordinary chance nodes with 5 outcomes each. An optional refinement weights deals by a learned prior that higher tiles sit on claimed plots.

## Size estimate
- **Decisions per game:** 24 actions, each taking 1–2 decisions (type then plot), give about 42–46. Spill choices add about 8–15. The total is about 55–60.
- **Branching factor:**
  - The type decision has at most 7 options.
  - The plot decision has at most 20.
  - The spill decision has 2.
  - Forced single options are auto-played.
- **Distinct action ids: 29.**
  - 7 types: Claim, Levee-0, Levee-1, Levee-2, Levee-3, Breach, Pass.
  - 20 plots.
  - 2 spill directions.
- **Chance outcomes:** tile draws have at most 4 values; crest cards have 5 outcomes.
- **Playout cost:** about 60 cheap steps plus 6 floods of 20 plot tests, well under 1 ms in Python.
- **Bound:** exactly 6 rounds and 24 actions, so the game is finite.

## Risks
- **Silt farming could dominate.** Tune the base flow, crest size or silt cap.
- **Spill choices may become obvious.** Merges and gifting silt counter this, but self-play must confirm that at least 20% of positions are open.
- **The decision count is near the lower end of the 40–150 range.** If it is short, use 3 actions per round.
- **The starting point for P2 needs calibration.**

## Mechanics tags
Positional placement; hidden-value reserves; deterministic flow cascade; directed overflow; terrain improvement through loss; public-multiset counting; forecast chance; area control.
