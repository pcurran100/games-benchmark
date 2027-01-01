# Fairprice Almanac

## Pitch (2 sentences)
Two factors keep hidden standing orders in four goods. A simulated Crier fills those orders mechanically, and at each month's Tithe Day an Assessor draws a predicate over the whole past trade log ("the highest Salt price in Wet rounds on fills of P2's orders, month 3 onward") and auctions a writ that pays that index. Only a player who remembers the raw almanac, and the hard constraints it puts on the rival's hidden prices, can price the writ or the rival's orders.

## Components
- Four goods: Grain, Wool, Salt, Oil. Each has a Quay price track Q running 1–16.
- Per player:
  - a screen and purse (coins, hidden, may go negative);
  - public stock cubes;
  - eight order slots (one ask and one bid per good) that hold face-down price tiles.
- Chance elements (explicit nodes, no physical cards): weather; Crier arrivals (good and side, limit offset, town and quantity); Tithe predicate parts.
- The almanac is the game log.

## Rules
**Setup.** Each Quay price starts at 8. Each player has 40 coins and 2 units of each good, and all order slots are empty. A month is 15 rounds; the game lasts M months (see Load). Player 1 acts in round 1, and the players then alternate rounds, so months alternate their starting player.

**Round.**
1. *Weather* (chance): Wet, Dry or Gale, equally likely.
2. *Arrivals* (chance): A Crier arrivals per round (see Load). Each arrival draws four things:
   - a good and a side (Crier buys or sells); each weather doubles the weight of two pairs: Wet favours Grain-sold and Wool-bought, Dry favours Salt-bought and Grain-bought, Gale favours Oil-bought and Salt-sold;
   - an offset d in {−1,…,4};
   - a town (Tarn, Holm, Brack, Lede, Ferrow, Mott);
   - a quantity, 1 or 2.

   A Crier **buy** has limit Q+d. It takes units one at a time from the lowest player ask at or below the limit whose owner holds the good (ties go to the older order). Failing that, it buys from the Quay at Q if Q ≤ limit. A Crier **sell** has limit Q−d and is symmetric: it takes the highest bid at or above the limit, else sells to the Quay if Q ≥ limit.

   A unit filled by an order trades at that order's price, and Q then moves 1 toward that price. A unit traded with the Quay moves Q by 1 (up if the Crier bought, down if it sold). Orders persist after fills.
3. *Action*: the acting player does exactly one of the following.
   - **Quay trade**: buy 1 unit at Q+1, or sell 1 unit at Q−1 (you need the stock). Q then moves 1 in the trade's direction.
   - **Strike**: trade 1 unit against an opponent order at its price. Against an ask you buy; against a bid you sell and need the stock. The price is announced. Q moves 1 toward it, and the order stays.
   - **Post**: choose a slot, then choose a price from Q−3…Q+3 (clamped to 1–16) or Withdraw. This replaces any order already in that slot.
   - **Pass**.

**Tithe Day** follows every 15th round.
- *Predicate*: chance draws each part of the predicate.
  - Good.
  - Weather: Wet, Dry, Gale or Any.
  - Source: fills of P1's orders, fills of P2's orders, Quay trades by players or the Crier, strikes, or Any.
  - Town: Any with probability ½, otherwise one of the six. A named town matches only Crier trades from that town.
  - A month m among elapsed months, and a mode: m only, m onward, or up to m.
  - A statistic: Mean (rounded down), Highest, Lowest or Last.
- *Index*: I is the statistic over the unit prices of all matching trades. If nothing matches, I is the current Q of the good.
- *Writ auction*: the price p starts at Q−3. The player who did not act in round 15 of the month moves first, and the players then alternate.
  - With no holder yet: **Claim** (you hold at p) or **Yield** (the opponent holds at p).
  - Once there is a holder, the other player may **Raise** (you hold at p+1) or **Yield** (the auction ends).
  - The auction also ends when p reaches Q+6.
- *Settlement*: I is announced. The holder gains 3×(I−p) coins; a negative amount is paid.

**Observations.** Everything is public and logged, with these exceptions:
- Order prices: the log says "P2 posts a Salt bid (Salt at 7)"; only the owner sees the price.
- Coin totals.
- Fill lines name whose order filled but not the price. The owner is told the price privately.

Strike prices and indices are public.

**End.** The game ends after the last Tithe Day. Score = coins + Σ stock × (Q−1). The higher score wins; equal scores are a draw.

## Load parameter
| load | months M | arrivals A | rounds | decisions | history tokens |
|---|---|---|---|---|---|
| 0 | 5 | 2 | 75 | ~130 | ~6k |
| 1 | 12 | 6 | 180 | ~310 | ~31k |
| 2 | 24 | 6 | 360 | ~600 | ~62k |
| 3 | 48 | 6 | 720 | ~1,250 | ~125k |

**Decisions.** The acting player makes 1 decision per round, or 2 when posting (slot, then price), so about 1.5 per round on average. Each Tithe Day adds about 3.5 decisions.

**Tokens per round at load 1** (real-tokenizer estimates, digit-heavy):

| Line | Example | Tokens | Of which chance |
|---|---|---|---|
| Header | "R112 Gale." | 6 | 6 |
| Each of 6 arrival lines | "R112: Crier of Tarn buys 2 Salt, limit 11 — 1 from P2's ask, 1 from Quay at 10; Salt 9→11." | ~22 | ~12 (the rest is the consequence of the players' orders) |
| Action line, plus the owner's private line | | ~24 | 0 |

That totals about 162 tokens per round.

**Load 1 totals.**
- Rounds: 180 × 162 ≈ 29.2k tokens.
- Tithe Days: 12 × ~90 (predicate line ~30, auction lines, result) ≈ 1.1k tokens.
- Total ≈ 30–32k tokens, or about 97 tokens per decision.
- Chance-generated tokens: 180 × (6 + 72) + 12 × 30 ≈ 14.4k, which is **~47%**.

Load 0 has 2 arrivals per round and about 74 tokens per round. Loads 2 and 3 double the months, so the number of trades, order epochs and the month range inside predicates all double.

## Hidden information and chance
- **Each player's hidden state** is its order prices and its coin total. Each order is an *epoch*: it runs from a post until its replacement. One hidden price covers every fill in that epoch, and its candidate set (Q±3 at the post) is public.
- **How an epoch gets uncovered**:
  - Each Crier arrival in that good and side, whether it fills or not, gives a bound. I know my own prices, so each arrival constrains one opponent epoch.
  - The direction Q moves after a fill gives sign(x−Q).
  - A strike reveals x exactly.
  - Tithe indices give coupled sum, maximum and last-value constraints over several epochs.
- **Chance** decides what the Crier reveals and which questions are asked. It does not decide who wins: trading profit and writ edge both come from decisions.

## Market dynamics
- **What moves prices.**
  - Players move Q with Quay trades and strikes.
  - The Crier moves Q by public rules: at the order's price, and after each hidden fill Q moves toward the hidden price.
  - Weather shifts the direction of Crier flow.
- **Hidden valuations and competition.** Standing orders are hidden limit prices. Both players compete for the same Crier flow: the lowest ask wins and ties go to the older order. This produces undercutting on inferred bounds.
- **Inventory.** Stock is needed to sell, and asks die silently while the owner has no stock.
- **Writ auction.** This is a common-value ascending auction with asymmetric private information. Each player knows its own fill prices exactly; the rival's are only bounded. Yielding before any claim is effectively shorting at the floor.
- **Speculation.** Stock is marked at Q−1 at the end, and Crier flow pushes Q.
- **Pricing of information.** Information has a price through the strike. You pay the rival's unknown price for one unit, and the trade re-prices every old fill in that epoch for both players.
- **Zero-sum limits.** There are no gains from trade between the players, so every strike is a bet that one side expects to win from bounds. The Crier is the simulated third side, driven by public rules. It supplies all real profit (spread capture) and all the memory (its arrivals constrain hidden orders).
- **Why prices do not collapse.** Random limits, weather-dependent flow, one-turn posting and the stock constraints stop any single "ask Q+1" equilibrium. An ask at Q+1 wins priority but earns little, and the rival's hidden price determines whether it gets filled at all.
- **Hard constraints a sampler sees**: fills and non-fills, movements of Q, strike prices and indices.

## Why it is strategically deep
**Competing uses of each action.**
- Market-making (posting) earns Crier spread and builds a private-information edge for the writs.
- Striking takes profit, denies the rival its writ edge, and frees Crier priority.
- Quay trades restock and set up Last and Mean statistics.

**Tensions.**
- A high ask earns more per fill but fills less, and Q moving toward it leaks sign information.
- Re-posting resets the rival's bounds, but it costs a turn and surrenders the tie priority of an old order.
- Holding stock feeds asks and the final mark, but ties up the single action you get per turn.

**Reading the opponent.** This is done from mechanical bounds, not bids: where their Salt ask can be, given 40 rounds of Crier arrivals since they posted it.

## What a player must remember
1. **Every trade's attributes**: good, side, weather, source, town, month, order within the month, and price or epoch. They appear anywhere in the game and are queried at any later Tithe Day, up to ~30k tokens later at load 1. Forgetting them means misestimating I by 1–3 points, which costs about 3–9 coins per writ.
2. **Each opponent epoch**: its post round, the Quay price at the post, and every arrival since then in that good and side. This is used for undercutting and strikes, often 50–150 rounds later. The position shows only that the slot is occupied.
3. **Strike prices**, which retroactively price all earlier fills of that epoch. An old fill line changes meaning long after it was logged.
4. **Past indices**, as coupled constraints that are re-used when a new predicate overlaps them.

**Two kinds of memory decision.**
- *Writ auction*: Claim, Raise or Yield, from an index estimate.
- *Order placement and strikes*: which slot, at what price, and whether to strike.
- A third, weaker use is restocking, choosing which good to hold.

**Re-observation.** An epoch price is seen exactly only through a costly strike, at most one per turn. Old trades are never re-displayed.

**The position does not show** past trades or prices, weather or town history, tithe results, opponent order prices or post times, or the opponent's purse.

## Questions drawn at use time
At load 1's last Tithe the predicate space is 4 goods × 4 weathers × 5 sources × 7 towns × 12 months × 3 modes × 4 statistics = **161,280** predicates. At load 3 it is 645k. Across 12 Tithe Days the possible question sequences are astronomically many.

**Why no small table of answers exists.**
- The conjunction crosses five attributes with prefix, suffix and point windows.
- Highest, Lowest and Last are not additive. Last needs the order within each cell.
- The sufficient statistic is essentially the per-trade list.
- Fills of the opponent's orders have no fixed value. Their meaning changes after later strikes and indices, so a verdict table written at logging time is wrong later.

## Non-derivable record and the 1,000-token note
**Count at load 1.**

| Item | Bits per round |
|---|---|
| 6 arrivals × (good and side ≈2.9 + offset 2.6 + town and quantity 3.6), ×0.85 still relevant | 46 |
| Fill attribution, a hidden-state observation (~1 bit × 6) | 6 |
| Weather | 1.6 |
| Actions | ~4.5 |

This gives ≈58 bits per round × 180 rounds ≈ 10.4 kbit. Adding own order prices (0.3k), strike prices (0.2k) and indices (0.25k) brings the total to **≈11 kbit at load 1, ≈22 kbit at load 2 and ≈44 kbit at load 3**. Quay prices are not counted, because they are derivable by replay.

*Honest verdict:* load 1 falls about 25% short of the 15 kbit target. It is still about 1.4–2× a dense note's 5–8 kbit. Raising A to 8 with terser lines would reach about 14k but push chance tokens to about 55%.

**The best note.** Cell aggregates (count, sum, maximum, minimum, last) over good × source × month fit in about 1,000 tokens. Keeping weather as well would need about 1,750 numbers, which is too many. So the note drops weather and town, and keeps only coarse bounds for opponent epochs.
- About 87% of predicates name a specific weather or town.
- Those indices are then estimated at ±1.5–2.5 points.
- Expected loss ≈ 12 × 0.87 × 1.5 × 3 ≈ 45 coins, plus worse undercuts. Typical margins between equal players are about ±20 coins.
- The record is per-trade and re-interpreted later, not a current-state table.

## Memory value under a uniform opponent model
All memory value comes from mechanical facts:
- fills and non-fills against hidden orders under public limits;
- the directions Q moves;
- strike prices;
- indices;
- public trade attributes.

None of it depends on reading bids.

## Reference player and the value of information
- **The writ auction suits IS-MCTS.** It samples epoch prices consistently and computes I exactly in each world, so the auction is valued correctly.
- **Strikes** are credited for their trade profit and their Crier-priority effect. Their revelation value is not credited, because the price is already fixed inside a sampled world. This is a modest gap: strikes are mostly worth it on profit alone.
- **Concealment** (posting at uninformative prices, re-posting to reset bounds) is invisible to search and makes up an estimated ~15% of skill.
- **A better reference player is not needed.** A rollout policy that posts and strikes is needed for horizon.

## Creativity: competing plans and the strategy book
**Plans.**
- (a) Market-maker: wide asks and bids.
- (b) Auditor: strike the rival's loosely bounded orders and fight for priority.
- (c) Speculator: stockpile goods whose flow favours buys, and trade at the Quay before a Tithe Day.
- (d) Specialist: concentrate on two goods to own the information in their writs.

**Typical open positions.**
- Undercutting the rival's Salt ask (bound Q+1..Q+3) at Q+1, striking it, and posting a Wool bid are all roughly equal.
- In the auction, Claim and Yield are equal when the estimate ≈ p.

**Book principles, each with a case where it is wrong.**
1. *Undercut the rival's bound by 1.* It is wrong when the epoch is old and the bound loose, or when your stock is 1.
2. *Strike orders whose bound lies below Q.* It is wrong when the rival's fills in that epoch don't fall in any likely window, so you just pay them.
3. *Re-post after a strike.* It is wrong when Crier flow for that good is adverse for the next weathers; withdrawing is better.
4. *In the auction, yield once E[I] < p+1.* It is wrong when you are first actor at the floor and the source is your own fills: Claim, because the rival overestimates.
5. *Keep 2+ stock in every good.* It is wrong late, when Q is falling and the final mark makes stock worth less.

## Learning: skill curve and records
**What novices get wrong.** They never post, missing about 60% of income, and they bid writs on the last few months only.

**Lessons from 3–10 games.** These transfer because the weather table and the rules are fixed:
- the value of priority;
- which statistics swing (Highest and Lowest are dominated by outliers);
- that strikes re-price history.

**Records.** A load-0 record is about 4–6k tokens, or about 3.5k in compact codes.

**Two fixed habits a scripted opponent could have, and how to exploit them.**

| Habit | How it shows in records | Exploit | Gain |
|---|---|---|---|
| Always asks at Q+2 and never re-posts | Strikes reveal "+2" | Undercut at Q+1 and price its fills exactly | ~25 coins |
| Raises until p = Q, then yields | Auction lines end at Q | Raise just past Q when E[I] > Q; yield early otherwise | ~15 coins |

## Tracks served
- **Memory: 4/5.** Per-trade, re-interpreted log and combinatorial predicates, but load 1 reaches only about 11 kbit.
- **Creativity: 3/5.** Four plans, with a risk that posting dominates.
- **Learning: 4/5.** Clear lessons and scriptable habits.

## Seat balance
The 15-round months alternate the starting player and the Tithe starter, and the final round alternates too. No komi is used. The expected first-seat share is 48–52%, to be measured.

## Why simple play loses
A greedy player with a correct posterior never posts, because posting scores 0 immediately, and it avoids Quay trades, which lose 2 on the mark. It loses the entire Crier spread and keeps only its auction play. A random player and "first legal move" mis-post and leak money on strikes.

## Closest existing games and how this differs
- **Figgie** has an order book between players and hidden counts. Here there are no hidden counts: settlement is over predicates drawn on the past trade log, with a Crier filling hidden orders.
- **Stockpile** uses insider price information. Here there is no lot bidding and no price cards.
- **Pit** is negotiation-driven; this game has no negotiation.
- **Benchmark games:**
  - Crossways Almanac has pledges on traffic counts. Here the core is hidden limit orders and auctioned index writs.
  - Millrace Writs and Chartwire use cut-and-choose or take-or-give quotes. Here the auction is ascending and binding.
  - Ferryman's Assay and Brinebill have hidden final values. Here nothing hidden sets final value.

## Determinization sampler
**Full-history view.**
1. Forward-filter each opponent epoch's 7-value mask through the log. Each arrival, movement of Q and strike is a unary AND-mask. This is incremental at O(1) per event.
2. Treat the Tithe constraints as factors over their epochs.
3. Split epochs into connected components. Enumerate small components exactly (≤20k combinations). For larger ones, use DP over the Mean sum plus local rejection.
4. Sample future chance from the public distributions.

This costs about 0.2 ms per sample.

**Subset view** (present only, last 8k tokens, or a summary). Legality depends only on the current position. Forgotten trades are regenerated by forward simulation from the arrival distribution, with a uniform order model, around the Quay prices last known. Inventory consistency is not enforced, because it does not affect the future. The cost is similar.

## Size estimate
- **Decisions**: about 130, 310, 600 and 1,250 at loads 0–3.
- **Branching**: 2–25, with 8 post prices.
- **Action ids**: about 36.
- **Events per decision**: about 5.
- **Playout**: about 5k steps, or about 25 ms at load 1 and about 5 ms at load 0.

## Risks
1. At load 1 the record (about 11 kbit) may still be summarisable enough to pass the 0.60 summary test only narrowly.
2. An undercut war may collapse to one obvious post, which would reduce the number of open positions.
3. Mean-type Tithe coupling may make samples slow in long games, and search may under-value strikes.

## Mechanics tags
hidden limit orders; simulated order flow; index writs; predicate settlement; ascending binding auction; price impact; inventory mark-to-market; retroactive re-pricing; combinatorial recall.
