# Remnant Court

## Pitch (2 sentences)
Two salvors bid for wrecks. Each salvor has privately sounded a different tile of every wreck. They land the cargo against a tight action budget and sell it into an Exchange whose prices both players crash and the tide restores, while an Admiralty Court resells abandoned remnants at a price set by a public rule. Naive play loses in three predictable ways: winning every auction you value most, buying remnants because they look cheap, and dumping cargo first.

## Components
- **27 cargo tiles.** For each of Brass, Rum and Silk there are seven tiles holding 1, 1, 2, 2, 3, 3 and 4 crates. There are also 3 Silt tiles (empty) and 3 Hulk tiles.
- **8 wreck berths, W1–W8**, each with slots a, b and c.
- **The Deep**, which holds the 3 unused tiles.
- **Three Exchange price tracks** running from 1 to 7.
- **Coins.**

## Rules
**Setup.** Shuffle the tiles. Deal three face-down to each wreck (slots a, b, c). The last three form the Deep, which no one sees until the end. North privately views every slot a and South every slot b; slots c are unseen. Publish each wreck's **Manifest**, which is its number of goods tiles. Each player takes 20 coins, and every price starts at 5. North leads odd rounds and South leads even rounds.

**Round r (1–8)**
1. **Derelict sale**, if any derelict exists (see below).
2. **Auction of Wr.**
   - The price starts at 2 + Manifest. The leader, then the other player, may **Bid** at that price or **Pass**. If both pass, Wr is scrapped: its tiles are revealed and removed.
   - After a Bid, the players alternate, starting with the non-high-bidder. Each turn they either **Raise** by 1, 2 or 4 (becoming high bidder) or **Drop**, in which case the high bidder wins at the current price.
   - You may not bid beyond your coins, and you may not bid while you hold three **open wrecks** (owned wrecks with unlanded tiles).
   - The winner pays the bank and privately views all three tiles.
3. **Work.** Each player takes two actions, alternating, starting with the player who did not win Wr. The actions are:
   - **Land:** choose an open wreck you own, then one of its unlanded tiles, and reveal it. Goods become crates on your public quay. Silt is discarded. A Hulk is discarded and costs you 3 coins.
   - **Sell:** choose a good and 1–3 of your crates of it. They sell one at a time: each earns the current price, then that price falls by 1 (minimum 1).
   - **Abandon** (rounds 1–7 only): choose an open wreck you own that still holds an unlanded Hulk. It becomes a derelict.
   - **Pass.**
4. **Tide.** Every price rises by 1, to a maximum of 7.

**Derelict sale.** Derelicts are sold in the order they were abandoned.
- The price is announced as 2 coins per goods tile still unlanded in the derelict. The abandoner's opponent may **Accept** if they have the coins and fewer than three open wrecks.
- **Accept:** the buyer pays that price to the abandoner, takes the wreck and views its tiles. A derelict cannot be abandoned again.
- **Decline:** the derelict's unlanded tiles are revealed and removed, and the abandoner pays 2 coins per Hulk among them.

**Closing Tide.** After round 8, each player takes three more actions (Land, Sell or Pass only), alternating, North first.

**End and scoring.**
- Reveal all tiles. Score = coins + 1 per unsold crate − 4 per unlanded Hulk in wrecks you own.
- The higher score wins; equal scores are a draw.
- Coins go negative only through Hulk costs, and a player with negative coins cannot bid.
- The game is finite: there are 8 auctions, at most 7 derelict sales and 22 work actions per player. Raises strictly increase the price and are capped by coins.

**Observations.** You see your own soundings, all tiles of wrecks you won, and every public event: bids, landings, sales, prices, quays, coins and reveals.

## Hidden information and chance
The only chance is the initial shuffle. It decides who knows what:
- my slot of every wreck;
- the opponent's slot;
- the unseen slot c;
- the Deep;
- later, each owner's full knowledge of their own wrecks.

Hidden information unfolds through landings, scraps, declined derelicts and the final reveal. Both players bid on the same wrecks, so a good deal favours no one in particular. Skill decides who converts it.

## Market dynamics
**Auctions on common values against hidden valuations.** A wreck is worth the same to both players up to tempo and glut. Each player sees one third of it, and the opening price is set publicly from hidden contents (2 + Manifest). In a two-bidder ascending auction you win exactly when the opponent's sounding pointed lower than yours. Bidding your unconditional estimate is therefore cursed whenever your own sounding is weak. The search player feels this mechanically: in determinized rollouts the opponent drops when its sampled tile is poor, so the wrecks search wins in rollouts are the poor ones.

**Inventories and price impact.** Every sale walks the price down crate by crate, and the tide adds +1 per round as public demand. The first seller of a good captures its price, while a patient seller waits for recovery and risks being dumped on. Quays are public, but each owner's unlanded future supply is hidden. Speculation means estimating the opponent's pipeline from Manifests, soundings and pool counts.

**Adverse selection with an informed seller.** A derelict's price is fixed by a public rule (2 × remaining goods tiles), and the rules guarantee it contains a Hulk. The seller saw every tile and landed the best ones first, so "cheap" remnants are cheap for a reason. The buyer's counterweights are hard facts: their own sounding (if still unlanded in it), the remaining pool, and whether the seller was publicly short of actions.

**Structural honesty.**
- The two players never gain jointly. Money paid at auction goes to the bank.
- The only player-to-player transfer is the derelict sale, where an informed seller meets a buyer with partial information. Price-pushing in auctions is a pure transfer of cost onto the rival.
- The third side, the wreck supply and the Exchange demand, is public and rule-driven. It creates decisions rather than filler: every sale changes what the next sale earns, and every tide changes when it pays to sell.

**Why prices do not collapse.**
- Auction prices depend on two private soundings, cash, berths and remaining tempo.
- Exchange prices are pushed by both players' timing.

**Hard constraints the sampler sees:**
- Manifest counts per wreck.
- My soundings.
- Every revealed tile and Hulk fee.
- The Hulk guarantee in each derelict.
- The fixed 27-tile pool composition.
- Ownership and berth counts.

## Why it is strategically deep
Every player has 22 work actions against up to 24 tiles, so winning a wreck also commits future tempo. Cash is both score and bidding power, so selling early funds bids but leaves the price low.

A single action trades off three things at once:
- landing (tempo and information leak);
- selling (racing the tide and the rival's dump);
- abandoning (offloading a Hulk at the risk of feeding the rival a bargain).

Auctions add more pressures:
- conditional valuation;
- price-pushing;
- jump bids that test the rival's budget;
- berth denial (a rival with three open wrecks cannot bid).

Values are correlated: winning a Silk-heavy wreck devalues the Silk you already hold.

## Competing plans and room for creativity
1. **Volume salvor.** Win early wrecks at shaded prices, land fast and sell into fresh 5–7 prices before the rival's supply lands.
2. **Cornering speculator.** Concentrate on one good, hold crates through the rival's dumps and sell after tides. Bid hard only for wrecks rich in that good.
3. **Banker and pusher.** Win few wrecks, push the rival's prices up, keep coins (coins are points), and buy late wrecks and derelicts the rival cannot work.
4. **Remnant dealer.** Buy Hulk-bearing wrecks, land the goods and abandon the remnant to collect 2 coins per goods tile. Each Hulk is kept as an option to abandon.

**Typical open positions.**
- In a work turn with Rum at 6, the choices "sell 2 Rum now" and "land the Silk-3 to beat the rival's visible Silk pipeline" are close, while "pass" is clearly bad.
- At the auction price of your shaded value, Raise+1 (win) and Drop (bank coins, gain first work action) are close.
- A derelict with your own sounded Brass-3 still inside makes Accept and Decline close.

**Deviations from principle.**
- Overbid when the rival is berth-full, because winning then carries no adverse news.
- Keep an unlanded Hulk deliberately, because it is your licence to abandon later.

## What a strategy book would say
1. **Bid as if the rival's sounding equals yours.** This is wrong when the Manifest and pool counts pin the rival's tile (Manifest 3, all Silt and Hulks already revealed). It is also wrong when the rival cannot bid (broke or holding three open wrecks), because then winning tells you nothing.
2. **Never win a wreck you cannot land.** Count your remaining actions. The exception is buying to deny the rival a Silk glut that would crash your corner, and then abandoning the remnant.
3. **Sell before the rival's pipeline lands.** When the rival is publicly tempo-starved, its supply cannot arrive, so wait for two tides instead.
4. **Decline derelicts.** Accept when your own big unlanded sounding is inside, when the abandoner's open tiles outnumbered their remaining actions (a forced sale, not a selective one), or when the pool shows the only Hulk left is the guaranteed one.
5. **Land Hulks early (−3 rather than −4).** The exception is when you want to keep the abandon option for a wreck whose remaining goods you may not have time to land.
6. **Push the rival on wrecks they need.** Do not push when your own sounding is strong and their cash allows a jump of 4 that you would regret covering.
7. **Hoard cash for the late, uncontested wrecks.** This fails when the rival has also saved cash, because late wrecks then go dear and the Closing Tide gives too few actions to land them.

## Learnable structure and skill curve
**First-game mistakes and their cost.**
- Bidding "my tile + average": this wins weak-sounding wrecks at a loss of roughly 3–6 coins each.
- Winning four or more wrecks and leaving goods and Hulks unlanded (−4 each).
- Selling all three crates into one price.
- Selling after the rival's visible dump.
- Accepting cheap derelicts holding small goods and the Hulk.

**Lessons from 3–10 games.**
- Shade bids, in proportion to how weak your sounding is.
- Budget tempo at about 2.5–3 tiles per wreck.
- Split sales across tides.
- Track the rival's open-tile count to time dumps.
- Treat abandonments as selected except when they are forced.

**Why they transfer.** These lessons are about the mechanism, not about any one deal, so they apply to every shuffle.

**What a record shows.** A record ends with a settlement table. Each wreck line shows the winner, the price, all three tiles marked by who had sounded them, and the realized net value. The winner's curse shows up as a column of negative nets on wrecks won with low soundings. Sales lines show price paths, so dumps that came too late are visible.

**Record size.** About 2,500–3,500 tokens, and compressible to a roughly 400-token settlement table.

**Why the rules alone don't teach it.** The rules state only the mechanics. Conditional valuation, tempo arithmetic and the selection in landing order are emergent.

**Measurement.** Score margin per game against a fixed medium IS-MCTS player, the number of games needed to reach 50% wins, and tokens spent. A further comparison measures whether carried settlement tables cut the number of games needed.

## Exploitable opponent styles
- **Dumper.** It sells the maximum of any good as soon as it holds 2 or more crates. Its records show sales directly after landings. Exploit: sell ahead of its visible landings, or hold through its dump for two tides. Estimated gain is about +0.15.
- **Bargain taker.** It accepts any derelict priced at 4 or less. Its records show accepted remnants settling negative. Exploit: deliberately abandon Hulk remnants that contain one small goods tile. Estimated gain is +3–6 coins per instance, about +0.15.
- **Unshaded bidder.** It caps its bids at its own tile + 5. Its end reveals show the cap. Exploit: push it to cap − 1 whenever your own sounding is weak.

## Reference player and the value of information
Plain IS-MCTS with the exact constraint sampler suffices for auctions and selling. The winner's curse and dump races emerge in forward simulation because rollout opponents act on their sampled tiles.

The one weakness is derelict acceptance. A uniform sampler ignores the seller's choice of landing order. The rule guaranteeing a Hulk captures most of the effect mechanically, but I recommend a light behaviour-aware reweighting for that single decision: weight samples by the rollout policy's likelihood of the observed landings.

There are no paid peeks. Information arrives as a by-product of winning (full view of the wreck) and of landing, and its value shows in later sales and auctions that search sees.

## Tracks served
- **Learning: 4.** There is a crisp, record-visible skill curve built on lessons that transfer between deals.
- **Creativity: 3.** There are four viable plans, and the book's principles have exceptions a strong player can spot from hard facts.
- **Memory: 2.** The history of about 3k tokens is short, and Manifests and soundings stay relevant throughout, but there is no natural long form.

## Seat balance
- The leader role alternates by round, four rounds each.
- The auction loser acts first in Work, which gives them dump priority.
- North starts the Closing Tide, which offsets South leading round 8.
- If self-play shows imbalance, tune with a ±1 starting-coin compensation.

## Why simple play loses
- **Greedy one-move play** treats a bid as an immediate cost, so it buys almost nothing. It also dumps every crate at once and never waits for a tide.
- **Random play** wins wrecks it cannot land and pays Hulk penalties.
- **First-legal play** always passes.

None of these should exceed 35%. Depth comes from conditional bidding, tempo planning and sale timing across 8–9 interacting rounds.

## Closest existing games and how this differs
- **Modern Art and Ra.** These are open auctions where value comes from later public demand. Here the value is common and split between private soundings, so the winner's curse is structural, and the auction feeds a tempo-limited landing pipeline.
- **Hab & Gut.** Players move share prices there; here prices move by crate-by-crate sale impact plus a public tide, with no hidden price cards.
- **Akerlof-style lemons classroom games.** These have no auctions, tempo or speculation.
- **Benchmark neighbours.**
  - *Ferryman's Assay*: values there come from hidden seals; there are no common-value auctions and no resale of remnants by an informed seller.
  - *Brinebill*: player-to-player slab trading and a dryness chain; here there is no trading of slabs.
  - *Chartwire*: chosen take-or-give quotes; here derelict prices are fixed by rule.
  - *Fogbar Pilots*: no sum-overshoot structure here.

## Determinization sampler
The unknown slots are: the opponent's sounded slots, slots c, the Deep, unlanded tiles in the opponent's wrecks and unrevealed remnants.

1. For each wreck, compute the goods quota q_w among its unknown slots (Manifest minus known goods). The Deep's quota is whatever goods remain.
2. Choose q_w goods slots uniformly in each wreck. The number of completions is constant per class assignment, so this step is exact.
3. Permute the remaining goods tiles uniformly over the goods slots, and the remaining Silt and Hulks over the non-goods slots.
4. Derelicts must contain at least one Hulk. Handle this by exact enumeration over the small number of Hulk placements (at most 3 Hulks) before step 3.

No rejection sampling is needed.

## Size estimate
- **Decisions per game:** about 80 in total — about 35 auction decisions, 38 work actions and 8 tile-choice follow-ups.
- **Branching:** auctions 2–5; work 3–18.
- **Action ids:** 34 (Pass/Drop, Bid/Accept, three Raises, Land-wreck ×8, slot ×3, Sell ×9, Abandon ×8).
- **Playout cost:** about 1–2 ms in Python.
- **Record size:** about 3k tokens.

## Risks
- Parameters need tuning: the tide rate, the Hulk cost and the opening price may let one plan (banking) dominate.
- The derelict selection is partly behavioural, which is a weakness for uniform samplers.
- Auction raise sequences can make up many of the near-forced decisions, so the "open positions" share must be verified.
- Most deals should require shading; check that they do.

## Mechanics tags
common-value auction; winner's curse; adverse selection; informed resale at a public-rule price; price impact and recovery; tempo budget; inventory timing; pool counting; hidden pipeline speculation
