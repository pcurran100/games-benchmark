# Bauta Post

## Pitch
Each player runs a ring of masked couriers. Every step a courier takes gets a random stamp mark, announced aloud and sealed into its passbook. Couriers can secretly exchange masks, so to intercept a parcel, serve a warrant or defend against one, a player must link anonymous sightings scattered across the whole game to the courier under each mask now.

## Components
- Ring board of 8 towns.
- Per player:
  - up to 11 couriers, each with a mask token (P1: A–K; P2: P–Z), a heading arrow, a sealed passbook and one parcel card;
  - a private parcel bag: 4 goods × worth 1–3 × 2 copies = 24 cards;
  - 2 Warden pawns.
- Mark dice (tens and units), a town die, warrant dice, score track.

## Rules
**Board.** The towns run clockwise:
- Ash: salt market
- Bell: weighhouse
- Cope: silk market
- Dun: dock
- Esk: wine market
- Fenn: weighhouse
- Gale: dye market
- Holt: dock

Goods: salt is heavy/dry, silk light/dry, wine heavy/wet, dye light/wet. A courier's passbook and parcel travel with the courier, not with its mask.

**Setup.**
- P1's couriers start on Ash, Cope, Esk, Gale, repeating, all heading clockwise.
- P2's couriers start on Bell, Dun, Fenn, Holt, repeating, all heading anticlockwise.
- Masks are assigned alphabetically. Each courier draws a parcel from its owner's bag; the owner sees it.
- P1's Wardens stand on Dun and Holt, P2's on Bell and Fenn.
- P2 starts with 0.5 points.

**Rounds.** Play lasts R rounds. P1 moves first in odd rounds and P2 in even rounds. A turn is one Order, then a March.

**Orders.** Choose one:
- **Reverse X**: flip courier X's heading.
- **Deliver X**: X stands on its good's market and no enemy Warden is there. Score its worth and announce its good and worth. Then Excerpt X, and X draws a new parcel.
- **Intercept Y with X**: your courier X shares a town with enemy mask Y. Name a good.
  - Right: score Y's worth + 1. Y's parcel is announced and discarded, Excerpt Y, and Y draws a new parcel.
  - Wrong: lose 1 point, and X's good is announced.
- **Re-mask X, Y**: two of your couriers share a town. Announce the pair, then secretly either swap their masks or keep them.
- **Shift** one of your Wardens one town either way.
- **Pass.**

**March.** Each of your couriers steps one town along its heading.
- The arrival town stamps its passbook with a random mark from 00 to 99. This is announced with the mask, e.g. "R12 P1 C to Dun, stamp 47."
- If an enemy Warden stands there, announce one sighting of that courier's parcel: its weight at a weighhouse, wet/dry at a dock, or its worth at a market.

**Excerpt.** Draw a town at random. Announce, in stamping order, every mark that town ever stamped in that courier's passbook. Passbooks are never otherwise opened, not even by their owner.

**Warrants.**
- **Draw.** At the start of rounds 20, 30, 40, … (the last no later than round R−5), draw a warrant:
  - a town;
  - a window of 5, 10, 15 or 20 consecutive past rounds;
  - a mark range of width 10, 20, 30 or 40 with a random low end.
- **Wanted.** Any courier of either player is wanted if that town stamped it with a mark in the range during the window. The warrant stays face-up.
- **Serving.** At the start of the third round after the draw, each player may Serve one enemy mask or pass. Serving first alternates between warrants, with P1 first at the first warrant.
  - Serving a wanted courier: the server scores 3. The courier's parcel is announced and discarded, Excerpt it, and it draws a new parcel.
  - Serving a courier that is not wanted: the server loses 2.
- The warrant is then discarded.

**Information.**
- Public: everything except the items below.
- Owner only: parcel draws, current parcels, which courier wears which mask, and the Re-mask choice.
- The table shows: towns, masks, headings, Wardens, scores, the round, the pending warrant, and your own mask→courier→parcel list.
- The table does not show: past stamps, past sightings, past excerpts, the Re-mask history, the contents of any passbook, or past warrants.

**End.** After round R the higher score wins. Scores are integers plus the komi, so there are no ties.

## Load parameter
Each turn produces about:
- K stamp lines of ~11 tokens;
- one order line of ~10 tokens;
- ~K/4 sighting lines of ~9 tokens;
- ~0.3 delivery/capture/excerpt lines of ~25 tokens.

| load | K | R | turns | tokens/turn | history at end | decisions* |
|---|---|---|---|---|---|---|
| 0 | 5 | 56 | 112 | ~78 | ~9k | ~140 |
| 1 | 7 | 150 | 300 | ~111 | ~33k | ~390 |
| 2 | 9 | 240 | 480 | ~137 | ~66k | ~620 |
| 3 | 11 | 400 | 800 | ~163 | ~130k | ~1,030 |

\*Decisions = orders + secret re-mask choices (~13% of turns) + intercept sub-choices + warrant serves. At load 1 that is ~85 tokens per decision.

**Load scaling.** Load grows the number of couriers, the game length, how far back warrants can reach, and how long passbooks get. Couriers never leave play, so every old mark stays citable.

**Chance share of tokens** (load 1):
- mark digits: ~1 of 11 tokens per stamp line;
- private parcel draws: ~3 tokens per turn;
- excerpt town and warrant lines: ~2 tokens per turn.

That is about 12 of 111 tokens, roughly 11%. Even counting whole stamp lines as chance-driven would stay under 50% only if a turn's march is seen as a consequence of the players' headings, which it is.

## Hidden information and chance
Each player hides:
- the mask→courier mapping, which changes through Re-masks;
- every current parcel.

Sealed passbooks are hidden from everyone. Their contents can be worked out only from public stamp lines plus lineage.

Chance covers marks, parcel draws, excerpt towns and warrants. Marks are pure information. Parcel worth adds mild score variance. Warrants create opportunities, but both players face them symmetrically, and whether one pays off is decided by who tracked better.

## Why it is strategically deep
There is one order per turn, and that scarcity is the heart of the game. Each turn a player chooses among:
- delivering now;
- reversing a courier, to reach a market, meet a partner for a Re-mask, or chase an enemy;
- re-masking, to break the opponent's tracking;
- shifting a Warden, which both denies a market and produces sightings;
- intercepting on the current belief.

Concrete tensions:
- Re-masking needs two of your couriers in one town. Same-heading couriers never meet, so concealment costs reversals, which cost delivery tempo.
- Clumped couriers are easier targets for intercepts.
- Every Deliver hands the opponent an Excerpt, which may unravel your earlier Re-masks. It is sometimes right to delay a delivery while a warrant is pending.
- A wrong intercept announces your own interceptor's good.
- Wardens deny deliveries and gather sightings at the same time, but only where the enemy will actually arrive.

## What a player must remember
- **Stamp lines (both sides).** Warrants cite any past window and mark range.
  - For your own couriers: passbooks are sealed and the table shows no history, so knowing which of your couriers is wanted, and so which pair to re-mask in the three rounds before serving, needs your own old lines. You must also map those lines through your own past re-mask choices.
  - For enemy couriers: you must know which masks were stamped then, then follow each lineage forward to today's mask.
  - Lines are used anywhere from 1k to 30k tokens later.
- **Excerpt matching.** A courier's excerpt lists marks from its whole life at a random town. Matching those marks against remembered stamp lines shows which masks it wore and when, which settles old Re-mask bits. That changes who holds the parcels sighted before those Re-masks.
  - Example: B was sighted heavy in round 20. B and D re-masked in round 31. In round 90, D delivers, and its excerpt at Bell contains marks stamped on mask B in round 25. So today's B carries D's old parcel, the light one. This links facts from ~20k tokens apart.
- **Sightings and parcel announcements.** These constrain parcel spans. They are reinterpreted whenever a lineage is settled.

Forgetting costs passed or wrong serves (+3/−2 swings), undefended wanted couriers, and intercept coin-flips instead of near-certainties.

Memory informs four kinds of decision:
1. Intercept target and the good named.
2. Serve target.
3. Which own pair to re-mask, and whether to deliver now given what the excerpt will leak.
4. Where to place Wardens.

**Re-observation is scarce:**
- Old marks and positions are never re-shown except partially, inside excerpts at a random town.
- Sightings need a Warden and give one attribute per arrival.
- Parcels change after every reveal.

## Questions drawn at use time
A warrant is a predicate over raw stamp events: town × window × mark range.

At a late load-1 warrant there are about 8 towns × ~140 start rounds × 4 lengths × ~80 low ends × 4 widths ≈ 1.4 million possible predicates. Each answer is a subset of ~14 couriers.

- A table of pre-computed answers would need about 20 Mbit.
- The only compact sufficient statistic is the stamp database itself, roughly (mask, round, town, mark) for every stamp, plus the lineage evidence.
- Range predicates with arbitrary endpoints defeat hashing: you need each mark's actual value.

Excerpts add a second question drawn at use time: a chance town over a courier's whole life, judged against lineages that later Re-masks have rewired.

The meaning of an old stamp also depends on later actions. Whose passbook mark 47 went into is decided by Re-mask bits set afterwards, and revealed later still.

## Non-derivable record and the 1,000-token note
**Load 1 count:**
- Marks: 300 turns × 7 = 2,100 marks × 6.6 bits = 13.9 kbit. All of them are needed: warrants can cite any window, and own passbooks are sealed. Dropping the last ~5 rounds, which no warrant can cite, gives ≈13.2 kbit.
- Trajectories: recoverable only from orders, ≈300 × 3.6 ≈ 1.1 kbit.
- Sighting surprise: ≈0.5 kbit.
- Own re-mask bits, parcel histories, reveals and excerpt towns: ≈0.4 kbit.
- Total: **≈15 kbit**. Load 2 ≈ 31 kbit; load 3 ≈ 63 kbit.

This is not a current-state table. Marks cannot be folded line by line into per-courier facts, because which courier a mark belongs to stays uncertain until later evidence arrives.

**Best 1,000-token note** (~5–8 kbit with dense coding). It can hold one of:
- the current lineage posterior (a few hundred bits) plus about the last 60 rounds of exact marks; or
- 2-bit bands for every mark.

Either way it loses:
- most old warrant windows. Windows are uniform over the past, so ~60% of late warrants fall outside the last 60 rounds.
- arbitrary-range precision.
- excerpt matching for early visits.

Expected cost at load 1: roughly 5–8 warrant decisions per player played blind (pass, or a coin-flip serve), plus weaker tracking of intercepts. Against ~60 points of deliveries per player, that is a clear loss.

This is at the 15 kbit target, not far above it.

## Memory value under a uniform opponent model
All memory value comes from hard facts:
- public marks with their masks, rounds and towns;
- the public pair and town of every Re-mask (the bit itself is 50/50 under a uniform model, which is correct here);
- excerpt lists;
- parcel announcements and sightings;
- serve outcomes.

Movement intent, such as "heading toward Esk, so probably wine", is soft evidence and is not needed.

## Reference player and the value of information
Information arrives as a by-product of moves that have their own value:
- marches, which are compulsory;
- Wardens, which deny markets;
- deliveries and captures, which score.

No move buys pure information. Knowledge pays off within the game through intercept and serve outcomes, which search sees in sampled worlds.

**Caveat: concealment is undervalued.** If a simulated opponent intercepts or serves using the sampled truth, Re-masking looks worthless.
- Fix: at enemy intercept and serve nodes, use a belief-aware policy that chooses from the public lineage posterior instead of the sampled truth.
- About 20% of skill lies in concealment: which pairs to re-mask, and whether to feint.
- Without this fix, a stronger reference player is needed.

## Creativity: competing plans and the strategy book
**Plans:**
- **Runner**: steer couriers to markets.
- **Hunter**: steer into enemy crossings and intercept on good posteriors.
- **Warden**: camp the markets the enemy has been sighted heading for, which denies deliveries and harvests sightings.
- **Magistrate**: keep couriers paired for warrant defence while tracking enemy lineages for serves.

**Typical open positions:**
- Courier C on Esk carrying wine-2 can deliver now. But a warrant lands in 2 rounds, C is wanted, and unwanted D shares the town. Delivering, re-masking C and D, or delivering and accepting the risk can all be roughly equal, depending on what the excerpt town would leak.
- An enemy W beside your B is 50/50 heavy after a Re-mask. Intercepting at the risk of −1, shifting a Warden onto Gale to deny a likely dye delivery, and reversing B to shadow W can all be close.

**Book principles, each with a case where it is wrong:**
1. *Re-mask a wanted courier before serving.* Wrong when old sightings already tell the pair apart, or when the opponent cannot have recalled the window.
2. *Intercept only above 75%.* Wrong when your interceptor's good is already known, so a miss costs only 1 point, or late in the game.
3. *Deliver at first chance.* Wrong when the excerpt would resolve a pending warrant's ambiguity.
4. *Warden the enemy's most-sighted market.* Wrong when those sightings predate Re-masks and are stale.
5. *Spread couriers to limit crossings.* Wrong just before a warrant, when you need pairs to re-mask.

## Learning: skill curve and records
**First-time mistakes:**
- never re-masking, so the player gets hunted;
- intercepting on coin-flips;
- serving with stale lineages;
- ignoring excerpts.

Each costs roughly 10–25 points per game.

**Lessons that transfer across deals** (the rules and board are fixed, only the chance changes):
- how to set up re-mask pairs cheaply;
- when an excerpt is worth giving away;
- how many sightings justify an intercept;
- when to feint.

**Records.** A condensed load-0 record runs about 4,500 tokens: merged march lines ("R12 P1: A Dun47 B Esk12 …"), orders, reveals, excerpts and warrant results.

**Fixed opponent habits a scripted opponent could have:**
- **Always swaps on Re-mask.** Later excerpts in the records always show the swap. Treating every Re-mask as a swap makes its couriers near-transparent, which gives about +8 points per game.
- **Stale namer.** It names the last-sighted good and ignores Re-masks. Records show it missing right after Re-masks. Re-mask after being sighted, then farm its misses at +1 or more each.

## Tracks served
- **Memory: 4/5.** Long-range raw recall (warrants, excerpts) is used in four kinds of decision; the bit count is only at the target.
- **Creativity: 3.5/5.** Four plans compete for one order per turn.
- **Learning: 3.5/5.** Skills transfer well across deals and both habits are visible in records; early games are noisy.

## Seat balance
- The first player alternates each round, so turns run P1 P2 P2 P1 ….
- Serving order alternates between warrants.
- P2's 0.5 komi offsets P1's opening tempo and rules out ties. It should be tuned so strong self-play lands between 45% and 55%.

## Why simple play loses
**Greedy with a correct posterior** delivers, intercepts and serves whenever the expected value is positive. But:
- it never re-masks or reverses, because neither scores immediately;
- its lineages stay transparent, so the opponent intercepts and serves it at close to 100%;
- its fixed headings let the opponent camp its markets with Wardens;
- it never moves toward crossings, so it rarely gets to intercept.

Expected result: ≤30%.

**Random** play and **first-legal move** (reverse A forever) lose outright.

## Closest existing games and how this differs
**Published games:**
- *Mr. Jack* and *Inkognito* also hide identities among visible figures. Here each side has many agents, identities are exchanged pairwise in secret, and identity is tied to parcels and delivery scoring.
- *Scotland Yard* hides positions. Here positions are public and identities are hidden.

**Benchmark games:**
- *Vizard Ball*: there the players themselves are the anonymous actors.
- *Ransom Assize*: hostages change hands between players; here masks are exchanged only among one player's own couriers.
- *Barker's Quarry*: swap-or-feint is its whole loop; here it is one order among six.
- *Lampblack Bond*: its audits of old positions come with forced crate-opening; here the old facts are chance stamp marks in sealed passbooks.
- *Hagmoss*: it reconstructs walks from anonymous footprints; here walks are public and the question is which courier made them.

## Determinization sampler
**One player's view.**
- **Hidden:** enemy Re-mask bits, enemy parcel draws and bag order, future chance.
1. Split enemy masks into segments at each Re-mask event. Each bit chooses straight or crossed.
2. Constraints:
   - excerpt lists (the revealed path must collect exactly the listed marks at that town, in order);
   - serve outcomes;
   - parcel facts attached to parcel spans.
3. Group the bits into components linked by shared constraints. Enumerate each component by depth-first search with propagation. Pins fix most bits, so a typical component has ≤10 free bits. Cache the results once per decision, then sample uniformly.
4. Given the lineages, sample each parcel span from the bag, conditioned on its sightings and drawn without replacement.
5. Sample future marks, draws and warrants fresh.

**Cost:** about 5–20 ms of enumeration per decision at load 1, then about 0.3 ms per sample. If a component exceeds 16 free bits, fall back to forward sampling with forward-checking and importance weights.

**Subset view.**
- Forgotten Re-mask history is replaced by a uniform permutation of enemy masks at the start of the retained span, and likewise for your own past mapping.
- Forgotten marks are resampled uniformly from 00–99. They are independent and replayable.
- A summary note is parsed as a list of constraints.

## Size estimate
- **Decisions per game:** 140 / 390 / 620 / 1,030 at loads 0 / 1 / 2 / 3.
- **Branching:** 2–22.
- **Action ids (~89):**
  - Reverse, Deliver, Intercept-with, Intercept-target, Re-mask-first, Re-mask-second and Serve: 11 each;
  - name good: 4;
  - swap/keep: 2;
  - Warden shifts: 4;
  - Pass and Serve-pass: 1 each.
- **Chance nodes:** each has ≤10 outcomes. Marks and window starts are drawn as tens digit, then units digit.
- **Events per decision:** about K + 2.
- **Random playout:** about 20 µs per turn, so about 6 ms at load 1 and about 2 ms at load 0.

## Risks
1. The bit count only just reaches 15 kbit. If warrants prove too rare or too cheap to ignore, marks become noise. Warrant frequency and stakes are the tuning knobs.
2. Excerpts may resolve lineages too quickly, making Re-masking futile. Or there may be too few, leaving tracking hopeless. Watch for either.
3. Without a belief-aware opponent model, IS-MCTS undervalues concealment.

## Mechanics tags
identity linking, anonymous sightings, secret mask exchange, chance stamp marks, sealed passbooks, excerpt reveals, combinatorial warrants, interception by naming, area denial, ring movement.
