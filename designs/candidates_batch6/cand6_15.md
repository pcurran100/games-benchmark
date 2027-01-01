# Type Locality

## Pitch
Two naturalists sweep the niches of a hidden island whose species residency persists across a match. They pin secret specimens and race to publish holotypes under the correct type locality. Each season the Society posts a randomly composed Call that recounts the whole public collecting record: every size, sex, condition, place and moment ever netted. The naturalist who remembers that record knows which Calls to chase, which to concede and when lodging a precious specimen flips the verdict.

## Components
- **Island.** A ring of N sites. Terrains run Reef, Marsh, Scrub, Peak clockwise. Each site has 3 niches (Canopy, Ground, Water), giving 3N habitats.
- **Species.** 16 species: 4 orders (Bird, Beetle, Shell, Fern) × 4 marks (Plain, Banded, Spotted, Ringed).
- **Specimens.** Each specimen is a species plus size (S/M/L), sex (m/f) and condition (fine/worn/torn). That gives 288 types.
- **Habitats.** Each habitat has a face-down specimen stack.
- **Players.** Two pawns, two drawers (capacity D), score track.
- **Boards.** A holotype board of 16 species × 4 terrains, Disturbed markers, and a Call card slot.

## Rules
**Setup.** When a match starts, each habitat is secretly given 3 common and 3 scarce species, all distinct. This residency stays fixed for every game of the match. Before each later game, one announced site is re-dealt. At game start, each habitat's stack is dealt as follows:
- each card's species is chosen with weight 3 per common species and 1 per scarce species;
- size, sex and condition are uniform.

Pawns start at site 1 and site 1+⌊N/2⌋. Drawers are empty. P2 starts with 1 point (komi).

**Calendar.** The game has G seasons of S rounds each, alternating Wet and Dry (Wet first). In every round each player takes one turn. P1 moves first in odd seasons and P2 in even seasons.

**Turn.** Choose one action.
1. **Sweep.**
   - Step your pawn 0 or ±1 sites, then name a niche there.
   - Illegal: a Water niche in a Dry season, or a Disturbed habitat (already swept this season).
   - Reveal the top H cards publicly (the haul), then mark the habitat Disturbed.
   - Look privately at the new top card (your glimpse).
   - If your drawer has space, you may pin one haul specimen. The public log says only "pins one". All other haul cards are released and leave play.
2. **Trek.** Move 2 or 3 steps either way.
3. **Publish.**
   - Choose a fine or worn specimen from your drawer, then declare a site. The specimen is revealed with its verdict and leaves your drawer.
   - Correct (it was swept at that site): if its species × that site's terrain has no holotype yet, it becomes the holotype and scores 1 + size (S1, M2, L3), minus 1 if worn. Otherwise it scores 1.
   - Wrong site: score −1.

**Sessions.** After the last round of each season:
1. **Judge the open Call.**
   - The leader lodges first (on a tie, the player who moved first this season), then the other. To lodge, a player may place one drawer specimen that matches the Call, or pass.
   - A player's records are all specimens revealed in that player's own hauls this game, whether pinned or released.
   - Tally = matching records + 3 per lodged specimen. Both tallies are announced. The higher tally scores 5; a tie scores nothing.
   - Lodged specimens are revealed and discarded.
2. **Post a new Call** (skip after the last season). Draw one clause from each column:
   - *Specimen:* an order, mark, species, size or sex (29 options).
   - *Qualifier:* a condition, a size, a sex, "pinned", "released" or "none" (11).
   - *Place:* a terrain, a niche, a named site or "anywhere" (N+8).
   - *Time:* any named past season, "the coming season", "Wet seasons", "Dry seasons", "before the first holotype of its order", "after it", "while the rival's pawn stood within one site", "in a round the rival published".
   - All clauses are evaluated at judging.
3. Clear Disturbed markers.

**End.** After the final Session, each species of which you hold at least 3 drawer specimens, including both sexes, scores 6. Highest score wins. Ties go to more holotypes; if still tied, the game is a draw.

**Observations.** Every action and result is one public line, except two private lines: your glimpses, and your pin's identity and provenance ("You pin Ringed Bird Lf fine from Cove Canopy").

**The current position shows:** sites, pawns, season and round, Disturbed markers, scores, the holotype board (species × terrain only), the open Call, your drawer's specimens, and the rival's drawer count.

**It does not show:** any past haul, glimpse, tally or publication, where or when your drawer specimens were swept, past pawn positions, or the rival's pins.

## Load parameter
| load | N | seasons × rounds | H | D | decisions | history tokens |
|---|---|---|---|---|---|---|
| 0 | 5 | 6×5 = 30 | 8 | 6 | ~125 | ~5k |
| 1 | 8 | 24×6 = 144 | 12 | 8 | ~510 | ~32k |
| 2 | 10 | 48×6 = 288 | 12 | 10 | ~1,010 | ~63k |
| 3 | 12 | 92×6 = 552 | 12 | 10 | ~1,950 | ~121k |

**Load 1 arithmetic.**
- 288 turns: about 245 sweeps (85%) and 43 treks or publishes.
- Decisions: 288 actions + ~140 pins (only when there is space) + ~35 site declarations + 48 lodges ≈ 510.
- Tokens per sweep turn: action line ~14 + haul 12 × 7 + 4 = 88 + pin line ~10 ≈ 112. Tokens per other turn: ~25. So 245 × 112 + 43 × 25 ≈ 28.5k.
- Sessions: 24 × ~95 ≈ 2.3k. Own glimpses: ~122 × 10 ≈ 1.2k. Total ≈ 32k, or ~63 tokens per decision.

**Scaling.** Each load doubles the seasons (so the Time clause space grows) and adds sites, so both the record and the Call space grow.

**Chance share.** In-play chance lines (Call draws) are ~2% of tokens. Haul and glimpse content is ~71% of tokens. That content is the world dealt at setup, revealed by which habitat a player chose, when and where. I count it as consequences of actions. If the benchmark classes card reveals as chance, this exceeds the 50% cap (see Risks).

## Hidden information and chance
- **Hidden from both players:** the residency of each habitat (6 ranked species) and the stack contents. Every haul constrains residency and, through the "before the first holotype" clauses, the meaning of older records.
- **Private to each player:** their live glimpses and which haul card they pinned, with its provenance.
- **Chance sources:** the setup deal (what players can learn) and Call draws (which past facts become valuable).
- **Why chance rarely decides the winner:** both players draw on the same habitats, about 24 Calls even out, and lodging plus chasing turn Call luck into skill.

## Why it is strategically deep
- **Tempo:** a sweep grows your record and gives a pin; a publish scores now but spends a turn and a specimen.
- **Specimen allocation:** a pinned specimen can be a holotype now, part of a series at the end, or a +3 lodge that swings a Call. It can only be one.
- **Denial:** a sweep Disturbs the habitat, blocking the rival for the rest of the season. The first mover in a season picks first, and the season order alternates.
- **Calls:** an open Call with "the coming season" or holotype-relative clauses can be chased by sweeping matching habitats. Publishing a holotype rewrites "before/after" clauses for every older record.
- **Reading the rival:** what they may hold is a hard candidate set (one card from each pinning haul). That tells you which holotypes are contested and which Calls they can lodge into.

## What a player must remember
| Fact | Appears | Used | Forgetting costs |
|---|---|---|---|
| Every haul's cards, with habitat, season, round and sweeper | each sweep | any later Call; often 5k–30k tokens later | wrong tallies → wrong chase or concede decisions and wasted or missing lodges |
| Pawn positions and publication rounds | each turn | relational Time clauses | the same |
| Provenance of your pins | pin line | publishing, often 10k+ tokens later | −1 and a lost specimen |
| Rival pin hauls | pin lines | holotype races and predicting rival lodges | publishing too late, or racing needlessly |
| Glimpses | sweep | when you next sweep that habitat (a later season) | missing known rare or large cards |
| Residency (from hauls) | cumulative | where to sweep | slow collecting |

**Memory informs four different decisions:**
1. where to sweep (chasing Calls, residency, glimpses);
2. what to pin (series, lodge value, races);
3. whether and what to lodge;
4. which site to declare.

**Re-observation is capped.** A released card never returns. Each habitat can be swept at most once per season. The position shows no record, no tallies and no provenance.

## Questions drawn at use time
A Call is a conjunction of four clauses drawn at posting time. At load 1 the space is 29 × 11 × 16 × ~31 ≈ 158,000 predicates; at load 3 it is ~630,000. Three features defeat a precomputed answer table:
- **Joint attributes.** Tallies need joint counts over the sweeper and 7 attributes, which is essentially the raw record.
- **Later-written state.** The "before/after the first holotype of its order" clauses depend on publications made after the record, so an old card's relevance can change.
- **Relational clauses.** "Rival within one site" and "round the rival published" tie each record to the other player's trajectory.

Pre-answering would need ~316k tallies that change over time. A per-card verdict table cannot exist, because the predicate is not known when the card is seen.

## Non-derivable record and the 1,000-token note
**Load 1 count:**
- **Hauls:** about 245. Each card carries species given residency ~2.4 bits, size 1.6, sex 1 and condition 1.6, so 6.6 bits. Twelve cards give ~79 bits, minus ~27 because order within the haul does not matter, plus ~3 bits of habitat/time context ≈ 54 bits per haul, or **13.2 kbit** in total.
- **Trajectory:** 288 turns × 1.5 bits ≈ 0.4k.
- **Publications with round and verdict:** ~40 × 14 ≈ 0.55k.
- **Tallies:** 0.2k. **Live glimpses:** 0.15k. **Pin provenance:** 0.05k.
- **Subtract:** drawer traits visible in the position (~0.05k). Residency adds nothing, because it is a function of the record.
- **Total ≈ 14.5 kbit**, at the low edge of the target. Load 2 is ≈ 29k and load 3 ≈ 56k.

This is an append-only list of about 2,900 cards with 7 attributes each, not a current-state table.

**Best ~1,000-token note (≈6–8 kbit).** Per player, a histogram over species × terrain × Wet/Dry (≈1 kbit), per-species marginals of size, sex and condition, holotype rounds, rival pin candidates restricted to unclaimed slots, pin provenance and glimpses.
- **What it drops:** joints of size, sex and condition with place and season, niche and site detail, exact season, and positions.
- **What that costs:** about 85% of Calls touch a dropped joint. Estimating them by assuming independence gives tally errors of σ ≈ 2–3. About 35% of Calls are decided within 3, so the note chases or concedes wrongly and mis-lodges. Expected loss is ~15–20 points per game out of ~250 scored. Expected full-memory win rate vs the note is ~0.65.

## Memory value under a uniform opponent model
Almost all of the memory value comes from public hard facts: haul contents, pawn positions, publication verdicts and announced tallies. The only choice-based hidden items are the rival's pins. Their candidate sets are hard (the 12 cards of that haul), and reveals plus "pinned/released" tallies add count constraints. Treating the rival's choices as uniform loses little.

## Reference player and the value of information
Information arrives only as a by-product of sweeps, which also add records, pins and denial. Guided IS-MCTS sees the value directly in one game:
- tallies decide 5-point Calls within a season;
- glimpses show up as the next haul's first card;
- knowledge of rival candidates shows up as holotype races won or lost.

There are no paid enquiries. Concealment is minor: pins are hidden but fully constrained by the haul, at most about 5% of skill. No better reference player is needed.

## Creativity: competing plans and the strategy book
**Plans:**
- **Cartographer:** range widely and publish many holotypes.
- **Cabinet:** stay near two sites and build series.
- **Registrar:** sweep diversely to cover many possible Calls and hoard lodge fodder.
- **Warden:** disturb the rival's habitats and take the holotypes they are racing for.

**Typical open positions:**
- Sweep the habitat where you glimpsed a Large fine unclaimed species, or the niche that wins the open Call.
- Publish a worn M holotype now, or keep it as the third card of a series.

**Book principles, each with a situation where it is wrong:**
1. "Publish an unclaimed holotype at once." Wrong when none of the rival's pinning hauls contained that species.
2. "Chase the open Call." Wrong when your memory shows you trail by 7 and the Time clause is frozen.
3. "Lodge only to flip a result." Wrong when the specimen is torn and has no series value; insure.
4. "Never pin torn specimens." Wrong for series and for lodge fodder.
5. "Disturb first, collect later." Wrong when the first mover next season can take the habitat anyway.

## Learning: skill curve and records
**First-timer errors:**
- declaring wrong sites (−1 and a lost specimen);
- pinning the largest card instead of the one that gives the most future value;
- lodging blindly;
- forgetting that Water niches cannot be swept in Dry seasons;
- ignoring Disturbed denial.

Together these cost ~30 points.

**Lessons from 3–10 games:**
- value scarce species over common ones;
- value being first mover in a season;
- know when Calls are decided;
- value series over small holotypes.

These transfer to any deal. Within a match, residency persists (one site re-dealt per game), so carried records tell you where each species lives from turn 1.

**Record size.** A load-0 record is ~4.9k tokens: 51 sweeps × ~74, plus pins, 6 sessions and publications.

**Fixed opponent habits a scripted opponent could have:**
- **Magpie** pins the largest fine unclaimed card and publishes it next turn. Records show pin → publish pairs. Exploit: never race it; take Calls and series instead (~+15 points).
- **Homebody** never leaves within one site of its start and never lodges. Exploit: concede Calls on its home terrain, lodge minimally, and disturb its habitats early each season (~+20 points).

## Tracks served
- **Memory 4/5.** A huge, joint raw record queried by fresh conjunctions. The risk is the reveal-share classification.
- **Creativity 4/5.** Four plans, with specimen allocation conflicts throughout.
- **Learning 4/5.** Persistent residency, transferable lessons and visible habits.

## Seat balance
- The season order alternates, so the first pick of habitats alternates.
- The leader lodges first, so the trailing player sees that lodge.
- G is even, so last-mover status balances.
- Komi is 1 to P2, to be tuned to 0–2 so P1 wins 40–60% in strong self-play.
- Draws need equal scores and equal holotypes, which should be rare.

## Why simple play loses
- **Greedy with a correct posterior:**
  - publishes every pin at once (small holotypes, no series);
  - never sweeps for Calls, which only pay at Sessions;
  - lodges whenever the specimen matches.

  It forfeits most of ~120 Call points and all series. Expected ≤30% against search.
- **Random play** declares wrong sites.
- **First-legal** play repeats one niche and is blocked by Disturbed markers.

## Closest existing games and how this differs
**Published games:**
- **Fauna:** betting on animal ranges. Here there is no betting, ranges are learned by sweeping, and scoring comes from records.
- **Wingspan / Darwin's Journey:** collection engines with open information. Here the world is hidden and persistent, with a record-recount Call.

**Benchmark designs:**
- **Brackwater Almanac:** closest in family. There, nets draw landings. Here there are holotype races on a species × terrain board, type-locality declarations, hidden pins, Disturbed denial, and combinatorial recounts of the whole record with lodging.
- **Wickmark Muster, Scionwood Fair and Stewards' Reel:** they re-score one old round or season. Here every Call recounts the entire record under a fresh four-clause conjunction, partly chaseable and partly rewritten by later holotypes.

## Determinization sampler
For one player's view:
1. **Residency per habitat.** The species observed there (≤6) fix the set. Enumerate the ≤64 ways to split them into common and scarce. Weight each split by 3^(common counts); total weight is constant, so no normalising is needed. Fill unobserved slots uniformly. Cost ~1 ms for 24 habitats.
2. **Top cards.** Use your live glimpses where valid; otherwise draw from sampled residency.
3. **Rival pins.** Match revealed cards (publications and lodges) to pin events; this is usually unique given 288 types. Pick the remaining pins uniformly from their hauls. Resample only the pins involved in violated "pinned/released" tallies.
4. **Future cards.** Draw independently as play proceeds.

Total cost ≈ 2–4 ms per sample.

**From a subset of the history.** All chance is explicit and replayable.
- Forgotten hauls are re-drawn from sampled residency, forcing your own drawer cards into some own haul.
- For "last 8k tokens", the window is exact and everything earlier is prior.
- For a summary, its histogram counts become quotas filled haul by haul.

## Size estimate
- **Decisions:** 125 / 510 / 1,010 / 1,950.
- **Branching:** 2–13.
- **Action ids ≈ 59:** 9 sweep, 4 trek, 10 publish-slot, 12 declare, 13 pin, 11 lodge.
- **Chance nodes:** species ≤6 outcomes, traits 18, Call clauses ≤30.
- **Events:** about 2 lines per decision.
- **Playout:** load 1 is ~3k card draws plus 510 decisions ≈ 20–30 ms; load 0 ≈ 4 ms.

## Risks
1. **Chance share.** If card reveals count as chance, the log is ~73% chance. Reducing H lowers this but also lowers bits and tokens per decision. The design depends on treating reveals of the setup world as consequences of actions.
2. **Call luck or a quiz feel.** If tallies are rarely close, lodging rarely matters and Calls become luck. Tune the +3 lodge value and the clause mix by measuring how often tallies are close.
3. **Data-heavy logs.** Language-model players may drown in 12-card hauls, and pin choices may become obvious. The share of open positions needs measuring.

## Mechanics tags
persistent hidden world; residency inference; public multi-attribute hauls; hidden pinning; holotype race; type-locality declaration; area denial; combinatorial record Calls; lodging; set collection; match-persistent learning
