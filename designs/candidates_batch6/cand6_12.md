# Paddock Bourse

## Pitch
Two speculators trade scarce shares in a long procession of neutral racehorses. Each horse's hidden Speed, Stamina and Mud show only through hundreds of noisy public scores, and prices move with both players' buying and selling and with race results. Periodic Cups draw two random clauses over the whole racing and trading record, so only a player who remembers who beat whom, on what going and at what price can nominate and hold the right horses.

## Components
- **Racecard.** Public and seeded, known before play. Each day has two races. Each race has a distance (Sprint, Mile or Staying) and six runners. Some runner slots are marked *Foal*.
- **Horses.** About 50, 175, 350 or 700 by load. Each has a name and a stable letter A–H, and there are at most 12 active horses per letter.
- **Attributes.** Each horse has hidden Speed, Stamina and Mud, each 0–4.
- **Shares and prices.** Each horse has 4 shares and a public Fair price from 1 to 20.
- **Cash.** 60 per player.
- **Cup cards.** Each draws a distance, a going and two Clauses.
- **Tips.** Private glimpses of one attribute each.

## Rules
**Setup.** `load` fixes the number of days D and the Racecard. Each horse runs about 11 times over a career of 25 days (load 0) or 55 days (loads 1–3). Its first card day is its debut and its last card day is its final run. Each player starts with 60 cash.

**Horses.**
- At debut, chance deals a horse's Speed, Stamina and Mud uniformly from 0–4.
- A Foal's sire and dam are drawn by chance at its debut and announced. They come from retired horses not yet used as parents. The Foal has its sire's Speed and its dam's Stamina; its Mud is dealt.
- At debut, all 4 shares are with the Fair. The price starts at 5. A Foal's starting price is the average of its parents' final prices, rounded down.

**Tips.** At each debut, chance privately shows each player one attribute of the horse and its value. The attribute is chosen independently for each player.

**Day.** Player 1 acts first on odd days, Player 2 on even days.
1. Chance draws each race's going: Firm, Good or Soft.
2. Each player takes one action on a horse running today:
   - **Buy:** the Fair must hold a share. Pay the price, take a share, then the price rises by 1.
   - **Sell:** return a share to the Fair, receive the price −1, then the price falls by 1.
   - **Pass.**
3. Each race runs.
   - Score = base + form. Form is 0–5, hidden chance.
   - Base = 2×Speed (Sprint), Speed+Stamina (Mile) or 2×Stamina (Staying).
   - Add 4−Mud (Firm), 2 (Good) or Mud (Soft).
   - All six scores are logged. Rank by score; ties go to the lower pre-race price, then the earlier debut.
4. Player-held shares earn 3/2/1 for 1st/2nd/3rd. Prices change by +2, +1, 0, 0, −1, −2 by rank, within 1–20.
5. A horse that has run its final race retires. Each player-held share is paid at its price and returns to the Fair.

**Cup.** After every 12th day:
1. Chance draws a distance, a going and two Clauses. A horse qualifies if it is active (debuted, not retired) and satisfies both Clauses.
2. **Nomination.**
   - Players alternate, starting with the player who acted second that day.
   - On a turn, a player nominates an active horse (choose a letter, then a horse) or passes.
   - Each player makes at most two nominations. Nomination ends after two consecutive passes or when both players have made two.
   - A non-qualifier is rejected and its nominator pays 3.
3. **Trading.** Each player takes two actions, alternating, on accepted nominees: Buy, Sell, Pass or **Claim**. Claim takes one opponent share; the claimant pays the opponent the price +2, and the price is unchanged.
4. **Race.** With two or more nominees, they race under the Cup conditions. Shares earn 6/4/2. Prices change by +3, +1, 0, −1 by rank. The winner's nominator gains 5.

**Clauses.** Parameters are drawn by chance; "ever" means anywhere earlier in the game.
1. Ever finished ahead of horse Y.
2. Ever finished ahead of Y on going g.
3. Ever scored ≥k at distance d.
4. Ever scored ≥k on going g.
5. Ever won at distance d with a pre-race price ≤k.
6. Was ever bought by player P at a price ≥k.
7. Ever finished ahead of a horse in which player P *now* holds a share.
8. Is a Foal whose sire or dam ever won at distance d.

**End.** After day D and its Cup, all player-held shares are paid at their price. More cash wins; equal cash is a draw.

**Observation.** Every event is one public log line, except each player's own tips.
- The position shows: day, both players' cash, all holdings and Fair stock, prices of active horses, the Racecard and the current Cup card.
- It does **not** show: past scores, goings, tips, trades, price history, parentage, rejections, or retired horses' records.

## Load parameter

| load | D | Cups | horses | decisions | history tokens |
|---|---|---|---|---|---|
| 0 | 48 | 4 | ~50 | 96 + 4×13 ≈ 150 | ~10k |
| 1 | 160 | 13 | ~175 | 320 + 170 ≈ 490 | ~35k |
| 2 | 320 | 26 | ~350 | 640 + 340 ≈ 980 | ~70k |
| 3 | 640 | 53 | ~700 | 1,280 + 690 ≈ 1,970 | ~140k |

**Tokens per day (≈200 tokens for 2 decisions, about 100 per decision):**

| line | tokens | source |
|---|---|---|
| Going line | 14 | chance |
| 2 action lines | 24 | player |
| 2 score lines ("R1 Mile Soft: Quill 11, Tansy 9, …") | 52 | chance |
| 2 purse lines | 50 | consequence |
| 2 price lines | 40 | consequence |
| Tips, foal draws, retirements | ~20 | about half chance |

**Tokens per Cup:** about 230 over about 13 decisions (card, nominations, rejections, trades, result, purse).

**Chance share.** Chance lines are about 76/200 tokens per day and about 60/230 per Cup, so about 37% overall. This is under 50%.

**What scales with load.** Days, horses, Cups and the depth of the record that Clauses can reach. The career length is fixed, so about 60 horses are active at a time at every load. What grows is the stock of retired horses (possible Clause targets and parents) and the span of "ever".

## Hidden information and chance
- **Common hidden state:** 3 attributes per horse.
- **Private to each player:** their own tips, one attribute per debut.
- **Opponent's hidden information:** which attribute the opponent saw at each debut.
- **Chance draws:** attributes, tips, goings, form, foal parents and Cup cards.

Noise is bounded, so each score is a hard interval: base ∈ [score−5, score]. That interval is a joint linear constraint on two or three attributes at once. Later runs under other conditions re-interpret earlier ones. A Sprint 9 and a Staying 4 on Soft together pin Speed, Stamina and Mud better than either run alone.

Because form is bounded and players hold diversified positions, chance mostly decides what players know. Purse variance is shared by whoever holds the horse.

## Market dynamics
- **Prices.** Both players move prices: a buy adds +1 and a sell subtracts 1. This is linear impact with a round-trip loss of 2.
- **Public rule.** Prices also move by a public rule applied to results, which come from hidden states (+2 … −2).
- **Supply.** The Fair is non-player supply with a fixed stock of 4 shares per horse.
- **Hidden valuation.** A share's value is future purses plus its price at retirement. Both depend on hidden attributes and on the public Racecard's future distances, with goings unknown.

**How players meet in the market:**
- **Speculation.** Buy before a run of favourable distances, or sell a horse whose remaining races are wrong for it.
- **Scarcity.** Taking the last Fair share denies the opponent.
- **Price war.** Selling lowers the value of every share the opponent holds.
- **Settlement.** Shares settle at retirement throughout the game, not in one final reveal.
- **Cup auctions in kind.** Nominate-then-buy races against the opponent's Claim.

**Two-player zero-sum limits.** There are no gains from trade between the players.
- The only direct transfer is the Claim. It costs a premium of 2, is forced on the victim, and is won only by better private information (tips) or better memory.
- All other interaction is indirect, through shared prices and scarce Fair stock.

**Why prices do not settle at one equilibrium:**
- Holdings are public but the two players' knowledge differs (tips, memory).
- The price path depends on future form draws.
- The Cup option value of a horse depends on Clauses not yet drawn.

**Hard constraints the sampler sees:** every score, every foal link, own tips. Prices and purses are derivable from these plus trades.

## Why it is strategically deep
Several plans compete for one action per day:
- **Long holds.** Buy cheap debutants and hold them to retirement.
- **Tempo.** Buy before a run, sell after a spike.
- **Cornering.** Take 3–4 shares of a horse whose final runs suit it.
- **Dumping.** Sell shares of a horse the opponent is long in.
- **Stud plays.** Foals priced from parents whose final streak was unlucky.
- **Saving cash** for Cup Claims.

**Tensions:**
- Buying raises your own next price and the opponent's settlement value.
- Selling to hurt the opponent costs you 1 per share plus future purses.
- One action per day means every buy is a tempo choice.
- Opponent holdings are public, so punishing a concentrated position (dumping, Claims in the Cup) is a real read of the board, not of bids.

## What a player must remember
**Facts that matter later:**
- **Scores, goings and distances of every run.** Logged once. They are used for valuing a horse up to 55 days (~11k tokens) later, and for Clauses and foals up to the whole game later.
- **Own tips.** Logged at debut and never repeated.
- **Trades with prices.** Needed for Clauses 5–6 and for price-at-race facts.
- **Retired horses' records.** They become Foal priors when the horse is drawn as a parent, possibly 100+ days later (20k+ tokens). Parents are drawn at random, so which records will matter is unknown when they are logged.

**Decisions memory informs:**
1. Daily Buy/Sell choice: which horse is undervalued given its old runs, tips and parents.
2. Cup nominations: whether a horse qualifies, and how strong it is under the Cup conditions.
3. Cup Claims.

**Re-observation.** Each horse is seen about 11 times in total, at rate-limited scheduled runs. A retired horse is never seen again. The position shows no score history.

**Cost of forgetting.** A last-8k-token player sees only about 40 days. It loses:
- tips for most active horses;
- all parents' records;
- most "ever" facts.

It therefore misprices Foals and veterans, and pays 3 per rejected nomination, or passes and concedes Cups.

## Questions drawn at use time
Each Cup draws two Clauses from 8 templates with parameters:
- Y ranges over every debuted horse (~175 at load 1).
- k has about 6 values, d has 3, g has 3, P has 2.

That gives roughly 800 clause instances, about 3×10⁵ unordered pairs, and ×9 Cup conditions for about 3×10⁶ cards at load 1, growing with horses and days.

Clause 7 depends on **current** holdings, so the meaning of an old "finished ahead" fact changes with later trades. Clause 5 needs the price at race time, which is derivable only from the raw trade and result sequence. Foal parentage is drawn late.

A per-horse answer table (horses × clause instances) would be about 175 × 800 bits and keeps growing. The only compact sufficient statistic is essentially the raw record itself: results, goings, trades and tips.

## Non-derivable record and the 1,000-token note
**Load 1, counted honestly:**

| item | bits |
|---|---|
| Score residuals: 320 races × 6 runs × ~3.5 bits (form 2.6 + residual attribute uncertainty) | 6.7 kbit |
| Goings: 640 × 1.6 bits | 1.0 kbit |
| Trades: ~400 actions × ~4 bits (who/horse/type; prices derivable) | 1.6 kbit |
| Own tips for still-relevant horses (active or never-used parent) | 0.4 kbit |
| Subtract ~15% for scores no threshold or ordering can matter for | −1.5 kbit |
| **Total** | **≈ 8.5 kbit** |

At load 2 it is about 17 kbit, at load 3 about 34 kbit.

**Load 1 misses the 15 kbit target.** The log's total entropy is only about 0.3 bit/token, because derivable consequence lines (purses, prices) are needed to keep chance under 50%.

**It is not a current-state table.** It is a record of old results, and future Clauses recombine it by pairs of horses, conditions and price contexts.

**The best ~1,000-token note** (about 5–8 kbit) must drop roughly 10–40% at load 1. Sensible drops are:
- exact scores, kept only as rank and per-condition maxima;
- trade prices;
- orders among retired non-parent horses.

The cost is occasional wrong nominations, and Clause 1/2/5/7 cards it cannot answer, which concede Cups worth about 15–25 cash swings each.

I expect full memory vs the best note at load 1 to be **marginal (~0.55–0.60)**, and clear at loads 2–3.

## Memory value under a uniform opponent model
All memory value comes from chance and mechanics:
- score intervals as hard attribute constraints;
- foal inheritance links;
- own tips;
- public trade and price facts that Clauses test.

Nothing depends on inferring the opponent's hidden items from its choices. Opponent tips never constrain the world.

## Reference player and the value of information
- **Information is free.** It arrives as a by-product of scheduled races. There are no paid queries.
- **Nomination is not a probe.** Qualification is determined by the public history, so a full-memory searcher knows it exactly.
- **What search can see:** the value of knowledge appears as purses, price moves, scarce shares and Cup wins inside the same game.
- **Concealment and signalling skill:** about 0%, since holdings are public.
- IS-MCTS with factorised samples should play well. No special reference player is needed.

## Creativity: competing plans and the strategy book
**Plans:**
1. **Hold-to-retirement portfolio.**
2. **Tempo trading** around the Racecard.
3. **Cup hunter:** hoard cash, nominate-then-buy, Claim.
4. **Price war / corner** against the opponent's concentration.
5. **Stud buyer** of Foals.

**Typical open position.** With 18 cash, choose between:
- buying a debutant with a good Mud tip before two Soft-prone races;
- selling the opponent's 3-share favourite;
- passing to keep cash for a Cup in two days.

All three can be close in value; buying a horse past its prime is clearly bad.

**Book principles, each with a case where it is wrong:**
1. **Buy debutants when your tip fits the next three distances.** Wrong when the tip is Mud and the goings are unknown. Wrong when the opponent already holds 2 shares and will dump.
2. **Never sell a horse with a Staying-heavy future if its Stamina is ≥3.** Wrong when it is already priced 14+ and a retirement drift looms.
3. **Nominate only horses you hold.** Wrong when the Fair still has 3 cheap shares and you act first in Cup trading.
4. **Dump when the opponent holds 2+ more shares than you.** Wrong when its next runs suit it, because results will repair the price.
5. **Keep ≥10 cash before Cups.** Wrong when the Cup card is so narrow that it is likely void.

## Learning: skill curve and records
**What first-time players get wrong:**
- They chase last-race winners.
- They ignore the Racecard's future distances.
- They overpay round-trips.
- They nominate without checking Clauses.

This costs roughly 30–60 cash per game.

**Lessons from 3–10 games, which transfer across deals:**
- how to value a share as purses plus price at retirement;
- reading the score interval arithmetic;
- parental inheritance rules;
- Cup cash discipline.

**Records.** A load-0 log is about 10k tokens. A standard record keeps trades, Cups, retirements and final scores, and drops the score lines, for about 4.5k tokens.

**Scripted habits to exploit:**
- **(a) Momentum buyer.** Always buys today's highest-priced runner, visible as buys right after wins. Exploit by pre-empting its buys for scarcity, then dumping once the price mean-reverts. Worth about +20 cash.
- **(b) Nominates its largest holding without checking Clauses,** visible as frequent rejections. Exploit by saving cash and winning Cups uncontested. Worth about +15.

## Tracks served
| track | rating | main reason |
|---|---|---|
| Memory | 3/5 | Use-time combinatorial Clauses over the old raw record; load 1 is only marginally beyond a perfect note |
| Creativity | 4/5 | Five plans, frequent near-equal alternatives |
| Learning | 4/5 | Clear valuation lessons and visible exploitable habits |

## Seat balance
- The first actor alternates daily.
- Cup nomination starts with the day's second actor.
- The game is symmetric, so there is no komi. If self-play shows outside 45–55%, start the second seat with +1 cash.

## Why simple play loses
- **Greedy with a correct posterior** maximises today's purse plus price move. It ignores retirement value, scarcity, tempo, the opponent's dumping and Cup options, so it overbuys short-term favourites.
- **Random play** bleeds round-trip costs of 2 per trade and pays nomination fines.
- **First-legal move** buys the card's first runner every day.

## Closest existing games and how this differs
**Published games:**
- *Long Shot* and *Horse Fever* (horse ownership plus betting).
- *Royal Turf* and *Camel Up* (wagers on pieces moved by dice or by players).
- *Win, Place & Show*.

Those are single-race wagers on movement dice. This design has persistent hidden multi-attribute strengths inferred over hundreds of public scores, shares with linear price impact and retirement settlement, inheritance, and Cups qualified by random predicates over the record.

**Benchmark games:**
- *Stewards' Reel*: players station runners and work the going, and old heats are re-run. This design has none of those; it is a share market.
- *Ferryman's Assay*: there, final seals decide values. Here values emerge continuously and settle per horse.
- *Pairing Night*: players field their own members, not neutral horses.
- *Seedline*: genotype orders are filled. Here pedigree is a side valuation.

## Determinization sampler
**Full view:**
1. Each horse keeps a mask over its 125 attribute states. Each score line ANDs in a precomputed mask for (distance, going, score). There are 3×3×17 masks, updated incrementally.
2. Apply own tips.
3. **Families** (sire, dam, Foal) are disjoint because parents are used once. For each cell (sire Speed, dam Stamina), weight = a(S)·b(T)·c(S,T), where:
   - a(S) is the number of consistent sire states with that Speed;
   - b(T) is the number of consistent dam states with that Stamina;
   - c(S,T) is the number of Foal Mud values consistent with the Foal's runs.
4. Sample one of the 25 cells, then the rest of each horse uniformly among its consistent states. This is exact, because bounded uniform form gives a uniform posterior over consistent states.
5. Opponent tips are drawn uniformly (they do not affect the world). Future chance is sampled at chance nodes.

Cost is about 0.2 ms per sample (about 100 relevant horses drawn from cached lists).

**Subset view:** rebuild the masks from the visible lines only (about 2,000 runs, about 2 ms). Horses with no visible runs get uniform priors. The current prices are ignored as constraints.

## Size estimate
- **Decisions:** about 150 / 490 / 980 / 1,970 by load.
- **Branching:** ≤25 daily (12 buys + ≤12 sells + Pass); nominations ≤9 letters, then ≤12 horses; Cup trading ≤13.
- **Action ids:** about 50 (Buy 12, Sell 12, Claim 4, Cup Buy/Sell 8, letters 8, index 12, Pass).
- **Events:** about 4 log lines per decision.
- **Playout cost:** a load-1 playout has about 2,000 form draws and 500 actions, roughly 15 ms. Load 0 is about 3 ms.

## Risks
1. **Load-1 note compression.** About 8.5 kbit of record vs a 5–8 kbit perfect note, so the summary test may land near 0.55.
2. **The market may reduce to EV ranking.** If Claims and dumping are rarely right, plans collapse. Tune the Claim premium and the price steps.
3. **Cup variance.** Cup purses and the winner's nominator bonus of 5 may be too swingy with only 4 Cups at load 0.

## Mechanics tags
share market; price impact; scarce fixed supply; hidden multi-attribute contestants; noisy bounded public results; inheritance; retirement settlement; random predicate qualification; forced claims; public schedule speculation.
