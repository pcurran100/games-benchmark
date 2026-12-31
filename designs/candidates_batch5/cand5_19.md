# Plumbline Chapter

## Pitch (2 sentences)
Two master masons and a random journeyman raise a row of stepped cathedral bays. Every stone has five hidden faces, and the faces are glimpsed only once, partially, when the stone is staged or laid. Much later the Surveyor names an old stone only by the turn it was laid and tests its seat. A failure cracks the weakest stone of that triangle and brings down everything built on it.

## Components
- **Bays**: `B` stepped walls of base width `W`. Course `r` has `W−r+1` slots, and slot (r,s) rests on (r−1,s) and (r−1,s+1).
- **Stones**: each stone has five faces (Bed, Joint, Face, Grain, Frost). Each face is valued 0–3, uniform and independent, created by chance.
- **Staging yard**: one staged stone per bay, which shows one chalked face.
- **Other items**: a Surveyor's notice board (one pending test), requisition chits, and a turn counter.

## Rules
**Setup.** Chance lays every course-1 (foundation) stone and announces one random chalked face of each, one line per stone. Each bay stages a stone, and its chalk (a random face and its value) is announced. P1 plays odd turns and P2 plays even turns, t = 1..T. Each player holds C chits.

**Open slot.** An open slot is an empty slot whose supports are both present. Course-1 slots have no supports. A bay is open if it has an open slot.

**Player turn.**
1. *Decision 1.* Either take the staged stone of an open bay, or Requisition.
2. *Take.* Chance picks 2 of the stone's 4 unchalked faces. The taker privately learns their values; the face names are public.
3. *Decision 2.* Either Lay the stone in an open slot of that bay, or Brace it (only if a test is pending).
   - **Lay.** Seating is announced: the stone's Bed is heavier, equal or lighter than the Joint of each support.
   - **Brace.** The stone stands face-down against the pending test.
4. The bay restages a new stone, and its chalk is announced.
5. *Requisition* (legal only if no test is pending, t is not a multiple of 7, and you hold a chit). Spend a chit and choose a bay, then a course, then a slot of a standing stone in course ≥2, then a test kind. The test resolves at the end of the opponent's next turn.

**After every player turn.**
- *Journeyman.* Chance picks an open bay and an open slot uniformly. The journeyman lays that bay's staged stone there, seating is announced, and the bay restages.
- *Sounding.* Chance picks a standing stone (uniform) and a face. The value is announced.

**Warrants.** After each turn t = 7k with t ≥ 7k₀:
- Chance picks a uniformly random standing stone in course ≥2 that was laid at least `A` turns ago, and a kind uniformly at random.
- The notice names the stone only by its lay turn and layer ("the mason's / journeyman's stone of turn 37"), plus the kind.
- The test resolves at the end of turn 7k+5.

**Tests.**
- *Kinds.* Seat sums the Bed of X plus the Joints of X's two supports. Face, Grain and Frost each sum that face over X and its two supports.
- *Sum.* Each brace adds its value in the tested face (Bed for Seat).
- *Load.* L = 3 + min(4, ⌊h/3⌋), where h is the number of standing stones resting directly or indirectly on X.
- *Announcement.* The sum, L, each brace value, and HOLDS or FAILS.
- *On failure.*
  - The lowest contribution among the three stones cracks. Ties go to the earliest-laid stone; foundations count as turn 0, then lower slot.
  - The cracked stone and every stone resting on it, directly or indirectly, fall.
  - All five faces of every fallen stone are announced (rubble).
  - The cracked stone's layer pays a liability of 2 + (number of stones that fell on it).
  - Journeyman and foundation cracks cost no one.
- Braces are discarded after the test.

**Scoring (after turn T, or as soon as no bay is open).**
- Each standing stone a player laid scores course − 1 for that player.
- A top-slot capstone scores +3.
- Liabilities are subtracted.
- P2 receives komi (below). The higher score wins. If scores tie, fewer cracks wins; if still tied, the game is a draw.

**Position shows:** slot occupancy, the staged stones' chalk, the notice (named lay turn or cell, kind, brace count), chits and t.

**Position does NOT show** (chalk is washed off at laying and mason's marks are on the bed):
- owners and lay turns;
- any face of any laid stone, including your own reads;
- seating results, soundings and test sums;
- rubble, liabilities and scores.

## Load parameter

| load | B | W | T | A (warrant age) | k₀ | C |
|---|---|---|---|---|---|---|
| 0 | 4 | 7 | 61 | 10 | 2 | 1 |
| 1 | 10 | 8 | 173 | 40 | 6 | 2 |
| 2 | 12 | 10 | 348 | 80 | 12 | 4 |
| 3 | 16 | 12 | 698 | 160 | 23 | 8 |

Higher load means more bays and taller bays (cones of up to 66 stones whose bottom stones stay relevant for the whole game), older warrant targets, and more chits. The rules are unchanged.

**Per turn (log lines, real-tokenizer estimates):**

| Line | Tokens |
|---|---|
| take | ~17 |
| read names | ~12 (+ private values ~10) |
| lay | ~18 |
| seating | ~24 |
| restage | ~13 |
| journeyman lay | ~22 |
| journeyman seating | ~22 |
| restage | ~13 |
| sounding | ~16 |
| tests amortised (warrant 25, braces, result 25, crack 15, rubble ~20 per fallen stone, one test per ~7 turns, about half fail with ~5 stones) | ~25 |
| **Total** | **≈ 185 tokens/turn** |

Decisions per turn: lay = 2, brace = 2, requisition = 5, average ≈ 2.05. That gives about 90 tokens per decision.

**Totals:**

| load | decisions | tokens | approx. |
|---|---|---|---|
| 0 | 61×2.05 ≈ 125 | 61×170 + 400 setup | ≈ 11k |
| 1 | 173×2.05 ≈ 355 | 173×185 + 1,200 setup | ≈ 33k |
| 2 | 348×2.05 ≈ 715 | 348×185 + 1,800 | ≈ 66k |
| 3 | 698×2.05 ≈ 1,430 | 698×186 + 2,900 | ≈ 133k |

## Hidden information and chance
- **Each player's private information** is the two read faces of every stone they took, about 80 stones at load 1. The opponent learns these only through:
  - seating relations,
  - soundings (each stone is sounded about 0.6 times per game, each time on a random face),
  - test sums,
  - rubble.
- **Never observed by anyone until tested or felled:** the faces of foundation and journeyman stones beyond their chalk.
- **What chance decides:** stone values, which faces are read, journeyman placement, soundings, and warrant targets and kinds.
- Values are symmetric between players. Who wins depends on building over what you know, bracing correctly, and aiming requisitions.

## Why it is strategically deep
- **Tall over trusted.** You score high courses by building cones over stones whose seats you have verified, using your own reads, foundation chalk, soundings and sums.
- **Opportunist.** You lay high on cones the opponent has made safe. This gains points, but you inherit their unknown risk, and your seating leaks your Bed.
- **Trapper.** You place a stone you know is weak where the opponent will build on it. Liability grows with what falls, so a trap only pays if their stones dominate the cone and a test is likely. That depends on load and warrant age.
- **Inspector.** You requisition triangles you can prove are weak where the opponent owns most of the stones above. The cost is a tempo and a chit, and the opponent gets one turn to brace.
- **Bracing economy.** A brace costs a whole lay. Whether to brace depends on:
  - which cell the named turn refers to;
  - whose stones sit above it, and how many;
  - the posterior of the triangle's sum against L.
- **Staging competition.** Taking a strong-chalk stone denies it to the opponent and to the journeyman.
- **Load timing.** Adding stones raises L under everything below, so a lay can turn an opponent's safe triangle into a failing one before a warrant falls due.

## What a player must remember

| Fact | Appears | Used | Cost of forgetting |
|---|---|---|---|
| Lay turn → cell and layer (owner = turn parity) | at lay | warrant naming (≥40 turns, ≥7k tokens later, often 100+ turns); tie-breaks; liability forecasts | cannot locate the tested triangle; braces blind; misjudges whose stones fall |
| Own two reads per stone | at take | every test, requisition or cone decision touching that stone, often 50–150 turns later | your private edge vanishes; you build on your own weak stones |
| Chalk of every stone (foundations at setup) | once | tests on that stone, possibly the whole game | ~25% of known faces |
| Seating relations | at lay | Seat tests; combine with later rubble or soundings into bounds | loses chain constraints |
| Soundings | random | tests up to the end | lost evidence |
| Test sums, crack identity | at test | pin co-members when one is revealed later | lost joint constraints |
| Rubble faces | at fall | turn neighbours' seating and sums into exact bounds | lost re-interpretation |

**Re-observation caps:**
- Chalk and reads are shown once per stone.
- Seating is shown only when something is laid on that stone.
- Soundings are uniform, at about 0.12 per face per game.
- A full reveal happens only when the stone is destroyed.
- The position shows none of these.

## Late-reference mechanism
- Warrants draw a uniformly random standing stone laid ≥A turns earlier (≥40 turns at load 1, more than the 8k-token window) and a uniformly random kind.
- The stone is named by its lay turn only. The decision-relevant raw data are therefore its lay line plus the chalk, reads, seatings and soundings of its two supports, all logged long before.
- When any of these lines was written, every standing stone and every face had a comparable chance of being called.
- A note writer cannot know which turn, which face, or which supports will matter, so it must keep everything or guess.
- Requisitions add opponent-chosen references aimed at exactly the facts the rival remembers best.

## Sufficient statistic and the 1,000-token note
**Load 1 store** (about 240 standing laid stones, 80 foundations, ~23 tests):
- per laid stone: lay turn, chalk face and value, own reads (about half the stones), ~0.6 soundings, two seating relations;
- per test: sum records and crack facts.

**Size of the store:**
- *Readable* (`B3 c3s2 t37 ch:G2 rd:B1,Fr3 st:>= snd:F0`, about 20 tokens): 240×20 + 80×8 + 23×15 ≈ **5,800 tokens**.
- *Information-theoretic* (lay turn ~5 bits given precedence, chalk 4.3, seating 3.2, reads ~4 on average, soundings ~2.6): about 4,500 bits. At a reliably decodable 2–3 bits per token, the densest usable note is about **1,500–2,300 tokens**.

**Load 2/3:** about 11k / 23k readable, and 3.5k / 7k dense.

**Honest characterisation:** this is an append-only fact store plus relational constraints. It is incrementally maintainable, so it is not non-incremental. It defeats a 1,000-token note by volume and by uniform late reference.
- It cannot be shrunk to per-stone marginals. Seating chains and sums link stones, and later rubble or soundings re-interpret them. A marginal table cannot absorb those updates correctly.
- A per-cell "P(fail)" digit is also useless, because L changes as building continues.

**Best 1,000-token note at load 1:**
- the turn→cell map (~450 tokens; owners come free by parity);
- own reads for stones in the lower three courses (~300 tokens);
- foundation chalk and pending sums (~250 tokens).

It drops chalk, soundings and seating for most stones, and all upper-course data. It therefore judges roughly 60% of warrant triangles and most requisition targets on priors, and it builds cones partly blind.

**A printed "memory aids" table** would be this same store, the full ~5,800 tokens. Nothing smaller replaces it.

**Expected cost:** about 4–8 points per game from misjudged braces, missed requisitions and collapsed cones, against typical margins of about 10. That is a 0.62–0.68 win rate for the full-memory player.

## Memory value under a uniform opponent model
All memory value comes from hard data:
- your own reads;
- chance outputs (chalk, soundings, sums, crack identity, rubble);
- deterministic seating relations;
- lay turns, which fix owners and tie-breaks.

The opponent's choices are never needed as evidence. Their reads enter only as unknown face values, constrained by public relations.

## Seat balance
| Source of imbalance | How it is neutralised |
|---|---|
| P1 picks staged stones first, and plays one extra turn when T is odd | komi to P2: 2.5 at odd T, 0.5 at even T, retuned at load 0 |
| Warrant windows favouring one player | the period is 7 (odd), so the 5-turn windows alternate which player gets 3 responses |
| Journeyman and sounding timing | they occur after every turn, symmetrically |
| Requisition timing | a requisition always gives the target exactly one reply |
| Last-turn laying edge | T = 7m+5, so the game ends on a test resolution and late lays are not free of risk |

## Why simple play loses
- **Greedy (maximise standing value).** It stacks high on unverified cones and never braces. Warrants on loaded low triangles (L = 6–7) fail about 70% of the time, felling its stones and charging it liability.
- **Random.** It wastes braces and chits and lays traps under itself.
- **First-legal.** It always takes bay 1's stone into the first slot. That concentrates exposure, ignores chalk, and lets the opponent requisition a single tall cone.
- **No points are banked.** Every point stays at risk until the end, so immediate value conflicts with foundation quality, tempo (braces) and information leaked through seating.

## Closest existing games and how this differs
- **Jenga / Villa Paletti.** Collapse of what rests on removed parts. Those games are physical dexterity games with no hidden quality, no scheduled tests and no liability.
- **Minesweeper.** Sums over neighbours. Here sums are sparse, mixed with comparisons, and arise from strategic building.
- **Pillars of the Earth / Cathedral.** These share only the theme and placement.
- **Tell Season.** Stacks with Seals claiming later layers. Here there are no claims; hidden face values decide test outcomes and cascades.
- **Firn Line.** Hidden grades revisited over rounds of network claiming. Here there is no claiming network; faces are glimpsed once, and tests are triggered by lay turn.
- **Spurious Hands.** The registry draws archived lots. That is the same late-reference idea, but here it applies to structural load paths with cascades rather than provenance.
- **Wreck Almanac.** Comparisons are only side constraints along seating chains here, with no permutation to deduce.
- **Other designs.** Not a forced-reveal game (reads are forced by chance, not chosen). No recycling queues, public contracts or bidding.

## Determinization sampler
**Variables:** the faces of standing, staged and braced stones. Fallen stones are fully known. Constraints come in three groups.

1. **Bed/Joint chains.**
   - For each bay and each course boundary r−1/r, the variables J(r−1,1), B(r,1), J(r−1,2), …, J(r−1,n) form a path.
   - Seating relations are pairwise factors along it.
   - Seat-test sums and crack inequalities are factors over three consecutive variables.
   - Fixed values enter as unaries.
   - The chain is sampled by forward filtering and backward sampling with pair states (16 states × 4 values).
2. **Face/Grain/Frost.**
   - Triangle-sum and crack factors form small components (≤7 variables at load 1).
   - Each component is enumerated once per update and sampled from its table.
3. **Everything else** is uniform over the allowed values. Future stones and chance are drawn during playouts.

**Cost:**
- Filtering is about 1,000 variables × 64 operations, done once per new observation (~5 ms with numpy).
- Each sample takes about 2 ms at load 1 and about 8 ms at load 3.

**Subset views.**
- Only factors from the retained lines are used.
- Forgotten lay turns are sampled as a random linear extension: forgotten turns are processed in ascending order, and each is assigned uniformly to a currently eligible stone whose supports are already placed. This approximation also gives owners by parity.
- Forgotten liabilities are counted as 0 (an approximation).
- The present-only view uses occupancy plus uniform faces.

## Size estimate
- **Decisions per game:** 125 / 355 / 715 / 1,430 at loads 0–3.
- **Branching:**
  - Decision 1: ≤ B+1 (17 at most).
  - Decision 2: ≤ W.
  - Requisition: bay ≤16, course ≤12, slot ≤12, kind 4.
- **Action ids:** take-bay 16, requisition 1, lay-cell 66, brace 1, req-bay 16, course 12, slot 12, kind 4, for a total of **128**.
- **Chance nodes:** each has ≤ 16 outcomes (bays, slots, faces, values 4, read-pair 6, warrant block/stone ≤ 25).
- **Events:** about 9 lines per turn.
- **Playout:** about 100 µs per turn in Python, so a load-1 game takes about 20 ms.

## Risks
1. **Luck in cascades.** Collapses caused by warrants could swamp skill. Tuning knobs:
   - the load formula,
   - liability size,
   - the possibility of braces.
2. **Dense-note compression.** A very dense, perfect note (~1,500 tokens needed) may keep enough at load 1 that the full-vs-note gap falls just under 0.60.
3. **Search horizon.** The consequences of cone choices arrive 40+ turns later, so search needs a survival-probability evaluation heuristic. Otherwise 1,000-vs-10 simulation strength gaps may shrink.

## Mechanics tags
hidden component quality, structural cascade, late random inspection by lay turn, constraint chains (comparisons and sums), journeyman chance placement, bracing tempo trade-off, liability scoring, load-scaled building
