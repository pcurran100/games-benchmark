# Drover's Patter

## Pitch (2 sentences)
Two drovers bid openly, lot by lot, through a cattle-ring catalogue against each other and against a Dealer, whose hidden limit is set by each animal's secret grade, so every sale either fills or loses to that limit and leaves a hard fact about the grade. Every sale moves its breed's price, so each bid is also a bet on where that breed closes, weighted by how many head each drover holds.

## Components
- 18 lot cards: 6 Red, 6 Dun, 6 Brindle.
- 18 grade tiles, six per breed with grades 0,1,2,2,3,4.
- Three price markers on a track running from 1 to 8.
- Cash for each player.
- A public catalogue order of the lots.

## Rules
**Setup.**
- Shuffle each breed's six grade tiles face-down onto its six lots.
- Shuffle all 18 lots into a public catalogue order.
- Each breed's price P starts at 4.
- Each player starts with 20 cash. All cash is public.
- Chance privately shows each player the grades of 4 random lots. The two deals are independent, so the sets may overlap.

**Sale.** Lots are sold in catalogue order. North is the caller for odd-numbered lots and South for even-numbered lots. Each lot goes through four steps.

1. **Shipping.** If the caller holds lots, they choose Hold or Ship one held lot. Shipping works as follows:
   - The lot's grade is revealed.
   - The caller gains P + grade cash for that lot's breed.
   - The lot is discarded.
   - That breed's P then falls by 1.
2. **Bidding.** Below, P means the breed's price at the start of this step.
   - The ask starts at P. The caller acts first.
   - The player to act chooses Drop, or Bid at the ask, ask+1 or ask+2.
   - No bid may exceed P+5 or the bidder's cash.
   - A bid makes the bidder high bidder. The ask becomes bid+1, and the other player acts.
   - Dropping is final for this lot.
   - Bidding ends once one player has dropped and the other has then bid or dropped.
3. **Dealer.** The lot's hidden Dealer limit is L = P + grade − 1.
   - If the high bid h ≥ L, the high bidder pays h to the bank, takes the lot face-down and looks at its grade. This is logged as "knocked down at h".
   - If h < L, the Dealer buys the lot and it is discarded face-down. This is logged as "Dealer outbid h".
   - If nobody bid, the Dealer buys the lot if its grade is at least 1. Otherwise the lot is culled: grade 0 is revealed and the lot is discarded.
4. **Price.** Adjust the breed's P, then clamp it to 1–8:
   - P rises 1 if the Dealer bought the lot, or if it was knocked down at P+3 or more.
   - P falls 1 if the lot was knocked down at P, or if it was culled.

**Observations.**
- Both players see every action, every price change, all cash, and every shipped or culled grade.
- Each player privately sees their own glimpses and the grades of the lots they bought.
- Nobody ever sees the grade of a lot the Dealer bought.

**End.**
- The game ends after lot 18. All held lots are revealed.
- Each held lot is worth its breed's final P plus its grade.
- Score = cash + held lots. The higher score wins, equal scores draw, and the margin is reported.
- Every bid raises the price, so each lot takes at most 8 decisions and the game is finite.

## Hidden information and chance
Chance acts only twice, both at setup:
- It sets the grade permutation within each breed.
- It deals each player's 4 glimpses.

Because every breed has the same grade multiset (total 12), chance decides who knows what, not whose herd is better.

Hidden information is uncovered gradually:
- **Purchases.** A buyer sees the grade of each lot they buy. The opponent only learns a ceiling for it.
- **Public reveals.** Shipping and culling reveal grades to both players.
- **Dealer fills.** Each Dealer purchase reveals a floor on the grade, and that grade itself is never revealed.

Each player's private items are their glimpses and their bought grades.

## Market dynamics
**What moves prices.** Prices move from both players' actions and from one public rule:
- A premium purchase (P+3 or more) raises the price.
- A floor purchase lowers it.
- Shipping lowers it.
- Each Dealer purchase raises it. The Dealer's limit L = P + grade − 1 is set by a public rule from a hidden state.

**Valuations.** A lot is worth its grade (a common value, unknown to most bidders) plus the breed's final price. The final price is a speculative quantity that both players keep pushing.

**Positions.** Each price step is worth (my head − your head) of that breed to me. Holdings therefore act as private values, and the same lot is worth different amounts to the two drovers.

**Settlement.**
- Shipping is mid-game settlement. It turns a lot into cash, which funds later bids, but it also depresses a breed the opponent may be long in.
- The final reveal settles everything else.

**Why the market is not filler.** The Dealer is the third side:
- It takes most surplus from blind bidding. Because a lot is only won at or above L, a blind win signals a low grade: the winner's curse is built in.
- Its purchases push prices up. Standing aside is therefore an action that inflates a breed.
- Every fill or loss against it writes a permanent inequality into the log.

**Structural limits.** There is no trade between the players, and every transfer goes through the bank. The zero-sum contest comes from different information (glimpses, own grades) and different positions (breed holdings). Prices do not collapse to one equilibrium, for three reasons:
- Four forces push in opposite directions.
- The track is clamped.
- Each breed's direction depends on who is long, which changes during play.

**Hard constraints a sampler sees.**
- Knocked down at h means grade ≤ h − P + 1.
- Dealer outbid h means grade ≥ h − P + 2.
- Dealer bought with no bid means grade ≥ 1.
- Culled means grade 0.
- Shipped means the exact grade.
- Each breed's grades are exactly {0,1,2,2,3,4}.

The value of each constraint depends on the price at that moment, and old constraints combine with new ones through the breed multiset.

## Why it is strategically deep
Every bid trades off three things at once:
- **Surplus.** The most a lot can yield is 1 above L, before price effects.
- **Exposure.** Holding a head changes how much every later price move is worth to you.
- **Signalling to the market.** Your bid decides whether the Dealer buys and whether the price moves.

The same lot is a buy, a deny or a pass depending on:
- the head counts in its breed;
- how many lots of the breed remain and what their grades can still be;
- the price's distance from the cap;
- both players' cash.

Cash is scarce, since 20 buys roughly four lots. Each ship then recycles cash at the cost of a price drop, which ties the timing of the whole catalogue together. Long-range planning matters because the catalogue order is public: you can see that three Dun lots come late and that your opponent will be broke.

## Competing plans and room for creativity
**Four viable plans:**
1. **Ring a breed (bull).** Win two or three early lots of one breed near L, then drop on its later lots so the Dealer lifts the price toward 8.
2. **Spoil (bear).** Buy lots you know are grade 0–1 at the floor and ship into the opponent's breed. Win on cash while their herd loses value.
3. **Pick (value).** Buy only lots you know, at exactly L, spread across breeds, shipping to recycle cash for a steady +1 per lot.
4. **Late cash.** Stay light early and hoard cash. Then sweep the last third of the catalogue, when the opponent cannot answer and premium buys lift the breeds you take.

**Typical open positions:**
- **Your majority breed, a lot you know is grade 3, offered at L = P+2.** Buying adds a head and gives +1 surplus. Dropping lets the Dealer add +1 to P over all your heads. Both are about equal, while paying P+3 to force the price up overspends.
- **Caller with a Dun lot whose ship value is 7.** Shipping funds a fight for the next lot. Holding keeps the Dun majority. Both are good, and shipping a Brindle you are short in is clearly worse.

**Where a strong player deviates:** paying above L on purpose when holding three more head than the opponent, because +1 to P is worth +3.

## What a strategy book would say
1. **Never pay above the Dealer limit you know.**
   - Exception: a premium buy that triggers +1 while you hold a clear majority.
2. **Don't bid blind above P+1, because a blind win means the grade is low.**
   - Exception: late in the breed, when old Dealer-outbid floors prove that only the 3 and 4 remain.
3. **Stand aside on your majority breed and let the Dealer inflate it.**
   - Exception: when P is at 7–8, the cap wastes the Dealer's lift, so buy for surplus instead.
   - Exception: when that lot would let the opponent tie the majority.
4. **Ship only to fund bids.**
   - Exception: shipping a breed where the opponent holds more head than you, which dumps their value.
5. **Keep P+3 in cash for the last four lots.**
   - Exception: when those lots are in breeds you are short in, so spend early.
6. **A floor buy is a bear tool.**
   - Exception: it backfires if it leaves you holding the breed you are depressing.
7. **Count each breed's grades.**
   - Exception: early on, uncertainty about glimpses dominates, and counting adds little.

## Learnable structure and skill curve
**First-time mistakes:**
- **Blind overbidding (winner's curse).** Typical cost is 3–6 points.
- **Feeding the opponent's breed.** Buying into a breed lifts it, or makes you the only defender of a breed they hold more of.
- **Self-harm by shipping.** Shipping your own majority breed lowers the value of all your remaining head.
- **Cash collapse.** Being broke before late lots of rising breeds.
- **Ignoring the cap.** Buying lifts into a price already at 8.

**What 3–10 games teach.** The lessons are about mechanisms, not deals, so they transfer to any catalogue and grade permutation:
- Head difference × price move dominates the score.
- Dealer purchases are a weapon.
- Shipping is a two-edged price lever.
- Grade bounds written into the log can be decoded.

**What a record shows.** One record is about 2,200 tokens. It contains:
- the catalogue;
- every bid and drop;
- each fill, as knocked down or Dealer outbid;
- each price line;
- the final grades of held lots.

In a record, a blind P+2 purchase turns out to be grade 0 at the end, and a ringed breed visibly climbs to 8. The rules state the mechanics but not their sizes. That the winner's curse is so harsh, that standing aside beats buying, and how much cash late lots need only show up in outcomes.

**Measuring improvement:**
- score margin per game against a fixed scripted opponent;
- games needed to reach a 60% win rate against IS-MCTS-200;
- tokens spent per game.

These are compared with and without carried records.

## Exploitable opponent styles
1. **Anchors on the last hammer price of the breed.**
   - In records: its drop points equal the previous sale price of that breed.
   - Exploit: on lots you don't want, push it to its anchor and drop, leaving it to pay above L. Bid one past its anchor to take lots you want cheaply.
   - Gain: about +0.12.
2. **Never contests Brindle.**
   - In records: it drops at once on every Brindle lot.
   - Exploit: ring Brindle unopposed, buying at L and letting the Dealer lift the rest.
   - Gain: about +0.2.
3. **Overbids when behind** on visible score (cash plus head × P plus 2).
   - In records: once it trails, it jumps to P+4/P+5.
   - Exploit: drop at P+3, leaving it to overpay for lots in breeds you are long in.
   - Gain: about +0.15.
4. **Ships whenever cash < 6.**
   - In records: it ships right after big purchases.
   - Exploit: predict the price drops, avoid holding the breeds it ships, and buy the next lot of that breed at the depressed floor.
   - Gain: about +0.1.
5. **Drops at round numbers (never bids 5 or 10).**
   - In records: drops cluster at 4 and 9.
   - Exploit: jump straight to 5.
   - Gain: about +0.08.

**Why balanced play is not exploitable by a fixed counter.** Balanced thresholds depend on private grades and head counts, so a fixed counter cannot predict them. A counter like "always push to P+3" gets stuck paying premium prices for lots it doesn't want.

## Reference player and the value of information
**Plain IS-MCTS with the exact sampler below is sufficient.** It treats bids as uninformative and samples the opponent's glimpse set uniformly. A behaviour-aware sampler would be a stronger variant that weights opponent jump bids by its likely grades.

**There are no paid information actions.** Information arrives as a by-product of bidding:
- A Dealer fill or loss changes ownership and price, and search sees that directly.
- The value of a glimpse appears as buying exactly at L instead of losing to the Dealer or overpaying, which also shows up mechanically.

## Tracks served
- **Learning: 4/5.** The lessons are sharp and transferable, records are compact, and the habits are exploitable.
- **Creativity: 3/5.** There are four plans and frequent bull/bear/pick ties. The book's principles have clear exceptions.
- **Memory: 2/5.** Old Dealer bounds matter late via the multiset, but the game is short. There is no natural long form; only a weak multi-day-fair variant.

## Seat balance
- The caller alternates each lot.
- North has the first look at lot 1. South calls the last lot and makes the last ship.
- Tuning knob: South's starting cash, 19–21. The target is 45–55% in strong self-play.
- Matches play both seats.
- Draws need exactly equal scores, estimated around 4%.

## Why simple play loses
- **Greedy.** It maximises immediate surplus and ignores the head-difference × price effects and the cash needed for late lots.
- **Random.** It overbids blind into the winner's curse.
- **First-legal (Drop/Hold).** It never buys and scores 20, while any competent opponent clears that through surplus and inflation.

## Closest existing games and how this differs
**Medici** (open bidding, goods tracks): its tracks only rise with goods won, and it has no hidden values. Here prices move both ways from the sale price relative to the floor, from shipping and from a hidden-limit Dealer, and adverse selection is mechanical.

**Modern Art**: value comes from rankings of artists, not hidden grades, and it has no third bidder or settlement lever.

Benchmark games:
- **Ferryman's Assay** trades goods with price impact against hidden assays, but has no auctions.
- **Fogbar Pilots** sums hidden tiles in a race.
- **Spurious Hands** judges provenance.

None of these runs an open ascending auction against a grade-derived Dealer limit, with holdings-weighted price speculation.

## Determinization sampler
Sampling is done per breed:
1. Enumerate the 360 distinct assignments of {0,1,2,2,3,4} to its six lots.
2. Filter them by the player's known grades and by the public interval bounds listed in Market dynamics.
3. Sample one uniformly.

The breeds are independent and the result is exact under the uninformative-bids assumption. The opponent's glimpse set is sampled uniformly, as 4 of 18 lots. Glimpses only affect what the opponent knows, so it adds no constraint.

## Size estimate
- **Decisions per game:** about 75, with a hard maximum of 144. That is about 63 bid decisions plus about 12 real shipping choices.
- **Branching:** at most 4 for bidding and 2–7 for shipping.
- **Action ids:** 33 (Bid 1–13, Drop, Ship lot 1–18, Hold).
- **Playout cost:** about 1 ms.
- **Record size:** about 2,200 tokens.

## Risks
- **Inflation drift.** Dealer lifts may push every breed to 8 and make "bull" dominant. Mitigations: Dealer lifts only for grade ≥ 2, or a starting P of 3.
- **Thin surplus.** The Dealer may leave buying too unrewarding. Mitigation: L = P + grade − 2.
- **Uneven glimpse luck** in short matches.
- **Leaks through bids.** Jump bids leak grades, and plain search ignores this.

## Mechanics tags
Open ascending auction; hidden-reserve dealer; common and private values; winner's curse; price tracks; speculation; shipping settlement; breed majorities; deduction from fixed multisets; exploitable bidding habits.
