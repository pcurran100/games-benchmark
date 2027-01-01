# Clovewharf

## Pitch (2 sentences)
Two spice factors bid for incoming cargo lots and secretly consign crates to a wharf. Each spice's price moves by a demand law whose hidden thirst and rebound stay fixed for the whole match, so a factor's notebook of past price moves slowly turns into a working model of the market and of the rival's stock.

## Components
- **Regime tiles (one set per match):** four Thirst tiles valued 0, 1, 2 and 3, and four Rebound tiles valued 1 or 2. They are placed face-down under the four spices: Pepper, Clove, Mace and Cassia.
- **Crates:** a bag of 40 crates, 10 of each spice.
- **Reserve:** 8 crates, 2 of each spice.
- **Price track:** runs 1–12, with one marker per spice.
- **Fair deck:** five card types (Pepper, Clove, Mace, Cassia, Calm), drawn with replacement.
- **Coins and screens:** coins, two closed purses, and two crate screens.

## Rules
**Match.** Before the first game, the Thirst tiles are shuffled face-down under the spices. Each spice also gets a random Rebound tile face-down. No one looks at any of these tiles until the match ends. A match is a series of games, typically 6–10.

**Setup (each game).**
- Each price marker starts at 5, 6 or 7, chosen at random.
- Each player secretly draws 3 crates and puts 10 coins in a closed purse.
- The Opener is random in game 1 and then alternates between games. Within a game, the Opener also alternates each season.

**Season (8 per game).**
1. **Fair.** Draw a Fair card. If it names a spice, that spice gets +2 Demand this season.
2. **Lot.** Draw 3 crates.
   - Crate A is face-up.
   - The Opener privately sees crate B.
   - The Responder privately sees crate C.
3. **Auction.** The bid starts at 0. Starting with the Opener, players alternate, choosing Raise 2, Raise 4 or Drop. A new bid may not exceed 16 or the bidder's purse.
   - If a player Drops after at least one Raise, the other player wins the lot. The winner pays their bid to the bank, takes all three crates and sees them.
   - If both players Drop before any Raise, the lot is **Dumped**: it is revealed and enters this season's settlement as unowned supply.
4. **Market.** The auction winner acts first; if the lot was Dumped, the Opener acts first. Players alternate turns. On each turn a player takes one action:
   - **Consign** one held crate face-down. The table hears "consigns a crate"; the spice stays secret.
   - **Buy** one Reserve crate at its current price. This is public.
   - **Close**: take no more actions this season.

   Each player may take at most 3 actions per season. Closed players are skipped. The Market ends when both players are done.
5. **Settlement.** For each spice:
   - Demand = Thirst + Fair bonus.
   - Net = consigned + dumped − bought.
   - If Net > Demand, the price falls by (Net − Demand).
   - If Net = Demand, the price is unchanged.
   - If Net < Demand, the price rises by Rebound.
   - Prices are clamped to 1–12. The new prices are announced.
   - Each consigned crate pays its owner the new price, secretly into their purse. Consigned and dumped crates leave play.

**Observations.** Each player sees:
- all public events (Fair cards, face-up crates, bids, Buys, consign counts, prices, Dumps);
- their own crates, purse and privately seen lot crates;
- the number of crates behind the rival's screen.

**End.** After season 8, each held crate scores half its spice's price, rounded down. Score = purse + crate value. The higher score wins. If tied, the player who paid less at auction wins; if still tied, the game is a draw. The match length bounds each game at 8 × (9 auction + 6 market) = 120 decisions.

## Hidden information and chance
- **Hidden from both players (match-fixed):** the Thirst permutation (24 options) and the Rebound bits (16 options), giving 384 possible regimes.
- **Hidden from the rival:**
  - each player's opening crates;
  - the lot crate each player privately saw;
  - the spice of every consignment;
  - each purse.
- **Chance:** starting prices, Fair cards and bag draws. These mostly decide what each player gets to see. Value is decided by timing and volume against a demand law both players share.

## Market dynamics
**What moves prices.** Every price moves only through settlement, and both players' actions feed that settlement:
- Consigning a crate pushes its spice toward glut.
- Buying from the Reserve pushes it toward rebound.
- Refusing a lot can force a Dump, which gluts the spices in that lot.

Because all crates of a spice in one season are paid the same post-settlement price, players compete for the same buyers. My third Mace crate lowers the price of your Mace crate too.

**Hidden valuations.** Lot value depends on several things the rival cannot see:
- the crate you privately saw;
- your existing stock (a fourth Clove crate is worth far less to a heavy Clove holder);
- your current belief about each spice's Thirst.

**Speculation.**
- Buying a rising, low-supply spice from the Reserve to sell later.
- Holding crates to sell on a Fair spike.
- Deliberately consigning into the rival's spice to crash it, at a cost to yourself.

**Inventories and settlement.** Leftover crates score only at half price, so stock has to be worked out through the market over time.

**Pricing of information.** There are no paid peeks. Information comes as a by-product of actions that have their own value:
- winning a lot shows you its crates;
- every settlement turns hidden consignments into public price moves.

**Structural limits of two-player zero-sum.** Players never trade with each other, because there are no gains from trade. Instead:
- The two players interact through a shared demand curve (my sale lowers your price), through the auction (the lot goes to whoever values it more given private crates and stock), and through what each can read from settlements.
- The third side is bank demand set by public rules from the hidden regime and the Fair deck. It is not filler: every settlement line is an equation the players must reason about.
- Prices do not settle into one equilibrium because the regime changes every match, stocks are hidden, Fair cards move demand, and spices nobody holds keep rising until someone is tempted to supply them.

**Hard constraints a sampler sees.** For each spice in each season:
- a price drop of k means Net = Demand + k exactly;
- no change means Net = Demand exactly;
- a rise means Net ≤ Demand − 1 and also reveals that spice's Rebound;
- clamped prices give inequalities instead of equalities.

Further hard facts:
- the rival's consign count each season;
- public Buys and Dumps;
- the composition of the bag;
- every crate seen in lots;
- the rival's highest bid, which is at most its purse, and so bounds its hidden earlier income.

## Why it is strategically deep
Every consignment is a bet on four things at once: the spice's unknown Thirst, the rival's simultaneous hidden sales, the Fair card, and the end-of-game value of holding instead.

- **Auction tension.** Bidding trades purse, which counts as score, against crates whose value depends on how quickly the market can absorb them. Winning a lot also gives you information the rival lacks.
- **Two-way inference.** Each settlement line ties the regime and the rival's stock together. Good players run two inferences at once: once Thirst is known, price drops reveal the rival's spices; once the rival's spices are known, price drops reveal Thirst.
- **Tempo.** Selling a spice before the rival dumps it is worth a great deal. So is starving a spice so it rebounds for your later sales.
- **Within-game arc.** Purse limits and the half-value endgame give each game an opening, middle and end.

## Competing plans and room for creativity
1. **Volume factor.** Win lots and sell steadily into high-Thirst spices, accepting thin margins.
2. **Squeeze.** Buy the Reserve of a spice, hold it while it rebounds, and sell into a Fair spike. This works especially well for spices with Rebound 2.
3. **Lean purse.** Concede expensive lots, sell the opening hand into spices the rival lacks, and win on coins.
4. **Spoiler.** Consign into the rival's main spice the season before its planned sale, accepting a small loss to crash a large holding.

**Typical open positions.**
- With two crates of a Thirst-2 spice and one of a rising spice, consigning both Thirst-2 crates now and holding the riser for the Fair deck are close in value. Consigning the riser while closing early is also close. Consigning a Thirst-0 crate is clearly bad.
- In the auction, Raise 2 (to deny the lot) and Drop (to let the rival overpay) are often equal. The deciding factor is whether the rival's likely stock makes this lot a glut for them.

**Where strong players deviate from obvious principles.**
- Selling into a known Thirst-0 spice when the rival is about to dump it anyway.
- Forcing a Dump to crash the rival's spice.
- Buying a spice they intend to sell next season.

## What a strategy book would say
1. **"Sell volume only into high-Thirst spices."**
   Exception: when you know the rival is out of a low-Thirst spice and a Fair card names it, two crates sell cleanly.
2. **"Value a lot at about the sum of half-prices, plus your private crate."**
   Exception: if the lot's face-up crate is your own main spice, its marginal value can be near zero. Let the rival take it.
3. **"Never consign into the rival's spice."**
   Exception: when you are exiting that spice anyway, selling first gets the higher price.
4. **"Keep purse for the auction cap late in the game."**
   Exception: late lots can only be held at half price, so late purse often buys nothing. Spend early.
5. **"Buy Reserve crates of a spice nobody holds."**
   Exception: if its Rebound is 1 and its Thirst is 0, the price barely moves while the coins are gone.
6. **"Read price drops as the rival's sales."**
   Exception: early in a match the regime is unknown, and this reading misattributes demand to the rival.
7. **"Hold through to the reckoning when a price is at 12."**
   Exception: if the rival also holds that spice, a last-season race to consign can crash it.

## Learnable structure and skill curve
**First-time mistakes.**
- Treating the current price as the sale price, ignoring the glut that one's own crates cause.
- Overpaying for lots, which can cost 5–10 points a game.
- Selling three crates of the Thirst-0 spice in a single season.
- Ending the game with half-value stock.
- Ignoring Fair timing.

**What 3–10 games teach.**
- **Match-specific:** a growing estimate of each spice's Thirst and Rebound, accumulated from the equalities and inequalities in earlier records.
- **General, transferring across matches:**
  - lot valuation that accounts for absorption;
  - not selling the same spice as the rival in the same season;
  - spending the purse before the late game;
  - tracking the rival's stock through settlement lines.

**Why records help.**
- One record (about 2,500 tokens) lists, for each season: the Fair card, crates seen, bids, actions, the price change for each spice, and your own proceeds.
- From your own exact consignments and the rival's consign counts, each record narrows the possible regimes. Three records typically pin Thirst down completely; a single game usually cannot.
- The fixed opponent forgets the regime between games, but the learner can keep it. This gives a measurable edge that grows over the match.

**Why the rules alone don't give the lessons away.** The regime is never shown, and the cost of absorption only becomes clear by watching settlements.

**How to measure improvement.**
- Score margin per game against a fixed IS-MCTS opponent across a match.
- Number of games needed to reach a 50% win rate.
- Ablations: the same learner with full records, with self-written notes, and with no history.

## Exploitable opponent styles
- **Fixed-cap bidder.** This opponent drops as soon as the bid exceeds 2 × the face-up crate's price.
  - *How it shows in records:* every auction line where it dropped.
  - *Exploit:* raise to just below its cap when you don't want the lot, or win lots for exactly cap + 2. Estimated gain is about +0.12.
- **Front-loader.** This opponent consigns all its stock in its first actions every season.
  - *How it shows in records:* its consign counts track its holdings, and price drops follow the lots it won.
  - *Exploit:* sell the spices of the lots it won one season earlier, and avoid buying lots it will flood. Estimated gain is about +0.1–0.15.

## Reference player and the value of information
The reference player is plain IS-MCTS with the constraint sampler described below. It starts each game with a uniform prior over regimes, which makes it a fixed, non-learning baseline. A stronger "match-aware" variant can additionally condition on the hard constraints from earlier games' public records.

Information shows up for search through mechanical outcomes it can evaluate:
- **Lot crates** are won for their sale value; seeing them is a free side effect.
- **Settlement lines** cut down the sampled regimes and rival stocks. In those samples, future price moves follow, so better-informed consignment timing directly raises simulated scores.

No action is worth taking purely to gain information.

## Tracks served
- **Learning: 5/5.** The regime persists across games, each record constrains it, the lessons are general, and the opponents' habits are visible in records.
- **Creativity: 3/5.** There are four distinct plans and many equal-value consign/hold choices. Auction decisions are often near-binary.
- **Memory: 3/5.** A natural long form exists: a match of many games on the same regime, about 25k tokens per 10 games. Old settlement lines stay relevant to identifying the regime.

## Seat balance
- The Opener alternates each season (4 seasons each) and between games.
- The auction winner acts first in the market, which means they move with less information.
- Private lot crates are symmetric between Opener and Responder.
- A 40–60% first-seat result is expected. Tuning options are the purse sizes and who acts first after a Dump.

## Why simple play loses
**Greedy one-move lookahead** fails in three ways:
- It consigns at the shown price without anticipating the rival's hidden sales into the same spice.
- It bids up to the lot's immediate value, ignoring the half-value endgame and absorption.
- It never uses Buys to set up a squeeze, or spoiler consignments.

**Random and first-legal players** fail too: they dump crates into the Thirst-0 spice and drop or overpay arbitrarily.

## Closest existing games and how this differs
- **Stockpile:** private glimpses of lots plus price movement. However, Stockpile's prices move by dealt forecast cards. Here, prices come out of both players' hidden consignments against a demand law that persists across the match, and each lot is a single alternating auction.
- **Black Friday / Wall Street-style games:** prices move by player sales, but there are no shares and no hidden regime.
- **Ferryman's Assay:** final values come from assay seals rather than a persistent demand law.
- **Slag Ledger:** a falling-price engine-builder, not a demand-law market.
- **Brackwater Almanac:** fixed species landings learned by setting nets. Clovewharf instead has a demand-elasticity regime that both players' trades probe, with inference coupled to the rival's hidden stock.

## Determinization sampler
For the observing player:
1. **Enumerate regimes.** For each of the 384 regimes, compute per season and per spice the feasible range of the rival's consignments. Exact drops give a point value; rises give an upper bound. Then subtract the observer's own consignments, Dumps and Buys.
2. **Count completions.** Run a DP over seasons. The state is the rival's per-spice holdings, with unknown crates (opening hand and unseen lot crates, at most 11) weighted hypergeometrically from the bag. It counts completions that match the rival's consign counts and never consign more crates than the rival holds.
3. **Sample.** Draw a regime by its count, then draw the crate identities and consignment splits backward.
4. **Purse check.** Compute the rival's purse from the sampled sales and check it against the rival's highest bids. On failure, resample that single sample; it is rare.

## Size estimate
| Item | Estimate |
|---|---|
| Decisions per game | about 80 typical, at most 120 |
| Branching | auction 2–3; market up to 9 |
| Distinct action ids | 12 (Raise 2, Raise 4, Drop, Consign ×4, Buy ×4, Close) plus chance outcomes |
| Random playout cost | under 1 ms |
| Record size | about 150 lines, about 2,500 tokens |

## Risks
- **Regime resolves too fast within a game**, which would shrink the edge from match memory. Tuning levers: Thirst range, Fair frequency, clamps.
- **Regime resolves too slowly** for 6–10 games. Tuning lever: allow more consignments per season.
- **Price inflation in spices nobody holds** could make every game end with all prices at 12.
- **Auction phase may fall short of the 20% open-position target.**
- **Weighting the sampler DP correctly** needs careful testing.

## Mechanics tags
hidden market regime fixed across match; endogenous price ladder; hidden consignment; ascending auction with private lot glimpses; speculation and reserve buying; settlement equations as hard constraints; inventory reckoning; match-level learning
