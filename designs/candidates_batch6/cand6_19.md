# Balefire Moor

## Pitch (2 sentences)
Two war-hosts cross a fogbound moor of hidden bog and tor, building cairns to hold ground and hunting each other's unseen bands. Signal fires are the only way to see. Every band and cairn a fire lights up becomes a verse in the chronicle, and ballads drawn by chance later score arbitrary slices of that chronicle: this place, this ground, these nights, this measure.

## Components
- A 9×9 moor (columns A–I, rows 1–9).
- Nine beacon tors with fuel counters.
- 54 face-down terrain tiles: 30 heath, 15 bog, 9 tor.
- Per player (Moss, Ling): n numbered bands with secret strengths, a supply of C cairns, and score tokens.
- A ballad generator, made of chance nodes.

## Rules
**Setup.** Moss's home row is 1 and Ling's is 9; home rows are heath. The beacons B2, E2, H2, B5, E5, H5, B8, E8 and H8 are tors, each starting with F fuel (visible). Chance deals the other 54 cells face-down: 30 heath, 15 bog, 9 tor. Each player has bands numbered 1–n, and chance secretly deals their strengths from the multiset S. Owners know their own strengths. Bands start on fixed public home-row cells. Each player has a visible supply of C cairns.

**Nights.** The game lasts N nights (N even). Moss takes the first turn on odd nights and Ling on even nights; the other player then takes a turn. Before the first turn of nights 4, 8, 12, … chance draws a ballad.

**Turn.** On your turn, either sing an open ballad, or select one of your bands and give it one order:
- **March:** move 1 or 2 orthogonal steps along the chosen path. A band never enters a cell holding your own band. Entering bog ends the march. Entering a cell holding an enemy band causes a clash and ends the march.
- **Build:** if the band's cell is not a home row or beacon and holds no cairn, place a cairn there from your supply.
- **Kindle:** if the band stands on a beacon with fuel, remove one fuel; the beacon blazes.

A player with no legal action passes.

**Private sight.**
- A marching band's owner learns the terrain of every cell it enters.
- A band ending its turn on a tor shows its owner the four orthogonal neighbours: their terrain, any bands (side and number) and any cairns.
- Entering a cell with an enemy cairn topples that cairn back to its owner's supply. This is public and names the band.

**Clash.** Power equals strength. The band already in the cell gets +1 if the cell is a tor. The higher power stays. The loser is routed to its start cell, or to the nearest free home-row cell if that is occupied. On equal power, both bands are routed. The clash is public and names the cell, both bands and both strengths.

**Blaze.** A blaze witnesses the 13 cells within two steps of its beacon three times: when kindled, after the opponent's next turn, and after the kindler's next turn. Then it gutters.
- Each witness is public. It lists every band (side, number, cell) and every cairn (side, cell) inside, plus the terrain of any of those cells not yet publicly revealed.
- While a blaze burns, its cells are visible on the table.
- Every band or cairn in a witness is one **verse**.

**Ballads.** A ballad states:
- a place: one beacon's 13 cells, or the whole moor;
- a ground: any, heath, bog or tor;
- a window of nights, which may end up to 12 nights in the future;
- a value from 2 to 4;
- a subject, which gives each side a tally over its verses matching the place, ground and window:
  - *Bands:* the number of band verses.
  - *Might:* the total strength of band verses.
  - *Cairns:* the number of cairn verses.
  - *Kin:* the number of distinct bands with at least one verse.
  - *Holdfast:* band verses on cells where that side has a cairn standing at the moment of singing.

At most three ballads are open; drawing a fourth discards the oldest unsung one. Singing removes the ballad. The singer scores its value if their tally is higher, the opponent scores it if the singer's tally is lower, and nobody scores on a tie. The result is public and shows both tallies.

**End.** After night N:
- each standing cairn scores 2, or 3 on a tor;
- add ballad points;
- Ling adds komi K.

The higher total wins. Ties go to the player with more cairns on tors, then to Ling.

**History and position.** A player's history holds every public event plus their own marches, builds, terrain discoveries and tor sightings. An opponent's unseen turn appears as "Night 37: Ling acts unseen."

The position shows only what is physically on the table: home rows and beacons, fuel, supplies, scores, open ballads, the contents of burning blazes, and your own bands (with strengths) and cairns. It does **not** show any of the following:
- terrain seen earlier, whether walked or lit;
- past witnesses and verse tallies;
- enemy strengths and past clashes;
- enemy bands and cairns outside burning blazes;
- old tor sightings.

## Load parameter
| load | n bands | S | C | F | N nights | ballad look-back |
|---|---|---|---|---|---|---|
| 0 | 6 | 1,1,2,2,3,4 | 5 | 4 | 30 | whole game |
| 1 | 9 | 1,1,1,2,2,3,3,4,5 | 8 | 18 | 100 | whole game |
| 2 | 9 | same | 10 | 36 | 200 | 200 |
| 3 | 9 | same | 12 | 72 | 400 | 400 |

The rules never change. Each added load adds more fires on the same hidden moor, more verses, older windows, and more cairns to hold.

**Decisions.** A march, build or kindle turn takes 2 decisions; a sing turn takes 1. That gives about 3.9 decisions per night:
- load 0: about 118 decisions;
- load 1: about 390;
- load 2: about 780;
- load 3: about 1,560.

**Tokens per night at load 1, one player's view.** I assume about 140 of the 162 possible fires are lit (1.4 per night).
- Each fire: kindle line about 18 tokens, plus three witnesses of about 40 tokens each (5–6 entities at about 6 tokens, plus new terrain) = about 138 tokens. At 1.4 fires per night, that is about 193.
- Own order line (path and terrain, e.g. "Night 37: your band 4 marches D5 (heath) to D6 (bog, stops)."): about 25.
- Opponent's unseen-turn line: 10.
- Tor sightings: 0.7 per night × 20 = 14.
- Clashes: 0.4 × 30 = 12.
- Topples: 0.3 × 15 = 5.
- Ballad draw: 35 every 4 nights, about 9.
- Sings: about 8.

That totals about 276 tokens per night, so roughly 28k tokens at night 100, or about 71 tokens per decision. A 10–15% tokenizer margin is needed to reach 32k.

**Other loads.** Load 0 comes to about 6k tokens, load 2 to about 57–64k, and load 3 to about 115–128k.

**Chance share.** Chance-generated lines are ballad draws plus one private strength line at setup, about 4% of tokens. Even if every terrain word in the witnesses is counted as chance, the share stays below 20%.

## Hidden information and chance
Hidden information:
- Terrain, hidden from both players and learned by walking, tor sight and blazes.
- Enemy band strengths (S is public; the assignment is not), revealed only in clashes.
- Enemy band positions.
- Enemy cairn positions.
- Future ballads.

Chance acts only at setup (terrain and strengths) and in ballad draws. It decides what is known and which slice of history is scored. Who wins the verses is decided by where players stand and when they kindle.

## Why it is strategically deep
- **Kindling is double-edged.** A blaze writes verses for both sides for three half-turns. It also exposes the kindler's band on a beacon to clashes, and burns finite fuel.
- **Holding versus hiding.** Cairns score only if they survive. A cairn that is witnessed gets hunted. A band guarding a cairn is not marching toward open ballad windows.
- **Tempo versus points.** Singing costs a whole turn. Not singing risks the discard. Singing while behind hands the opponent the points.
- **Clashes.** Attacking an unseen band is a gamble unless its strength and likely position are remembered. Routing costs the loser many nights of travel.
- **Reading the opponent.** This runs through hard facts: what the blaze showed, which cairn fell, which clash was lost. A band last seen three nights ago at E6, where bog lies to its south, can only be in a few cells.

## What a player must remember
| Fact | Appears | Used | Distance at load 1 |
|---|---|---|---|
| Every verse: night, cell, side, band or cairn, id | each witness | any later ballad | up to about 28k tokens |
| Enemy strengths | each clash | later clashes; Might tallies for old verses | 5–25k tokens |
| Terrain of walked, lit and tor-seen cells | once per cell | paths (bog stops), clash bonus, ground filters | up to about 28k tokens |
| Which enemy cairns were seen and not yet toppled | witness / topple | hunting targets; Holdfast | 2–20k tokens |
| Last sightings of enemy bands | witness / tor / clash | where to march, where to build | 0.5–4k tokens |

Memory informs four different kinds of decision:
1. **Which ballad to sing, and when.** This needs exact tallies.
2. **Where to march.** This depends on open windows still worth fighting for, remembered bogs, and known weak enemy bands.
3. **Which beacon to kindle.** Its value depends on the current tally margins in that place.
4. **Where to build or topple.** This depends on remembered enemy cairns and on lit areas to avoid.

**Re-observation is capped.** Each beacon blazes at most F times, and each blaze costs a band's whole turn on an exposed tor. A verse can never be re-observed: it is a fact about a past night. Enemy strengths are re-revealed only by another clash.

**Cost of forgetting.** A present-only player cannot tally any ballad, does not know any enemy strength, and walks into bogs. A player keeping only the last 8k tokens (about 30 nights) mis-tallies every window reaching further back, which is about 60% of draws at load 1. That player also forgets most strength reveals.

## Questions drawn at use time
Each ballad is drawn at the moment of use through chance nodes with at most 30 outcomes each:
- place (10);
- ground (4);
- subject (5);
- window start, in two stages (block, then night), over the look-back;
- length (5 options, capped at the current night + 12);
- value (3).

At night 80 of load 1, this gives about 10 × 4 × 5 × 80 × 40 ≈ 640k predicates.

Two subjects depend on information that arrives *after* the verses were logged:
- **Might** re-weights an old verse when that band's strength is revealed later.
- **Holdfast** counts old verses only on cells where the side's cairns stand *at the moment of singing*. That cell set is chosen later by both players through building and toppling.

**Why no small answer table exists.**
- Window starts are drawn night by night, so block aggregates are inexact at the window edges.
- Ground filters require cell-level terrain.
- Kin and Might require band identities.
- Holdfast requires individual cells.

So the minimal sufficient statistic is the verse list itself: (night, cell, side, kind, id). A per-entry verdict table does not help, because no ballad asks about one entry. Each ballad aggregates a predicate over hundreds of them.

## Non-derivable record and the 1,000-token note
**Counting at load 1, over about 140 fires.**
- First witness: about 5.5 entities × (3.7 bits for the cell within the blaze + 2 for side and kind + 3.2 for id, averaging about 2.4 with cairns carrying no id) ≈ 45 bits, plus a header (beacon 3.2 + night 6.6) = about 55 bits.
- Second and third witnesses, delta-coded (usually one entity changed): about 8 bits each.
- Per fire: about 71 bits, so about 10 kbit for all fires.
- Clashes: 35 × about 20 bits (cell, ids, night; strengths after the first reveal are cheap) = 0.7 kbit.
- Topples: 25 × 18 = 0.45 kbit.
- Tor sightings: 60 × 10 = 0.6 kbit.
- Terrain: 0.1 kbit.

The total is about **12 kbit at the end of the record**. About 10 kbit is still needed at the 80% point, with about 5 ballads yet to be drawn over arbitrary windows. Nothing here can be derived from the position.

At load 2 the figures are about 24 kbit, and at load 3 about 48 kbit.

**Honest verdict.** Load 1 falls short of the 15 kbit target. It is about 1.6–2× the best dense note. Tuning knobs that reach about 15 kbit are F = 22 or a fourth witness per blaze, at the cost of weaker re-observation caps.

**Why a running table fails.** The record is not a current-state table. The subjects and window edges prevent lossless aggregation:
- Holdfast needs cells.
- Might and Kin need ids.
- Drawn starts need nights.

**The best note.** The best note (about 7 kbit with dense coding) would contain:
- the terrain map (0.1k);
- strengths (0.05k);
- enemy cairns and last sightings (0.4k);
- tallies for open ballads (0.1k);
- about 6k for the verse record.

That means it must either keep per-(place, ground, 4-night block, side) counts for Bands and Cairns only, losing ids, cells and exact nights, or keep a raw subset of about half the fires.

**What the note costs in play.** Either way, it mis-tallies about a third to a half of Might, Kin and Holdfast ballads and edge-sensitive windows. A mis-sing gives the opponent 2–4 points; a missed sing forfeits them. I estimate 5–9 points per load-1 game out of about 70 total, which is decisive in most games between equal players.

## Memory value under a uniform opponent model
All the memory value comes from hard constraints; none of it is inferred from the opponent's choices:
- public witness lists, which give exact tallies;
- clash strengths;
- public terrain reveals and the player's own terrain discoveries;
- topple lines, which give exact enemy band positions;
- tor sightings;
- negative evidence: empty blaze cells, and own marches that passed through cells without a clash.

Enemy cairns that have been seen stay until a public topple, because there is no removal action. A remembered cairn is therefore certain.

## Reference player and the value of information
Guided IS-MCTS fits this game well. No move exists purely to buy information:
- Terrain and tor sight are by-products of marches.
- Kindling has direct scoring value: it writes verses that sampled future ballads will reward, and search sees this.
- Kindling's scouting value shows up within a few plies as avoided or won clashes and toppled cairns.
- Sing decisions are computed exactly inside each sampled world, from the public history plus the sampled enemy strengths.

What search cannot credit is pure scouting value, such as a tor watch taken for its own sake. That is a small share, about 10% of skill. Concealment (staying out of blazes) has mechanical effects that search does see, such as fewer enemy verses and surviving cairns. Skill in signalling or bluffing is about 5%. No better reference player should be needed.

## Creativity: competing plans and the strategy book
**Viable plans.**
1. **Chronicler:** mass bands around one or two beacons, kindle repeatedly, and sing Bands and Kin ballads.
2. **Holdfast:** plant cairns on tors in areas whose beacons are burnt out or enemy-shy; score at the end and in Holdfast ballads.
3. **Reiver:** use remembered strengths and sightings to rout weak bands and topple witnessed cairns. This denies both verses and territory.
4. **Dousing:** kindle beacons near enemy concentrations early to exhaust their fuel while enemy verses are still thin. This shuts the enemy out of future verses there.

**Typical open positions.** For example, a Might ballad worth 3 is open with its window ending in 6 nights, and you lead 7–5.
- Singing now is one option.
- Kindling E5 to extend the lead while guarding two cairns is another.
- Marching your strength-5 band to topple a cairn last seen 20 nights ago is a third.

These three moves are about equal in value and pursue different plans. Meanwhile, building inside a burning blaze is clearly bad.

**Book principles, each with a case where it is wrong.**
1. *Sing as soon as you lead a closing window.* Wrong when a second, larger open ballad would be lost by spending the tempo.
2. *Never kindle when outnumbered in the blaze.* Wrong when the open ballads count only cairns, or only bog, where you lead.
3. *Build cairns on tors.* Wrong when that tor lies inside a fuelled beacon's blaze near enemy bands.
4. *Avoid clashes with unknown enemy bands.* Wrong when all of the enemy's strong bands have been seen routed home.
5. *Keep fuel burning in your strong area.* Wrong late in the game, when leaving a beacon unlit denies the opponent's Holdfast verses.

## Learning: skill curve and records
**First-time mistakes.** New players:
- sing ballads they are losing (−3 each);
- build in lit areas and lose the cairns;
- walk into bogs;
- attack strength-5 bands;
- kindle with lone bands and get routed;
- let ballads lapse.

Together these cost about 15–25 points at load 0.

**Lessons from 3–10 games.** These transfer across deals because the rules, beacon geometry and strength multiset are constant:
- keep a running verse ledger;
- guard or hide cairns;
- prefer tors for the defence bonus;
- time kindling to open windows;
- count which enemy strengths remain unrevealed.

**Load-0 record.** A record of one load-0 game is about 110 public and private lines, about 4.5–5k tokens. In it you can see mis-sings (with both tallies printed), toppled cairns and routs.

**Scripted opponent habits.**
- **(a) Always kindles the beacon nearest its largest group.** Its kindle lines cluster in the record. Exploit it by staying dark there and collecting its exposed bands, worth about +6 points.
- **(b) Always builds its first cairns on the first tor it finds, and never returns to guard.** Its cairn verses repeat on the same cells. Topple them late for about +6 points.

## Tracks served
- **Memory: 4.** Arbitrary multi-attribute ballads over a raw verse list with late re-interpretation; the load-1 bit count is honestly about 12k.
- **Creativity: 4.** Four plans (chronicle, hold, reive, douse) stay live late, and the sing/kindle/march trade-offs are close.
- **Learning: 4.** There are clear transferable lessons, and habits are visible in records.

## Seat balance
The first player alternates each night, so each player gets a double turn at every other night boundary, symmetrically. Ballads are drawn before the night's first turn. Ling has the last turn at N even, and Moss moves first overall. Komi K starts at 1 and is tuned in self-play toward 45–55%.

## Why simple play loses
A greedy player with a correct posterior:
- builds cairns every turn for immediate points, in exposed spots where they get toppled;
- sings the moment it leads, wasting tempo on small ballads;
- never kindles, since kindling has no immediate points, and so writes no verses and scouts nothing;
- walks into enemy strength.

A random player mis-sings and bogs down. "First legal move" marches band 1 in circles. Each should score 35% or less.

## Closest existing games and how this differs
**Published games.**
- *Stratego*: hidden strengths revealed in clashes. But here positions are hidden too, nothing is captured, there is no flag, and combat is a minor tool.
- *Kriegspiel* and *Fog of War* computer games: hidden positions. But here scouting is player-lit and writes the scoring record.
- *Scotland Yard*: a single hidden mover with periodic reveals. Here there are many units on both sides and no chase.

**Games designed for this benchmark.**
- *Hagmoss* also has hidden moor gangs and caches. It has no fires, scores no chronicle, and its inference works from anonymous footprints, whereas here it works from id-named witnesses.
- *Crossways Almanac* and *Stewards' Reel* use chance predicates over old traffic. Those records are public pilgrim or heat records; here the record exists only where players chose to light, the units are hidden, and the game is territorial war.
- *Firn Line*, *Glacier March* and *Umbra Vintage* have hidden terrain surveys. Here terrain is secondary.
- *Wrecklight Watch* and *Lamplight Ledger* involve lights, but on face-down tiles and beams, not re-closing fog over moving units.

## Determinization sampler
For player P, sample in this order:
1. **Terrain** of cells P has not seen: shuffle the remaining counts uniformly. This is exact.
2. **Enemy strengths:** a uniform permutation of the unrevealed multiset. This is exact.
3. **Enemy band positions:** forward-filtered and factorised.
   - Public lines identify which enemy band acted on its kindle, topple and clash turns, and that no band marched on sing turns. Its other turns are "unseen" and could be any band's march or build.
   - For each band, maintain a filter over states (cell, number of unseen moves used, capped at 20) from its last hard sighting. Each unseen turn either keeps the state or moves it up to 2 steps; negative evidence zeroes states.
   - To sample, draw the move-count vector sequentially with the constraint that the total does not exceed the number of unseen turns (using a convolution of the per-band count distributions). Then backward-sample the cells.
   - Reject locally on bog-path violations against the sampled terrain, or on stacking.
4. **Enemy cairns:** the number on the map is known from the supply. Seen cairns that have not been toppled are fixed. The rest go uniformly on cells where some band filter has support and that were not later seen empty.
5. **Future ballads:** sampled from the generator.

**Cost.** The filter update is incremental, about 2 ms per decision with numpy. Each sample takes about 0.5–1 ms.

**Forgetful variants.** These run the same filters from the retained lines only.
- Forgotten fires are still countable, because fuel spent per beacon is visible.
- Their witnesses are re-sampled from a density prior: each band or cairn sits uniformly on consistent cells, and entities inside the 13 cells become verses.
- The sampler also draws forgotten tallies for ballads and unknown strengths and terrain.

## Size estimate
- **Decisions:** about 118 / 390 / 780 / 1,560 at loads 0–3.
- **Branching:** the first decision has at most 12 options (up to 9 bands plus 3 sings); the order decision has at most 18 (16 march paths plus build and kindle).
- **Action ids:** 30.
- **Chance nodes:** at most 30 outcomes each.
- **Events per decision:** about 1.5 lines.
- **Playout:** about 25 ms at load 1 and about 6 ms at load 0. Tallies are kept as indexed verse lists.
- **Bound:** the game ends after exactly N nights.

## Risks
1. **The load-1 bit count** (about 12 kbit) is below target. A dense Bands/Cairns block table may capture more than estimated, if Might, Kin and Holdfast draws are too rare. Weight the subject draw toward them.
2. **Tempo trade-offs.** The Chronicler plan may dominate if kindling is too cheap, or Holdfast may dominate if cairn points are too high. Tune F, cairn values and ballad values.
3. **Sampler fidelity.** The factorised position sampler ignores some joint constraints, so search may slightly over-value attacks.

## Mechanics tags
fog of war; re-closing reveals; hidden terrain; hidden unit strengths; player-lit scouting; chronicle scoring; combinatorial late predicates; territory via cairns; finite fuel; forward-filtered determinization
