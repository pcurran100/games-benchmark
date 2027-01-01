# Wildcat Assize

## Pitch (2 sentences)
Two wildcatters bid in open auctions for leases on a hidden oil field, and every well publicly lifts random barrels from its own plot and its neighbours, so each lift is both income and evidence about the field. Periodic assizes draw a random court writ over the raw lift history. Every barrel a player lifted from a plot inside the writ's band, rows, window and kind must be handed in kind to whoever holds that plot today, so old lifts are re-priced by who owns the land now.

## Components
- Field of 4 rows (A–D) × L columns. Each plot has a hidden grade from 0 to 3.
- Lease markers, each showing its expiry season.
- Two screened tanks (cap 250 barrels each), coins, a terminal price index I from 1 to 12, and writ cards.
- Public schedule of the seasons in which writs are announced.

## Rules
**Setup.** Chance gives each plot a hidden grade, plot by plot: P(0, 1, 2, 3) = 0.15, 0.35, 0.30, 0.20. Each player privately learns the grades of K random plots (cores). Each player starts with 500 coins and an empty tank. I = 5.

**Seasons** run from 1 to S. The leader is P1 in odd seasons and P2 in even seasons.

1. **Weather (chance, public).** Three draws: the flow axis (N–S or E–W), a demand shock (−1, 0 or +1) and a depth D (30, 40, …, 90).
2. **Writ (announcement seasons only; chance, public).** The writ names:
   - a column band (first column, width 3–6);
   - rows (A–B, C–D or all);
   - a window of past seasons (first season, length 4–12);
   - a kind: own, neighbour or any.

   The card stays face up and sits 3 seasons later.
3. **Auction.** This step is skipped if there is no free tract.
   - The leader nominates; if the leader already holds M leases, the other player nominates instead. A tract is two free, horizontally adjacent plots. The nominator names the row, then the left column, then an opening price from {0, 50, 100, 200, 350, 550, 800} that they can afford.
   - Starting with the non-nominator, players alternately raise by 50, 150 or 400 (affordable) or pass. A player at the cap must pass.
   - A pass is final. The other player wins at the standing price and pays it to the bank.
   - The winner places a lease marker showing expiry season s+T. They also privately learn the grade of one random plot in the tract's two columns.
4. **Lifting (public).** Every leased plot is a well.
   - Each well lifts from its own plot ("own") and from each existing neighbour along the flow axis ("neighbour").
   - A lift from a plot of grade g yields a uniformly random 0–4g barrels into the well holder's tank.
   - Barrels above 250 are spilled. Every lift and spill is announced.
5. **Market.** The non-leader, then the leader, sells 0, 10, 20, 40, 60, 90, 130 or all of their barrels.
   - The j-th barrel sold this season (both players counted together) earns max(0, I + shock − ⌊(j−1)/D⌋).
   - Then I rises by 1 if the total sold is below 2D, and falls by 1 if it is above 4D (I stays within 1–12).
6. **Sitting.** This step happens only when a writ sits this season. For each plot x in the writ's band and rows, and each player Z who does not hold x now:
   - Z delivers, from Z's tank, every barrel that Z's wells lifted from x during the window, counting lifts of the writ's kind. Delivery goes to x's current holder, or to the bank if x is free.
   - Each barrel Z cannot deliver costs Z 2·I coins, paid the same way. Coins may go negative.
   - Each plot's settlement is announced.
7. **Expiry.** Leases expiring this season are removed.

**Information.** Everything is announced to both players except each player's cores. Tanks sit behind screens, but their contents follow from announced events.

**End.** After season S, a final market is held: the non-leader, then the leader, sells their whole tank at base I−2 with the usual depth slippage. The player with more coins wins; equal coins is a draw.

## Load parameter
| | L | S | T | M | K | writs | decisions | history tokens |
|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 16 | 6 | 4 | 3 | 3 (sit 8, 12, 16) | ~120 | ~4k |
| 1 | 16 | 66 | 14 | 8 | 5 | 8 (every 7) | ~495 | ~31k |
| 2 | 24 | 132 | 15 | 8 | 7 | 18 | ~990 | ~62k |
| 3 | 32 | 264 | 15 | 8 | 9 | 37 | ~1,980 | ~125k |

**Decisions per season** ≈ 7.5: row, column, opening, about 2.5 raises, and 2 sales.

**Tokens per season at load 1:**

| Item | Tokens |
|---|---|
| Lift lines: 2 players × (8 header + ~12.5 wells × ~10 tokens per entry, e.g. "B7 5 [B6 0, B8 7];") | ≈ 266 |
| Weather | 14 |
| Auction lines | ≈ 62 |
| Sales | 24 |
| Index and expiry | 16 |
| **Total** | **≈ 382** |

- Load 1 total: 382 × 66 = 25.2k, plus 8 sittings × ~280 = 2.2k, plus setup, plus real-tokenizer overhead on digit-heavy lines ≈ **31k**.
- Tokens per decision: 31k / 495 ≈ 63.

What grows with load: seasons, field width, cores and writ count. Wells stay at about 25, so the field gets sparser and windows reach further back. The volume of lifts that matter doubles with each load.

**Chance share.**
- By token attribution, about 27%: about 75 tokens of lift digits, weather, cores and writ draws out of 382.
- The lift lines exist because of lease choices; only the amount digits are drawn.
- **Honest caveat:** if whole lift lines are counted as chance-generated, the share is about 77%. See Risks.

## Hidden information and chance
- **Hidden to both players:** the plot grades.
- **Hidden to one player:** each player's own cores, gained at setup and as a by-product of winning a lease.
- **Gradually uncovered:** lift amounts constrain grades hard. Seeing an amount a proves g ≥ ⌈a/4⌉, and the likelihood of a is 1/(4g+1). Neighbour lifts read plots nobody holds.
- **Chance:** flows, depth, shocks, lift amounts and writs.
- **Chance decides what players know more than who wins:**
  - Each player lifts about 1,600 times per game, so lift noise averages out.
  - Writ outcomes are fully determined by the visible predicate and by past play.

## Market dynamics
- **Auctions against hidden valuations.**
  - A tract's value combines several things: expected lifts over the term (from the posterior on its grades and its neighbours'), the player's cores, and the writ swing.
  - The writ swing works like this. If I win plot x before a sitting, the rival owes me its lifts from x, and my own lifts from x stop being owed. The two players' valuations of the same tract therefore differ by public-but-forgotten facts and by private cores.
  - Prices paid feed the opponent's cash constraint, so they matter later.
- **Price impact from both players.** Slippage within the season and index drift between seasons are driven by both players' sales. The second seller sees the first seller's fill.
- **Speculation and inventory.**
  - Hold barrels to sell after the index rises, or ahead of a sitting to cover deliveries, since each shortfall costs 2I.
  - Or dump before the rival does: the rival will receive in-kind barrels at a sitting and must sell into the same depth.
- **Settlement.** Sittings are in-kind transfers between players, and the final sale carries slippage.
- **Third side.** The terminal (demand by public rule) and the bank (lease payments, deliveries on free plots) are simulated. Depth and shock change every season's sale decision. Bank deliveries make lapsed plots dangerous.
- **Zero-sum limits.** The players never trade directly; every transfer between them is a sitting or a pre-emptive purchase. Each side expects to win a purchase because their exposures differ (different past lifts) and their information differs (cores). Prices do not settle at one equilibrium, because tract values swing with each newly drawn writ and with the index.
- **Hard facts the sampler sees:** lift amounts, auction winners and prices, fills, the index, sitting settlements and spills. None of them requires reading intent.

## Why it is strategically deep
- **Tension: barrels versus exposure.** A neighbour well next to a rival's rich plot earns barrels, but creates exposure if the rival still holds that plot at a sitting whose writ covers those seasons.
- **Tension: lapsed tracts.** A lapsed tract becomes a liability to its former holder if the rival buys it. Bidding for your own old ground is defensive.
- **Tension: cash.** Spending cash to flip a writ swing leaves you poor for the next auction.
- **Tension: inventory.** Selling now earns money but leaves you short at a sitting. Holding earns nothing and risks a spill or a falling index.
- **Reading the opponent:**
  - its cash (it cannot outbid what it lacks);
  - its tank (derived from the log), which shows whether it can deliver;
  - its exposure, which shows which nominations it must contest.

## What a player must remember
1. **Every lift:** season, well holder, plot and kind, and the amount.
   - First possible use: the next writ covering that season. That can be 3 to 63 seasons later, i.e. up to about 30k tokens at load 1 and about 120k at load 3.
   - Lift amounts are unique chance draws and are never re-observed.
2. **Lease history.** Lapsed markers vanish from the table; only current markers show.
3. **Field evidence.** All lifts ever made from a plot, especially plots that are now free or held by the rival, plus your own cores. A grade is re-observed only if someone holds an adjacent well.
4. **The rival's tank level.**

Decisions memory informs:
- **(a) Auctions:** which tract to nominate, the opening price, and when to stop raising. These depend on the exposure and claims of each plot under the pending writ and on the grade posterior.
- **(b) Sales:** how many barrels to keep to cover deliveries, and when the rival will be forced to dump or will lack barrels.

**Cost of forgetting:**
- At one sitting, an exposure error of ±100 barrels costs about 500–1,000 coins, roughly 1–2 seasons of income.
- Forgotten field evidence means overpaying for dry tracts or giving away rich ones.

**What the current position does NOT show:** past leases, past lifts, past prices and depths, settled writs, the rival's tank, and the grades of any plot not in your own cores.

## Questions drawn at use time
Each writ is a predicate drawn by chance at its announcement.

**Size of the predicate space at load 1** (mid-to-late game):

| Component | Options |
|---|---|
| Band | ~58 |
| Rows | 3 |
| Window (start × length) | ~450 |
| Kind | 3 |
| **Total per writ** | **≈ 235k** |

- The answer also depends on who holds each plot at the sitting, which is decided by auctions after the announcement.
- So the only sufficient statistic is lifts kept per season, per plot, per lifter and per kind, i.e. essentially the raw record.
- Arbitrary windows defeat block aggregation. No per-entry verdict table works: a lift's meaning (owed, cancelled, or owed to the bank) is fixed only by later title.

## Non-derivable record and the 1,000-token note
**Counting at load 1:**
- **Lifts:** ≈ 62 per season × 66 seasons = 4,100.
- **Entropy per lift** under 0–4g:

  | Grade | Prior | Entropy |
  |---|---|---|
  | g = 0 | 0.15 | 0 bits |
  | g = 1 | 0.35 | 2.3 bits |
  | g = 2 | 0.30 | 3.2 bits |
  | g = 3 | 0.20 | 3.7 bits |
  | **Weighted average** | | **≈ 2.5 bits** |

- Raw lift entropy: 4,100 × 2.5 ≈ 10.2 kbit.
- Subtract about 10%: lifts after the last announcement, and own-lifts on plots certain to stay with their lifter. That leaves ≈ 9.2 kbit.
- Add the lease record (66 × 7 bits ≈ 0.46k) and flows (0.13k).

**Totals:** about **9.8 kbit at load 1**, about **19.5 kbit at load 2** and about **39 kbit at load 3**.

A naive count (items × facts × bits) would claim about 70 kbit; I do not count that. **Load 1 is below the 15 kbit target.**

**The best 1,000-token note:**
- Field posterior table: about 150 tokens.
- Pending-writ exposure per plot and lifter: about 100 tokens.
- Rival tank and cash: about 20 tokens.
- With the remaining ~700 tokens, per-plot, per-lifter, per-kind lift sums over roughly 6 time slices. Dense hex coding of 9.8 kbit alone would need over 1,000 tokens.
- **What it drops:** within-slice timing. Future writ windows cut slices at arbitrary seasons, so exposure estimates carry errors of about ±25%.
- **Honest assessment:** a perfect dense summariser loses only modestly at load 1 (my estimate is 0.55–0.60 win rate for full memory). A readable LLM note loses clearly. Loads 2–3 pass comfortably.

## Memory value under a uniform opponent model
All memory value rests on hard facts:
- chance lift amounts;
- binding auction outcomes (who won, at what price);
- fills and the index;
- spills;
- deterministic sitting arithmetic.

Bids matter only through who won and the cash they cost. Nothing depends on interpreting intent.

## Reference player and the value of information
- **Can guided IS-MCTS play this?** Yes.
  - Sitting arithmetic, auctions, the index and shortfalls are all mechanical inside simulations.
  - Future writs are sampled, so the search values claims and exposures in expectation.
- **Where information comes from:** only as a by-product. A lease brings barrels plus a core; a neighbour lift reads adjacent plots. Nothing is bought purely for information.
- **What search cannot credit:** exploration value (learning grades for later auctions). Within a sample the grades are fixed. This is about 10% of skill.
- **Concealment and signalling:** under 5% (nominations near your own cores).
- **Better reference player needed?** Not required.

## Creativity: competing plans and the strategy book
**Plans:**
1. **Prospector.** Lease unexplored ground near your cores cheaply; harvest the information edge.
2. **Claim jumper.** Buy plots the rival lifted heavily just before sittings, and buy back your own lapsed ground.
3. **Tank baron.** Run deep inventory, sell into high-depth seasons, and let the rival's post-sitting dumps crash the index.
4. **Starver.** Bid rival-needed tracts up to drain its cash before a big sitting.

**Typical open positions:**
- The leader before a sitting must choose between a claim tract (a swing of about 400) and a rich unexplored tract (expected about 400 in lifts).
- A seller must choose between selling 40 now at I = 8 and holding 90 to cover exposure.
- A bidder must choose between raising +150 and passing so that a cash-poor rival overpays.

**Book principles, and where each is wrong:**
1. *Never sell more than 2D in a season.* Wrong before you receive a big delivery, or when I = 12.
2. *Keep a buffer equal to your pending exposure.* Wrong when you will probably win the exposed plots, or when 2I is below your slippage loss.
3. *Avoid tracts bordering rich rival plots.* Wrong when the rival's lease lapses before any remaining window could cover the seasons.
4. *Bid up to the expected remaining lifts plus the writ swing.* Wrong when the rival is at the lease cap or broke.
5. *Nominate near your cores.* Wrong once old neighbour lifts have already revealed those grades publicly.

## Learning: skill curve and records
**First-time errors:**
- dumping the whole tank every season (index collapse; about −30% revenue);
- ignoring writs (shortfalls at 2I);
- valuing tracts by their last lift.

**Lessons from 3–10 games that transfer across deals:**
- the index and slippage rhythm;
- lapsed ground is a liability;
- neighbour wells create exposure;
- cash timing before sittings.

These transfer because the rules and the economy are identical across deals; only the field differs.

**Load-0 record:** 16 seasons × ~225 tokens + 3 sittings ≈ 4.1k tokens. It shows sales against the index, auction prices, and settlements.

**Fixed opponent habits a scripted opponent could have:**
- **(a) "Sells the whole tank whenever I ≥ 7."** Visible in the records as large sales at high index. Exploit: sell first or hold until the dump recovers, worth about +8% revenue.
- **(b) "Never keeps a buffer."** Visible as repeated shortfall payments. Exploit: buy its exposed plots, since each missing barrel pays 2I.

## Tracks served
- **Memory: 3/5.** Exposure needs the raw lift record with arbitrary windows and later title; load 1 is borderline against a perfect note.
- **Creativity: 4/5.** Four plans stay viable to the end, and auction-versus-inventory trade-offs produce many near-equal choices.
- **Learning: 4/5.** Clear economic lessons transfer between deals, and opponent habits are visible in the records.

## Seat balance
- The leader role alternates every season, and S is even.
- The nominator's advantage alternates with it.
- Sittings fall every 7 seasons, so their leader parity alternates.
- Komi of 0–100 coins, to be tuned in self-play toward 40–60%.

## Why simple play loses
- **Greedy (with a correct posterior):** sells everything at once into slippage, values tracts by lifts alone, ignores sittings, and pays 2I shortfalls.
- **First legal move:** nominates row A at 0, passes, and never sells. It spills at 250 barrels and ends with a final dump under slippage.
- **Random play:** overpays in auctions and dumps randomly.

## Closest existing games and how this differs
- **Minesweeper:** neighbour readings, but here readings are random lifts on auctioned land, and nobody deduces the field to "solve" it.
- **Crude: The Oil Game** and resource-market tracks: price impact from sales, but no hidden field and no retroactive title.
- **Benchmark games:**
  - *Stainwater* re-runs old water events at court; here, current title re-prices raw production, with in-kind settlement feeding the market.
  - *Firn Line* and *Umbra Vintage*: edge claims and line surveys, versus leased wells here.
  - *Tallyrot*: line sums.
  - *Brackwater Almanac*: knowledge carried across a match.
  - *Leat Assize*: unsealed noise.
  - *Ferryman's Assay*: assay seals, with no spatial field.

## Determinization sampler
- **Full view.**
  - Per plot, maintain incrementally the lift count and maximum amount. The posterior is ∝ prior × [max ≤ 4g] × (4g+1)^−count; own cores fix the grade exactly.
  - Draw grades independently: 64 categorical draws, about 60 µs.
  - The rival's cores affect only its policy, so they are not sampled. The rival's tank is derived exactly.
  - Future chance is drawn from the prior.
- **Subset view (present only, last 8k tokens, or a note).**
  - Grades come from the remembered lifts and own cores only.
  - Forgotten seasons: flows are drawn uniformly.
  - Forgotten leases: one uniform free tract per season with a uniform winner, consistent with current markers (start = expiry − T) and with the caps.
  - Forgotten lifts are drawn given the sampled grades. The rival's tank is recomputed from the sampled history.
  - Note-stated slice sums are matched by local resampling within each cell.
  - Cost: about 3–4 ms at load 1.

## Size estimate
- **Decisions:** ~120 / 495 / 990 / 1,980 at loads 0–3.
- **Branching:** 2–16. At L ≥ 24 the column choice is split into a block of 8, then a column.
- **Action ids:** about 57.
- **Events:** about 4 lines per decision.
- **Playout cost:**
  - Load 1: 66 seasons × ~120 operations ≈ 15 ms.
  - Load 0: about 2 ms.

## Risks
1. **Bits:** load 1 has about 9.8 kbit, which is borderline against a perfect dense note.
2. **Chance share:** strict accounting of lift lines puts the chance share above 50%.
3. **Tuning:** writ swings or the hoard/dump economy may dominate play if prices, depth and the 2I penalty are mistuned.

## Mechanics tags
Open ascending auction; hidden spatial field; neighbour lift readings; leases with expiry; price index with slippage; inventory speculation; retroactive in-kind settlement; combinatorial writs; cash constraint.
