# Saltwake

## Pitch
Two salt factors trade carts along a ring of twelve towns. Every unit traded sends a price wave rolling outward and returns as an inverted echo many turns later, so each price on the board is the sum of hundreds of old footprints. Crown writs drawn mid-game buy salt at the price a town showed on a random past turn, or pay whoever traded most in a freshly drawn slice of history, so the whole market record stays live until the end.

## Components
- A ring of 12 town price tracks.
- 2 factor pawns.
- 4 letter tiles per player, each written with a limit price.
- Salt cubes kept behind screens.
- Coins.
- A writ generator (chance draws).

## Rules
**Map and setup.** Twelve towns form a ring: Arl, Brack, Cope, Dun, Ebb, Fell, Gorse, Hythe, Isle, Jarrow, Kell, Lune. Lune links back to Arl. Distance is the fewest steps around the ring.
- Every price starts at 15.
- Each player has 120 coins (public), a pawn (P1 at Arl, P2 at Gorse) and 4 letters.
- Chance deals each player 6 salt, one unit at a time, each to a uniformly random town. Only the owner sees their own salt.

**Footprints.** Every unit bought (f = +1) or sold (f = −1) at town X during turn t, by anyone, leaves a footprint.
- At X it changes the price by f at once, lasting to the end of session t+5.
- It adds f to towns at distance 1 during sessions t+1…t+6, and to towns at distance 2 during t+2…t+7 (the **wave**).
- It adds −f to X during sessions t+E…t+E+5 (the **echo**; E depends on load).
- Price = 15 + active footprints, clamped to 2–28 for trading and display.
- Units trade one at a time, each after its own footprint. A buyer of 3 at price p pays (p+1)+(p+2)+(p+3); a seller of 3 receives (p−1)+(p−2)+(p−3).

**Turns.** Players alternate; P1 takes turn 1; there are N turns (set by load). The active player takes one action, then session t runs. "Z" means your pawn's town or a town adjacent to it.
- **Buy 3** at Z (you must afford it).
- **Sell up to 3** at Z (you must hold at least 1 there).
- **Post** a letter face down at your pawn's town. You may have at most one letter per town and at most 4 out. Choose a buy limit of current price −1, −3 or −5, or a sell limit of +1, +3 or +5. The tile records the absolute limit.
- **Recall** your letter at your pawn's town.
- **Move** your pawn 1 or 2 towns either way.
- **Rest.**

**Session t.**
1. *Guild.* At each town chance draws −1, 0 or +1 with equal odds. A +1 becomes 0 where the price is 22 or more; a −1 becomes 0 where it is 8 or less. Each nonzero draw is a one-unit Guild trade and leaves a footprint.
2. *Letters*, in ring order from Arl:
   - A buy letter fills when its town's price is at most its limit and its owner can pay.
   - A sell letter fills when the price is at least its limit and its owner holds salt there.
   - A filled letter trades 3 units (a sell: up to 3) at market, is revealed and is discarded.
3. *Assize.* After turns 21, 42, 63, … a writ is drawn. It resolves at the end of the session 10 turns later.

**Writs.** Each type has probability ½; all parameters are uniform.
- **Levy (T, r)**, where r is an earlier turn. At resolution the Crown buys up to 6 salt from each player, taking from T first and then its two neighbours. It pays, per unit, the price T showed after session r. That price is announced only at resolution; the units bought are announced then too.
- **Tithe (buy or sell; T; radius 0–2; start turn a; channel: actions, letters or both).** At resolution, the game announces each player's units bought (or sold) through that channel at towns within the radius of T during turns a through resolution. The higher count takes 12 coins from the other (or all they have).

**End.** After session N, all salt is sold to the Crown at its town's price; letters vanish. The player with more coins wins; P2 adds a komi of 3 (tuned). Equal totals are a draw.

**Observation.** Everything is public — actions, Guild draws, fills, post-session prices, writs and results — except:
- the initial deal (owner only);
- the limits of face-down letters (owner only).

The position shows:
- current prices, coins and pawns;
- where face-down letters lie;
- the active writ and the turn number;
- your own salt and your own letters.

Nothing else is shown.

## Load parameter
| load | turns N = decisions | E (echo delay) | writs |
|---|---|---|---|
| 0 | 110 | 40 | 5 |
| 1 | 370 | 120 | 17 |
| 2 | 740 | 240 | 35 |
| 3 | 1,480 | 480 | 70 |

**Tokens per turn (approximate):**

| Line | Example | Tokens |
|---|---|---|
| Action | "T57: P1 buys 3 at Cope for 15, 16, 17." | 14 |
| Guild | "T57 guild buys at Arl, Dun, Hythe, Kell; sells at Cope, Fell, Isle, Lune." | 24 (chance) |
| Prices | "T57 prices: Arl 15, Brack 13, …" | 36 |
| Fills | one line of ~18 tokens, about 0.6 per turn | 11 |
| Writs | a draw plus a result (~55 tokens) every 21 turns | 3 |
| **Total** | | **≈ 88** |

- Every decision produces ≈ 88 tokens of log (the requirement is at least 60).
- **History length:**
  - load 0 ≈ 9.7k tokens;
  - load 1 ≈ 32.5k;
  - load 2 ≈ 65k;
  - load 3 ≈ 130k.
- **Chance-generated share:** the Guild lines plus writ draws come to ≈ 25 of 88 tokens, about 29%. Even if price lines count as half chance, the share is about 49%.
- **What grows with load, beyond length:**
  - The echo reaches E turns back, so the relevant flow window grows from 46 to 486 turns.
  - Writ lookback spans the whole past.
  - More letters are alive, with older posting prices.

## Hidden information and chance
**Hidden items.**
- Each player's initial 6-salt deal. It is revealed by the opponent's sells (a sell of fewer than 3 units reveals the exact holding), by Levy counts, and by letters that should have filled but did not.
- Letter limits. Each limit is one of 6 candidates relative to the posting price, which is public but old. The candidates are pruned by every session in which the price crossed a limit without a fill.

**Chance.** Chance generates the Guild flows, the deal and the writ parameters. It mostly decides what is known and which history gets asked about. Who wins depends on trading, positioning and memory.

## Market dynamics
**What moves prices.** Three sources move prices:
- Player trades.
- Letter fills.
- A simulated Guild: mean-reverting noise traders whose distribution and reversion rule are public.

**Impact and spread.** Because every unit is priced after its own footprint, a round trip at one town loses 3 per unit unless something else moved the price meanwhile. Profit comes only from:
- waves made by others (including the opponent's);
- predictable echoes;
- Guild reversion;
- the fixed prices of Levies.

**Speculation.** A buy today lifts five towns for about 6 turns and depresses its origin E turns later. Old flows therefore forecast future prices.

**Inventories and settlement.** Salt cannot be carted; it leaves a town only by being sold. Levies and the final settlement convert holdings at rule-set prices.

**Letters** are hidden standing orders that fill mechanically. Information about them is bought only as a by-product of trading. Pushing a price through a suspected limit costs impact, reveals the letter, and hands its owner a fill at a moment you chose.

**Two-player zero-sum limits.** The players never trade with each other, so there are no gains from trade between them. The game is a contest over shared external liquidity with strong externalities:
- My buy creates a wave the opponent, who moves next, can sell into.
- A Levy turns both players into rival buyers or rival evacuators at the same three towns, each pushing the price against the other.

**Why prices do not settle.** Guild noise, echoes of hundreds of old trades, mean reversion, and writ-driven rushes keep prices from collapsing to a single equilibrium.

**Hard constraints a sampler sees:**
- all prints;
- sell sizes;
- Levy counts;
- fill reveals;
- non-fill price paths;
- the rule-determined price history.

## Why it is strategically deep
- **Tempo versus liquidity.** Moving the pawn earns nothing now but unlocks a Levy or a Tithe town. Trading now is immediate but leaves a wave the opponent harvests on their next turn.
- **Racing.** In a high-price Levy, whoever buys first buys cheaper. Buying too early exposes the stock to Guild drift and to the echo. In a low-price Levy, whoever evacuates first gets the better price.
- **Letters.**
  - Posting a letter earns passively from Guild reversion and from the opponent's waves.
  - But the opponent can trigger it when an echo slump is due.
  - A sell letter at a town where you hold nothing is a free bluff, but it occupies a tile.
- **Long speculation.** Buys made E turns before the end create settlement-time slumps at their origin. Used against towns where the opponent is known to hold salt, this denies value. Used carelessly, it sinks your own holdings.
- **Reading the opponent.** This comes only through hard facts: revealed holdings, revealed limits, and pruned candidate limits.

## What a player must remember
| Fact | Appears | Used | Gap at load 1 |
|---|---|---|---|
| Old price of T at turn r | every session | Levy, drawn later | mean ~14k tokens, up to 30k |
| Guild and player flows 120–126 turns ago | each session | echo forecast for trades, letters, holdings | ~10.5k |
| Own and opponent prints (town, side, channel, turn) | each turn | Tithe counts for a fresh predicate | up to 30k |
| Opponent holdings pinned by early sells and Levy counts | sporadic | denial targeting, Levy races, settlement | 20–30k |
| Posting price of each live opponent letter, and the path since | at posting | letter limits, trigger decisions | up to 10k |

**Decisions memory informs:**
- *Where to go and what to hold:* pawn moves, evacuation, settlement placement.
- *Whether to buy or sell now, and where:* echo forecasts, Tithe chases.
- *Which letter limit to post, and whether to trigger an opponent's letter.*

**What the position hides.** The position never shows:
- past prices or flows;
- who traded what;
- active footprints or the echo schedule;
- opponent holdings;
- opponent posting prices;
- your own trade history.

**Re-observation.** A past price is never re-shown. Opponent holdings are re-exposed only by sells or Levies.

**Cost of forgetting.**
- Misreading a Levy costs roughly 6 units × 4–8 = 24–48 coins.
- Misjudging a Tithe costs a 24-coin swing.
- Ignoring the echo costs about 3 per unit traded into it.

## Questions drawn at use time
Writs are drawn at the Assize, not in advance.

**Levy questions.** There are 12 × (turns so far) possible prices to ask about: about 4,400 at load 1 and 17,700 at load 3.

**Tithe questions.** The predicate varies over side (2) × centre (12) × radius (3) × channel (3) × start turn (up to N). That is about 80k at load 1 and 320k at load 3. Each predicate combines who, what, where, when and how.

**Later play matters.** Tithes count trades made during the notice period. Levies buy what is held at resolution. Echoes land on whoever holds salt then.

**No small answer table exists.** A per-entry verdict table does not work, because the answer is a count over an arbitrary rectangle of (town, time, side, channel). The old-price table holds 4,400 entries, each determined by dozens of flows.

## Non-derivable record and the 1,000-token note
**Counting at load 1.**
- Guild flows: 370 sessions × 12 towns × ~1.5 bits ≈ 6.7 kbit.
- Player decisions: 370 × ~3.7 bits ≈ 1.4 kbit.
- Writ draws, the deal and revealed limits: ≈ 0.5 kbit.
- Total: **≈ 8.6 kbit** at load 1, ≈ 17 kbit at load 2, ≈ 34 kbit at load 3.

Price lines are derivable from these and are not counted. Almost all of the record is reachable by some question.

**Honest caveat.** This falls short of the ~15 kbit target at load 1, because of a structural ceiling:
- at most 500 decisions of at most 4.6 bits each;
- chance tokens at most 50%;
- readable chance lines carry ≈ 0.8 bits per token.

**Best note (~6 kbit, dense).**
- *Kept:*
  - the player print log (~2 kbit), which answers Tithes exactly;
  - the echo queue (46 turns × 12 towns ≈ 0.9 kbit);
  - the holdings and letter posterior (~0.3 kbit);
  - per-town old prices coarsened to blocks (~2 kbit).
- *Lost:* exact old prices, which are needed by every Levy (~17 per game) when the old and current prices are within ±3. Estimated result: full memory beats this note at about 0.58–0.62.
- *Realistic summarisers* fall far below dense coding.

## Memory value under a uniform opponent model
Every memory fact is mechanical:
- prints, Guild flows and rule-computed prices;
- sell sizes;
- Levy counts;
- revealed limits;
- price paths that rule out candidate limits.

No inference relies on reading intent from bids.

## Reference player and the value of information
**Information as a by-product.** Information arrives through trades with their own value: a sell reveals holdings; triggering a letter both reveals it and moves coins. There is no pure information purchase.

**Where search sees memory.** Inside a sampled world:
- exact old prices fix each Levy's payoff;
- exact flows fix the echo forecast;
- exact limits fix fill outcomes.

All of these are mechanical values that search credits. The full-history sampler therefore plays visibly better than forgetful samplers.

**Concealment.** Bluff letters and limit choice account for an estimated ≤10–15% of skill, which search cannot see. Guided IS-MCTS should suffice.

## Creativity: competing plans and the strategy book
**Plans.**
1. *Levy hunter:* stays liquid and mobile.
2. *Letter grid:* farms reversion and the opponent's waves.
3. *Wave and echo rider:* sells into waves and trades known echoes.
4. *Tithe racer.*
5. *Settlement saboteur:* plants echoes timed to land near the end.

**Open positions.**
- During a Levy at 21 with the market at 16, three moves are about equal: step toward T, buy at an adjacent neighbour now, or post a −1 buy letter.
- In a quiet phase, three moves are about equal: sell into the opponent's fresh wave, post a sell letter at a town with a rising echo, or pre-position for the next Assize.

**Book principles, and when each is wrong.**
1. *"Never buy where a heavy-buy echo lands within 6 turns."* Wrong when a Levy pays a fixed old price there, or when the units win a Tithe.
2. *"Sell into the opponent's wave next turn."* Wrong when it exposes holdings ahead of a low Levy, or when an echo rise is about to extend the wave.
3. *"Post buy letters at −3 where reversion lifts prices."* Wrong when the opponent can cheaply trigger it just before an echo slump.
4. *"Chase a Levy only if the old price beats the market by 3 or more."* Wrong when your existing holdings already fill the cap of 6. Then you should sell elsewhere into the opponent's rush.
5. *"Trigger opponent letters to learn their limits."* Wrong when memory has already pinned the limit, or when the fill hands them salt before a rich Levy.

## Learning: skill curve and records
**Novice errors:**
- round-tripping (−3 per unit);
- ignoring echoes;
- chasing every Levy;
- letters that get triggered;
- salt left where final echoes land.

Together these cost tens of coins each. Wave and echo arithmetic, impact cost and Levy valuation transfer across deals, because the rules are fixed and only the flows change.

**Records.** A full load-0 record is ≈ 9.7k tokens. A digest keeps actions, fills, writs and prices every 10 turns, and drops Guild and price lines; it is ≈ 3.5k tokens.

**Fixed opponent habits a scripted opponent could have.**
- *It chases every Levy with its cash.* Records show it moving and buying after every writ. Exploit: pre-buy nearby, sell into its rush, and let it overpay on low Levies. Gain about 20–40 per Levy.
- *It never sells in the last 12 turns.* Settlement lines reveal its holdings. Exploit: buy at its towns E turns before the end so echoes sink its stock, or sell-wave those towns late.

## Tracks served
- **Memory 3/5:** old prices, the echo and Tithe rectangles require long recall. The bits fall below target at load 1.
- **Creativity 4/5:** five plans stay viable late, and tempo trade-offs open many positions.
- **Learning 4/5:** clear, transferable arithmetic lessons, and the habits are visible in records.

## Seat balance
- Turns alternate.
- Assizes after odd turns 21k alternate which player responds first.
- P2 acts last; a komi of about 3 is tuned to a 48–52% win rate.
- Draws are rare.

## Why simple play loses
**Greedy with a correct posterior.** Greedy values holdings at current prices, so it scores every trade as −impact and mostly rests. It never moves toward writs or plants echoes. It loses to players who harvest reversion, waves and Levies.

**Random play** pays the round-trip cost and strands salt.

**Always-first-legal** buys until broke.

## Closest existing games and how this differs
**Published games.**
- *Brass:* its market tracks shift with use, but there is no spatial propagation, delayed echo or hidden limit orders.
- *Pick-up-and-deliver goods games:* their demand is static.
- Saltwake's engine follows market-microstructure propagator models, a concept with no game counterpart.

**Benchmark games.**
- *Ferryman's Assay:* has price impact, but value is decided by hidden seals. Here values are public sums of spatially spread footprints.
- *Quill & Docket:* card showing that nudges a price, with hearings ruled against today's price. Here the question is an old network price or a trade-count rectangle.
- *Brinebill* and *Monsoon Forwards:* no propagating prices.

## Determinization sampler
**Hidden variables:** the opponent's initial counts c_X (summing to 6), the opponent's letter limits (6 candidates each), and future chance.

**Procedure.**
1. **Per-town weights.** For each town, maintain incrementally:
   - sell constraints: holding ≥ 1, or exactly k when fewer than 3 were sold;
   - letter feasibility: a sell candidate is feasible iff the holding was 0 in every session where the price met the limit; a buy candidate iff price or cash blocked it.

   From these, compute w_X(c) = multinomial prior × consistency × Π feasible-candidate counts.
2. **Levy factors.** Each Levy count is a factor on three consecutive towns.
3. **Ring DP.** Cut the ring by enumerating (c_Arl, c_Brack), then run a DP over (running total, last two counts).
   - The DP costs ≈ 5 ms per decision.
   - Each backward sample, plus uniform limits, costs ≈ 50 µs.
4. **Future chance** is drawn from public distributions.

**Forgetful views.** Events outside the remembered subset are treated as unknown:
- Missing flows and prints are sampled from the prior, then adjusted by flips to match current prices.
- Holdings are sampled from constraints inside the window.
- Facts in a summary become constraints.

This is approximate, at ≈ 1 ms per sample.

## Size estimate
- **Decisions:** 110 / 370 / 740 / 1,480.
- **Branching:** 5–18, about 12 on average.
- **Action ids:** 18 player ids, plus about 60 chance ids, all under 150.
- **Events:** ≈ 4 lines per decision.
- **Playout:** ≈ 60 µs per turn using incremental schedule arrays. That is ≈ 22 ms at load 1 and ≈ 7 ms at load 0.

## Risks
1. **Note compressibility.** At load 1 the record (~8.6 kbit) is near note capacity, so the gap against a summary may be below 0.60.
2. **Noise.** Guild noise or Levy positional luck may swamp skill. This needs amplitude and cap tuning.
3. **Degenerate passivity.** Letter farming or passive play could dominate if reversion pays too much. Playout speed in Python is also tight.

## Mechanics tags
price-impact propagation, delayed echo, network market, hidden limit orders, inventory settlement, Crown buyback at historical price, majority over drawn history rectangle, simulated mean-reverting demand, pawn reach
