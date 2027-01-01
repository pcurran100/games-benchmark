# Heft & Vane

## Pitch (2 sentences)
Two shepherds work a shared fell of twelve sheep whose earmarks are secret. They herd mixed groups with their dogs while a public Year card sets the wind, the weather deck and therefore which plan pays, and only sheep standing in a fold on shearing day score for their owner.

## Components
- **Fell:** a 4×4 grid, files a–d and ranks 1–4, with rank 4 to the north. The terrain is fixed and symmetric under a 180° turn.
  - Folds: a1, d4
  - Crags: b4, c1
  - Bogs: b2, c3
  - Meadows: b3, c2
  - Pastures: all other squares
- **Grass markers** (0–3) and **condition markers** (0–4).
- **12 sheep tokens**, numbered and identical in colour.
- **2 dogs**, one per player.
- **6 wall pieces** per player (at most 3 may be built).
- **Earmark cards** numbered 1–12.
- **6 Year cards.** Each sets a wind and a 14-card weather deck.

| Year | Wind (sheep drift toward) | Gale | Rain | Sun | Snow | Calm |
|---|---|---|---|---|---|---|
| Westerly Wet | east | 4 | 5 | 1 | 1 | 3 |
| Northerly Hard | south | 4 | 2 | 1 | 4 | 3 |
| Easterly Drought | west | 3 | 1 | 5 | 1 | 4 |
| Southerly Squall | north | 7 | 3 | 0 | 2 | 2 |
| Still Year | none | 0 | 4 | 4 | 1 | 5 |
| Veering | east, then turns 90° clockwise after each Gale | 5 | 3 | 2 | 2 | 2 |

## Rules
**Setup.**
- Starting grass: Meadow 3, Pasture 2, Bog 1, Crag 1. Folds have no grass. Grass caps: Meadow 3, Pasture 2, Bog 3, Crag 1.
- Place sheep 1–12, one each, in this order: a4, c4, a3, b3, c3, d3, a2, b2, c2, d2, b1, d1. Every sheep starts at condition 2.
- Chance: each player is secretly dealt 4 earmarks, which are their sheep. The other 4 sheep are strays, unknown to both players.
- A's dog starts in a1 and B's dog in d4.
- Reveal a random Year card. Shuffle its weather deck and turn up 3 cards as the forecast.

**A day.** There are 14 days. A acts first on odd days and B on even days. Each player in turn takes two actions. Then:
1. Today's weather (the oldest forecast card) resolves.
2. Grazing.
3. Shearing (days 7 and 14 only).
4. Discard today's card. Turn up a new forecast card while the deck lasts.

**Actions.**
- **Run:** move your dog 1 or 2 orthogonal steps without reversing. Each time the dog enters a non-Fold pasture holding sheep, all of those sheep flee one step in that step's direction.
- **Handle:** choose a sheep in your dog's pasture, then do one of the following:
  - *Cut:* the dog and that sheep step together in a chosen direction.
  - *Mark:* only for a sheep not known to be owned. If it is a stray, it becomes yours. Otherwise it is revealed as the rival's. Either result is announced.
- **Wall:** build a wall on a side of your dog's pasture. You may build at most 3. A wall may not go on the board edge or on any side of a Fold.
- **Rest.**

**Blocking.** Nothing crosses a wall or the board edge. A dog cannot enter the other dog's pasture. A sheep that would flee or drift into a blocked step, or into a pasture holding a dog, stays where it is. A Cut is exempt from the dog rule, because the sheep's own escort enters with it.

**Weather.**
- **Calm:** nothing happens.
- **Rain:** every non-Fold pasture gains 1 grass. Each sheep on a Bog loses 1 condition.
- **Sun:** Bogs gain 2 grass. Meadows and Pastures lose 1 grass.
- **Gale:** all sheep not in a Fold and not on a Crag drift one step downwind at the same time.
- **Snow:** every pasture loses 1 grass. Each sheep loses 1 condition unless it is in a Fold, on a Crag, or has a wall on its pasture's upwind side.
- Grass never goes below 0 or above its cap. Condition stays within 0–4.

**Grazing.** For each non-Fold pasture with n ≥ 1 sheep and g grass:
- If n ≤ g, each sheep there gains 1 condition and the pasture loses 1 grass.
- If n > g, each sheep there loses 1 condition.

**Shearing.** Every sheep in a Fold is revealed. Its owner scores its condition, and its condition is then set to 0. Strays score nothing.

**End.** The game ends after shearing on day 14, and the higher score wins. On a tie, the player with more total condition on their own sheep outside the folds wins. If that is also tied, the game is a draw.

**Observation.** Each player sees the whole board, all grass and condition markers, walls, dogs, the forecast, the Year, the scores, all revealed earmarks, and their own earmarks.

## Hidden information and chance
- **Hidden:** ownership. Each player knows their own 4 sheep. Of the other 8 sheep, exactly 4 belong to the rival and 4 are strays.
- **How it is uncovered:**
  - Marks reveal one sheep at a time.
  - Shearing reveals every folded sheep.
  - Movement behaviour gives soft evidence: who cuts which sheep toward grass or folds.
- **Chance:** the earmark deal, the Year card, and the weather order.
- **How much chance decides:** the weather deck's composition is public and the next 3 cards are always visible. Chance therefore mostly decides how far ahead players can plan. Weather hits both flocks under the same rules, so skill in positioning decides who suffers.

## Why it is strategically deep
- **Every push helps or hurts unknown owners.** Herding a mixed group into a fold banks points for whoever owns those sheep. Cutting a single sheep is precise but slow, and it leaks which sheep are yours.
- **Timing tension at the halfway shearing.** Shearing on day 7 banks up to 4 points per sheep but resets them to 0. Whether they can regain condition by day 14 depends on the remaining deck.
- **Folds can be blocked or guarded.** A dog standing in a fold blocks drift and pushes into it, and keeps the rival dog out. Guarding costs your dog's mobility for days.
- **Grazing punishes crowding immediately.** Pushing a group into an over-full pasture starves everyone in it. This is a weapon against suspected rival sheep and a trap for the careless.
- **Walls are permanent funnels.** They shape gale drift and dog runs, and shelter sheep from snow. Whether they are worth an action depends entirely on the Year.

## Competing plans and room for creativity
1. **Double shear.** Fatten on the Meadows, fold at day 7, then regrow condition for day 14. This is strong in Wet, Still and Squall years.
2. **Late fold.** Keep sheep out and fattened until a single big shearing on day 14. Meanwhile spend actions marking strays and starving suspected rival sheep. This is strong in Hard and Drought years.
3. **Wind farming.** Wall the approaches so gales deliver sheep into the downwind fold with no dog actions. This works in Squall, Westerly and Veering years.
4. **Rustler.** Mark early to grow the flock to 5–6 sheep, accepting that some sheep go unfed.
5. **Warden.** Park the dog in a fold days ahead of shearing. Cut your sheep in and cut suspected rival sheep out.

**Typical open positions:**
- *Day 3, Westerly Wet:* walling the d3/c3 boundary (a funnel) and marking sheep 6 on d3 are about equally good, because both feed the late plan. A run that crowds b3 is clearly bad.
- *Day 6 with Snow on day 9 visible:* "fold now" and "leave sheep on the Crag b4 and fold on day 7" are close.

**Where a strong player deviates:** in Southerly Squall years the obvious move is to herd into d4, because gales feed it. A strong player instead guards d4 with their dog to *block* that drift whenever the sheep on d3 are more likely the rival's.

## What a strategy book would say
1. **"Never stand more sheep than grass."** Wrong when you deliberately crowd a group that marks show to be mostly the rival's. Also wrong the day before a forecast Gale disperses the group.
2. **"Shear twice in wet years, once in hard years."** Wrong in a Hard year whose last Snow is already on the forecast before day 9 while the Meadows are full: regrowth then works.
3. **"Herd unknowns into a fold only if you own half the group."** Wrong late in the game, once counting shows the remaining unknowns are mostly strays. Folding strays costs nothing.
4. **"Walls are wasted in Still years."** Wrong when one wall closes the b1–a1 lane and stops rival dog runs into your fold.
5. **"Guard the downwind fold in gale years."** Wrong when the rival can simply farm the upwind fold. Also wrong with 2+ Gales visible, because your dog's absence lets drift scatter your fattened sheep.
6. **"Mark strays early."** Wrong after day 7, because shearing has already revealed strays and marking them later is risk-free.
7. **"Shelter from Snow on the Crags."** Wrong for freshly shorn sheep. At condition 0 they cannot lose anything, so leave the Crags to unshorn sheep.

## Learnable structure and skill curve
**First-game mistakes and what they cost:**
- Herding big mixed groups into folds, which gifts the rival 4–8 points.
- Crowding a Meadow until everyone starves.
- Building walls in Still years.
- Forgetting that folded sheep stop gaining condition.
- Ignoring Sun scorch in Drought years.
- Leaving a fold unguarded on the last action before shearing.
- Letting Gales strip fattened sheep off the Meadows.

Typical first games lose by 8–15 points to a competent scripted player.

**What 3–10 games teach.** These are conditional rules keyed to the Year:
- Which fold the wind feeds.
- When a second shearing is affordable.
- Where to shelter in each Year.
- How to count strays.
- That cutting your own sheep reveals ownership.

**Why lessons transfer.** The map, sheep start squares and six Year cards never change. Only the earmarks and the weather order change. So "Squall: d3 drifts into d4" holds in every Squall game.

**What one record shows.** A record lists each day's actions, the weather, grazing changes and the shearing reveals, for about 3,000 tokens. Shearing lines show which plan scored under which Year. Grazing lines expose crowding losses.

**Why the rules alone do not teach it.** The rules state the weather effects. The consequences emerge only from interaction: drift chains, regrowth over the remaining deck, and how a rival's dog blocks.

**How improvement is measured:**
- Win rate and point margin per game against fixed scripted and search opponents, broken down by Year.
- Games needed to reach a 50% win rate against the mid-strength opponent.
- Effect of carried records, compared against learning from the rules only.

## Exploitable opponent styles
1. **Year-blind timer.** Always folds on days 6–7 and 13–14, whatever the Year.
   - *In records:* identical fold timing across Years.
   - *Exploit:* in Hard years, snow catches its sheep in the open on the way to the fold. In Squall years, block its drift-fold.
   - *Gain:* about +0.15.
2. **Honest herder.** Cuts only its own sheep.
   - *In records:* its cuts are a perfect ownership signal within about 3 days.
   - *Exploit:* starve those sheep, cut them out of folds, and fold freely around them.
   - *Gain:* about +0.2.
3. **Never marks.**
   - *In records:* no Mark lines at all.
   - *Exploit:* rustle every stray, growing to 7–8 sheep.
   - *Gain:* about +0.12.
4. **Last-moment folder.** Pushes into a fold with its final action before shearing.
   - *In records:* fold entries only on the last turn.
   - *Exploit:* park your dog in that fold one action earlier, which is legal and blocks the push.
   - *Gain:* about +0.15 when seat order allows it.
5. **Meadow camper.** Always keeps its sheep on b3/c2.
   - *Exploit:* push extra sheep in to starve them.

**Why a balanced style is not exploitable by a fixed counter:** it cuts unknown sheep as decoys, varies fold timing with the forecast and the Year, and guards only when the counts favour it. A fixed counter-strategy then loses tempo to whichever plan the Year favours.

## Reference player and the value of information
**Recommended player:** IS-MCTS with a behaviour-aware ownership sampler. Plain IS-MCTS plays legally and well positionally. Its weakness is that it treats the rival's sheep as known inside each sample, so it under-values concealment, for example by cutting its own sheep openly.

**How the value of information shows up for search:**
- *Forecast:* public and fully used by search.
- *Marks:* their mechanical payoff (gaining a stray) is visible to search. Their information part is not credited, but it is a minor part of their value.
- *Shearing:* reveals arrive as a by-product of scoring.

## Tracks served
- **Creativity 4:** several plans per Year, and principles with clear exceptions.
- **Learning 5:** stable map and Years, conditional lessons, and habits visible in short records.
- **Memory 2:** the game itself is short. A possible long form keeps earmarks over 6 consecutive Years on the same flock, so that early marks and reveals decide late shearings. It is untested.

## Seat balance
- Starting player alternates daily.
- B acts last before shearing 1 and A acts last before shearing 2.
- A's day-1 tempo is offset by B's first-run access to the c-file.
- Predicted first-player win rate before tuning is 52–55%. A 1-point komi for B can be added if needed.

## Why simple play loses
- **Greedy one-move play:** it chases immediate condition gains. It folds unknown groups and walks into crowding and drift traps that appear 2–5 days later, and it never guards. Expected score against search is at most 30%.
- **Random and first-legal play:** they scatter sheep and starve flocks. Expected score is under 10%.

## Closest existing games and how this differs
- **Heimlich & Co.** Shared pawns with secret identities moved by both players. Here, by contrast:
  - Movement is herding: one dog step displaces whole groups.
  - The ecology (grass, condition, weather) decides value.
  - There are strays and marks, guards, and two shearings with a reset.
  - The public Year card changes the dynamics.
- **Shear Panic.** Sheep-formation scoring with no hidden ownership and no weather ecology.
- **Ricochet Robots and other push puzzles.** Deterministic pushes, but no economy and no hidden information.
- **Benchmark games:**
  - *Mirror Locks / Weighbridge Night:* secret ownership on shared vehicles moved by fixed devices. Here it is group herding with drift and timed shearing.
  - *Turning Point:* bids, a different core loop.
  - *Robbing Moon / Hutbook Season:* calendars and split schedules. Here the full schedule composition is public and only its order is unknown.

## Determinization sampler
**Ownership.** For player i, let:
- U = unrevealed sheep that are not i's,
- r = the rival's unrevealed count (4 minus the rival's revealed initial sheep),
- the rest of U are strays.

Choose r of U uniformly, which is exact under a uniform prior. The behaviour-aware version weights each sheep by a likelihood built from the rival's past cuts and pushes toward grass or folds. It then samples sequentially without replacement, which is near-exact.

**Weather.** Shuffle the unseen deck cards uniformly, since the composition minus seen cards is known. This is exact.

## Size estimate
- **Decisions:** 56 actions plus about 25 Handle sub-choices, so roughly 80 per game (bounded at 112).
- **Branching:** at most 22 at the action level, typically 10–18. Handle sub-choices offer at most 6 sheep and at most 5 options.
- **Action ids:** 39 in total.
  - Runs: 16
  - Handle, Rest, Mark: 1 each
  - Walls: 4
  - Sheep choices: 12
  - Cut directions: 4
- **Playout:** about 2–4 ms in Python.
- **Record:** about 2,800–3,500 tokens.

## Risks
- **Warden dominance:** permanent fold guarding might be too strong. If so, tune by letting shearing also score sheep on the Crags at half value.
- **Strategy fusion:** IS-MCTS may misplay ownership inference. Use the behaviour-aware sampler.
- **Weather variance:** may decide too many games in Squall years. If so, add a fourth forecast card.
- **Year imbalance:** some Year may make a single plan dominant. Self-play will be needed to tune the deck counts.

## Mechanics tags
Conditional strategy keyed to a public parameter; secret ownership of shared pieces; group herding pushes; public-composition weather forecast; grazing economy; timed scoring with reset; blocking/guarding; behavioural inference.
