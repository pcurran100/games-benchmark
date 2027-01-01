# Petrichor Bourse

## Pitch (2 sentences)
Two speculators trade futures on the monsoon gauge readings of four catchments. Each reading is the hidden face-sum of a cell of tiles that both players can secretly flip, and merchant flow drives prices by public rules from those hidden sums. Every few rounds a "rider" re-scores the whole archive of settled contracts against a predicate drawn on the spot, so all the old trades, readings, flips and prices stay live.

## Components
- **Four catchments** (Fen, Ridge, Delta, Reef). Each has *n* cells, and each cell holds two face-down tiles.
- **Tiles.** A tile's wet face shows a value v (0–3) and its dry face shows 3−v. A public marker shows which face is up, but never the value.
- **Regime tokens.** Each catchment has one hidden regime, Wet or Dry.
- **Delivery cards.** One per round. Each names its catchment and cell and carries a Bourse price marker.
- **Contract chits.** Long or short, with a price.
- **Sealed receipts.** The back shows only catchment and side.
- **Slip tokens and rider cards.**
- **Coins.**

## Rules
**Load** ℓ sets the number of rounds T, the cells per catchment *n* and the era length E:

| Load | T | n | E |
|---|---|---|---|
| 0 | 15 | 2 | 4 |
| 1 | 60 | 3 | 8 |
| 2 | 120 | 4 | 8 |
| 3 | 236 | 6 | 16 |

**Setup**
- Each regime is set Wet or Dry with probability 1/2 each.
- Tiles are drawn independently and start wet-up. In a Wet regime the values 0/1/2/3 have weights 1/2/3/4; in a Dry regime the weights are 4/3/2/1.
- A cell's **reading** is the sum of its two up faces (0–6).
- Delivery d belongs to catchment (d mod 4). **Listing** a delivery works as follows: chance names a cell of that catchment uniformly at random, and the Bourse opens at that cell's current reading plus noise of −1, 0 or +1 (equally likely). Prices are clamped to 0–9.
- Deliveries 1–7 are listed at setup. Both players start with 0 coins.

**Round t** has six steps.
1. **Squall.** Chance picks a cell uniformly. Its catchment's regime switches with probability 1/6 (hidden). Both tiles in the cell are replaced by fresh draws, wet-up.
2. **Listing.** Delivery t+7 is listed.
3. **Flow.** For each open delivery in ascending order, let g = clamp(reading of its cell − its price, −3, +3). Chance rolls a die u (1–6):
   - if u ≤ 2+g, a merchant buys and the price rises by 1;
   - if u ≥ 5+g, a merchant sells and the price falls by 1;
   - otherwise nothing happens.
4. **Actions.** P1 starts odd rounds and P2 starts even rounds. Players alternate until each has taken three actions. The actions are:
   - **Buy d / Sell d.** Take a long or short contract on open delivery d at its current price, then move the price +1 (buy) or −1 (sell). A player may hold at most 4 open contracts per delivery. If the rival's hidden slip names d and the opposite side, the trade instead fills against the slip: the rival takes the opposite contract at the same price, the price does not move, and the slip is revealed and removed.
   - **Flip** (costs 1 coin). Turn one tile; each cell can be flipped at most once per round. You privately see the value of the new up face.
   - **Slip.** Secretly name an open delivery and a side. This replaces any slip you already have, without revealing the old one. An unfilled slip expires unrevealed when its delivery settles.
   - **Redeem.** Discard your oldest sealed receipt of a named catchment and side, and gain 1 coin.
   - **Pass.**
5. **Delivery t.** The delivery's reading R is its cell's current reading. Each contract on it settles: the long holder gains R − price and the short holder gains price − R. Settled contracts become sealed receipts, kept face-down in filing order.
6. **Riders.** If 3 divides t and t+2 ≤ T, chance draws a rider. The rider names:
   - trigger delivery t+2;
   - a threshold θ ∈ {3, 4};
   - two different clause types, each with a parameter.

   When the trigger delivery settles, every sealed receipt matching both clauses scores for its holder:
   - if the reading is ≥ θ (**Wet**), longs gain +1 and shorts lose 1;
   - otherwise (**Dry**), shorts gain +1 and longs lose 1.

**Clauses** (each describes a receipt):
1. Its catchment is X.
2. It was filed in era k, i.e. rounds (k−1)E+1 to kE.
3. Its own reading was ≥ g, or ≤ g.
4. Its price was above, equal to, or below its delivery's opening price.
5. It gained, or it lost.
6. It was filled from a slip, or it was not.
7. Its cell was flipped between filing and delivery, or it was not.
8. Its price is ≤, or >, the trigger delivery's final price.

**Observation.** Everything is public except tile values, regimes and regime switches, slip contents until they fill, and flip peeks (seen by the flipper only).

**End.** The game ends after delivery T and its rider. The player with more coins wins. P2 receives a komi of 0.5, so draws cannot happen.

**Log examples**
- "R23 squall: Reef cell 2 redrawn."
- "R23 list: D30 Delta cell 1 opens 4."
- "R23 flow: D23 +, F24 0, R25 −, …"
- "R23 P2 sells D30 at 4: fills P1's slip (P1 long)."
- "R23 delivery F23 (Fen c1) reads 5: P1 long@3 +2, P2 short@4 −1."

## Load parameter

| | Load 0 | Load 1 | Load 2 | Load 3 |
|---|---|---|---|---|
| Rounds | 15 | 60 | 120 | 236 |
| Cells (4n) | 8 | 12 | 16 | 24 |
| Decisions per round | ~8.4 | ~8.4 | ~8.4 | ~8.4 |
| Decisions per game | ~126 | ~500 | ~1,000 | ~1,980 |
| Riders | 4 | 20 | 40 | 78 |
| Sealed receipts | ~60 | ~240 | ~480 | ~940 |
| History tokens at the end | ~4.5k | ~32k | ~64k | ~126k |

**Decisions per round.** There are 6 actions per round. A Flip adds 2 sub-decisions, and a Slip or Redeem adds 1, for an average of about 1.4 decisions per action.

**Log per round** (real-tokenizer estimate, digit-heavy):

| Line | Tokens | Generated by |
|---|---|---|
| Squall | ~15 | chance |
| Listing | ~25 | chance |
| Flow (8 entries) | ~55 | chance |
| Reading | ~20 | chance |
| Rider draw (amortised) | ~20 | chance |
| Six action lines | ~6×38 = 230 | players |
| Settlement of ~4 contracts | ~110 | players |
| Rider resolution (amortised) | ~15 | players |
| Private peeks | ~5 | players |
| **Total** | **~530** | |

That is about 60 tokens per decision. Chance-generated tokens are ~135 of 530, about **26%**.

**What load scales.**
- **Cells.** Each cell is read more rarely, and squalls hit any given cell less often. A cell's mean lifetime is 4n rounds: ~5k tokens at load 1 and ~10k at load 3.
- **Eras and the receipt archive.** Riders range over a larger, older archive.

## Hidden information and chance
**Hidden information**
- **Tile values and regimes:** hidden from both players.
- **Peeks:** each flip privately tells the flipper the value of one tile.
- **Slips:** a slip's content stays hidden until it fills.

The hidden-information asymmetry comes from peeks and slips. Each player's knowledge of the tiles differs according to which tiles they flipped.

**What chance decides**
- squall cells;
- regime switches;
- tile draws;
- listing cells and noise;
- flow dice;
- riders.

Chance mostly decides what players can learn: flows, openings and readings are evidence. Who wins is decided by the players' positions, flips and exposure management.

**Current position shown to a player**
- round, both cash totals, and the open delivery cards (cell and current price);
- each tile's face-up marker (parity only);
- own open contracts and own slip;
- the rival's contract count per delivery and whether the rival holds a slip;
- both players' receipt backs (catchment and side, in filing order);
- the pending rider card.

**Not shown**
- opening prices;
- past readings and flows;
- who flipped what, and when;
- squall history;
- the sides and prices of the rival's open contracts;
- any receipt's price, delivery, era, slip or flip status;
- the player's own past peek results.

## Market dynamics
**Prices**
- Each delivery's price starts as a noisy reading of a hidden state.
- Merchant flow moves it by a public rule driven by the hidden gap between the true reading and the price, so it is pulled toward the truth only stochastically.
- Each player trade moves the price ±1.
- The truth itself keeps moving: flips shift a reading by ±1 or ±3, and squalls redraw cells. Prices therefore never settle into one equilibrium.

**Speculation**
- A delivery is tradable for 8 rounds.
- Early prices are noisy and the flow drift is slow. Buying early catches mispricing but leaves time for the rival's flips to hurt the position.
- Flow reacts with a one-round lag to flips, so a flipper can trade ahead of the drift it caused.

**Pricing information**
- A flip costs 1 coin. It buys a ±1/±3 swing plus a peek: information as a by-product of a mechanical action.

**Inventories and settlement**
- Contracts settle into sealed receipts.
- Receipts remain exposed to riders until redeemed, and redemption is forced oldest-first by type.

**Structural limits and how the design handles them**
- There are no gains from trade between the players.
- Trades against the Bourse are not transfers between players. Because the score is a difference, the two players race for the same mispricings: the first buyer moves the price and denies the second.
- Direct player-to-player transfers happen only through slips. A slip fill is worth winning only with better information (peeks) or a different exposure (riders).
- The third side, the merchants, follows a published rule and is not filler. It moves prices, creating timing decisions, and its rolls are hard likelihood constraints on hidden cells.

**Hard constraints visible to a sampler**
- exact readings;
- openings (±1);
- flow likelihoods;
- slip fills and non-fills (a public Bourse trade that did *not* fill excludes slip contents);
- own peeks.

## Why it is strategically deep
- **A flip serves several purposes at once.** It moves every open delivery reading that cell, informs the flipper, changes flow, and can tip a rider trigger. Flipping without knowledge gambles in a direction set by the regime.
- **Trading is a race against price impact.** Each trade spends price impact that the rival can then exploit.
- **Slips punish predictable trading.** A rival who trades a delivery you have peeked walks into your slip.
- **The receipt book is a portfolio.** Its rider exposure can be steered three ways: by redeeming, by shifting a trigger price (clause 8), or by flipping the trigger cell.
- **Reading the opponent is mechanical, not psychological.** It means knowing their exact contract sides and receipt ledger, which were public once and are now hidden. That knowledge tells you which flips hurt them most and which riders they will fight.

## What a player must remember
| Fact | Appears | Used | Gap |
|---|---|---|---|
| Opening price of a delivery | listing | clause 4 riders; valuing the delivery for its next 8 rounds | 4k–30k tokens |
| Readings, flows and flips on a cell since its last squall | every round | valuing every new delivery on that cell; blind-flip direction | up to ~15k tokens |
| Catchment readings across old cells | whole game | regime posterior, hence priors for fresh cells | whole game |
| Each receipt's era, price vs opening, gain, slip, flipped flag, price | trade + settlement | every rider; which receipt "oldest Fen short" now is | up to 32k tokens |
| Rival's open contract sides and prices | trade | denial flips, slip placement | ≤8 rounds |
| Own peeks | flip | trading and slips on that cell until squall | ~5k tokens |

**Decision kinds that memory informs**
1. what to trade and at what timing (valuation);
2. which tile to flip (cell knowledge plus rival exposure plus trigger);
3. whether to redeem, and which type;
4. where to put a slip.

**Re-observation is rare.** A cell is read about every 3n rounds and a receipt's attributes are never shown again. Rider results report only per-player totals.

## Questions drawn at use time
**Size of the space.** A rider is drawn when it is asked:
- 28 pairs of clause types;
- parameters: 4 catchments, up to 15 eras, 14 reading bounds, 3 price relations, 2 values each for clauses 5–7, 2 for clause 8;
- a threshold θ of 3 or 4.

That gives about 1,100–2,000 predicates per rider at load 1, with arbitrary conjunctions such as "filed in era 3 AND its cell was flipped after filing".

**Why answers cannot be fixed in advance**
- **Late state.** Clause 8 depends on a price set at resolution, which the players fight over.
- **Later events.** Clauses 3, 5 and 7 depend on events after filing, so an old trade's meaning changes later.
- **Redemption.** Redeeming removes "the oldest of a type", so membership changes with later actions.

**Why a precomputed table fails.** A table of signed net exposure per predicate would hold about 1,000 numbers × 5 bits. Worse, it cannot be updated after a redemption without knowing the redeemed receipt's attributes. Keeping it correct needs the ordered ledger itself.

## Non-derivable record and the 1,000-token note
**Counting at load 1**

| Item | Count | Bits each | Total |
|---|---|---|---|
| Receipts (both players) | 240 | ~12 (era 3, delivery/lead 3, price vs opening 1.5, gain/reading bucket 2.5, slip 0.3, flipped 0.8, exact price for clause 8 ~1, beyond what the visible back gives) | ~2.9 kbit |
| Readings and openings | 60 | ~4.4 | ~0.26 kbit |
| Posteriors over current cell-epochs (16 joint states each) | 12 cells | ~25 | ~0.3 kbit |
| Regime posteriors and the rival's open sides | | | ~0.06 kbit |
| **Total** | | | **≈3.5 kbit** |

At load 2 the total is ≈7 kbit, and at load 3 ≈14 kbit.

**This is below the 15 kbit target at load 1, and it is about the size of a densely coded note.**

**Why the target is out of reach at load 1.** The total entropy of any 500-decision history with ≤20 options is ≲2.2 kbit from choices. Reaching 15 kbit would need ~25 bits of relevant public chance per decision. That breaks the 50% chance-token cap unless the chance lines become filler.

**The best note at load 1.** It is a machine-coded ledger of about 3 tokens per receipt (~750 tokens) plus about 200 tokens of cell and regime posteriors.
- It just fits, losing only the exact prices that clause 8 needs.
- The load-1 note test is therefore likely **marginal** (perhaps 0.55).
- Natural-language summarisers will drop far more.

**Loads 2–3** exceed any 1k note by 1.8–3.5×, and the loss there is spread across every rider.

## Memory value under a uniform opponent model
All the memory value comes from public facts and rule outputs:
- exact readings;
- opening noise windows;
- flow dice (likelihoods from the hidden gap);
- slip fills and non-fills;
- own peeks.

The opponent's trades matter as **payoff facts**, not as evidence. They define the receipts that riders score and the contracts that denial flips hit. None of this relies on reading the opponent's intentions.

## Reference player and the value of information
**Searching over sampled worlds works well for most of the game.** Guided IS-MCTS samples worlds exactly (see the sampler below). Within each sampled world, the value of trades, slips, redemptions and rider fights is fully mechanical.

**The weak point is the peek inside a flip.** The flip's ±1/±3 swing is visible to search, but the peek is not, because in a sampled world the tile value is already fixed. The peek pays off later through confident slips and trades, which a sampled world over-credits to everyone.

**Expected share of skill.** About 15% of skill lies in peek-informed play. About 5% lies in concealment (slip placement, unreadable flip choices).

**Recommendation.** Add a root heuristic bonus for flipping tiles that feed ≥2 open positions, or a belief-aware search. Without it, one-move greedy play may close part of the gap.

## Creativity: competing plans and the strategy book
**Plans**
1. **Insider.** Flip and peek a cell shared by several deliveries, trade them, and set slips against the rival.
2. **Tape-reader.** Never flip. Trade on remembered openings and flow, buying just ahead of drift.
3. **Rider steward.** Shape the receipt book (eras, slips, price vs opening), fight trigger readings and clause-8 prices, and redeem bad receipts in time.
4. **Spoiler.** Flip the cells under the rival's largest remembered positions.

**Typical open positions**
- *Rider pending, trigger cell unknown.* Three options are roughly equal:
  - blind-flip the trigger cell in the regime's direction;
  - buy a cheap delivery;
  - redeem an exposed oldest receipt.
- *Late game, rival heavily long Fen.* Two options are roughly equal:
  - a spoiler flip;
  - a slip on the next Fen delivery.

**Book principles, each with a case where it is wrong**
1. **Flip only cells feeding ≥2 of your positions.** Wrong when a single flip decides a rider worth more.
2. **Trade with the flow early.** Wrong right after you flipped a cell: the flow is still chasing a stale truth, so fade it.
3. **Do not hold shorts into a Wet-regime trigger.** Wrong when a cheap trade pushes the clause-8 price so that your shorts stop matching.
4. **Place a slip opposite the rival's open exposure.** Wrong when your trades this round will probe and burn the slip yourself.
5. **Redeem oldest receipts before an era-clause rider.** Wrong when the oldest of the type is a favourable match.

## Learning: skill curve and records
**First games go wrong in predictable ways.**
- Overtrading into one's own price impact costs about 1 coin per extra lot.
- Blind flips against the regime cost about 2 per flip.
- Ignoring riders swings about 4 per rider.
- Forgetting openings misreads mispricing.

**Lessons that transfer across deals (3–10 games)**
- Flow-lag timing.
- Regime-weighted flip direction.
- Stagger contracts across eras.
- Keep slips off deliveries you will trade yourself.

These transfer because the rules and distributions are fixed; only the deal changes.

**Records.** A load-0 record is about 4.5k tokens.

**Scripted-opponent habits**
1. **Always buys the delivery priced furthest below its opening.**
   - *Shows as:* repeated buys right after down-flows.
   - *Exploit:* slip-sell those deliveries, ≈+6 per game.
2. **Never redeems and stays net long.**
   - *Shows as:* receipt backs dominated by longs.
   - *Exploit:* fight Dry triggers, ≈+5 per game.

## Tracks served
| Track | Rating | Main reason |
|---|---|---|
| Memory | 3/5 | Strong at loads 2–3; the load-1 note test is marginal on information grounds. |
| Creativity | 4/5 | Four plans stay viable, and riders force fresh trade-offs. |
| Learning | 4/5 | Clear, transferable lessons, and habits are visible in records. |

## Seat balance
- The start player alternates each round, and so does the last mover within a round.
- A komi of 0.5 to P2 breaks ties only.
- Flow is applied before actions, so the first mover gains little.
- Expected first-player win rate: 48–53%.

## Why simple play loses
- **Greedy with a correct posterior** buys whenever expected value exceeds price. It stacks lots into its own impact, ignores slips, never flips for information, and walks into rider exposure. Estimated ≤30%.
- **Random play** spends coins on flips. Estimated ≤10%.
- **First-legal-move play** keeps buying the nearest delivery into its own price impact. Estimated ≤5%.

## Closest existing games and how this differs
**Published games**
- **Black Friday** and **Stockpile** have player-moved price charts. Here, prices are set by public rules from hidden, perturbable tile sums. Contracts settle on physical readings, and riders re-score archives.
- No published game has flippable outcome cells or redemption that is forced oldest-first by type.

**Games already designed for this benchmark**
- **Monsoon Forwards:** public contracts with hidden fulfilment. Here, fulfilment is a public reading of hidden cells.
- **Ferryman's Assay:** a single final assay settles everything. Here, settlement is continuous.
- **Brinebill:** values come from a dryness chain. Here, there is no chain.
- **Millrace Writs:** cut-and-choose pricing. There is no cut-and-choose here.
- **Turning Point:** there is no shared pendulum.
- **Quill & Docket:** rulings use today's price. Here, riders are combinatorial conjunctions over receipt attributes.

## Determinization sampler
**One player's view**
1. **Factor the world by catchment.** The catchment's regime is a two-state Markov chain over its squall events.
2. **Evidence per cell-epoch.** Each cell-epoch keeps a 16-entry evidence vector over (v1, v2). It is updated incrementally from readings (exact, using the known flip parity at that time), openings (±1 window), flow dice (likelihood of g), and own peeks.
3. **Sample the regimes.** Filter forward over the regimes using each epoch's evidence marginalised under Wet and Dry priors, then sample backward.
4. **Sample the tiles.** Sample each current epoch's (v1, v2) given its regime.
5. **Sample the slip.** Draw the rival's slip uniformly from the ≤16 (delivery, side) pairs not excluded by non-fills.

The sample is exact. It takes about 4 × 20 epochs × 2 states plus 12 × 16 operations, roughly 50 µs in Python.

**Subset views**
- **Last-8k:** run the same filters on window events only. Epochs that began before the window get the stationary regime mixture as prior. Unseen rival sides and receipt details are drawn uniformly given the visible counts and backs.
- **Present-only:** sample from priors, constrained by the visible parity and counts.

## Size estimate
- **Decisions per game:** 126 / 500 / 1,000 / 1,980 at loads 0–3.
- **Branching:** main menu of 20 options; sub-decisions of ≤24, 2, 16 or 8 options.
- **Action ids:** about 70.
- **Events per decision:** about 1.8 log lines.
- **Chance nodes per round:** about 14, each with ≤30 outcomes.
- **Random playout:** load 1 about 25 ms, including rider scans of about 240 receipts × 20 riders; load 0 about 5 ms.

## Risks
1. **The load-1 note test may fail** (see the bits counting). The memory track should lean on loads 2–3.
2. **Riders may feel lottery-like** if exposure management is too blunt. Rider payout might need to scale down, or riders might be announced earlier.
3. **Search under-credits peeks** and may need a heuristic bonus. Flip swing (±3) may also dominate trading; if so, raise the flip cost to 2.

## Mechanics tags
futures-settlement, public-rule price impact, hidden-state merchant flow, perturbable outcome process, hidden regime HMM, hidden limit slips, receipt inventory, combinatorial riders, oldest-first redemption, information as by-product
