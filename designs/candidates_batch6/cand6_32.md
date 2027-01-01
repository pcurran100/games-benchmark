# Cullet Tender

## Pitch (2 sentences)
Two glasshouses take turns consigning their own glass lots to an open ascending auction. Only the consignor knows a lot's grade, and the winner either keeps it for a secret commission or sells it to a public Tender whose prices move with every purchase, every sale, and with periodic firings that announce the total hidden grade of each colour.

## Components
- **32 lots**: 4 colours (Cobalt, Ruby, Amber, Verdant) × grades {0,0,1,1,2,2,3,3}. The colour is printed on both faces and the grade on the front only. Lots are kept in a bag.
- **Tender board**: one price track per colour, running 1–9, each starting at 4.
- **8 commission cards.**
- **Crowns.**
- **Round marker**, 1–16.

## Rules
**Setup.**
- Deal each player 2 commissions face-down. The other 4 are set aside unseen.
- Each player draws 3 lots into a hand. Colours are visible to both players; grades are seen only by the owner.
- The first player starts with 15 crowns, the second with 16.

**Round** (16 rounds; the first player consigns in odd rounds, the second in even rounds):

1. **Consign.** The consignor puts one hand lot up for auction (its colour shows) and then draws a lot. The drawn colour is announced.
2. **Auction.** Players alternate, starting with the non-consignor. The current high bidder never acts. On your turn you either:
   - **Raise** the bid by 1, 2 or 4. The first raise sets the bid to 1, 2 or 4. A bid may not exceed your crowns or 12.
   - **Drop.**

   When a player drops, the high bidder wins and pays the bid to the bank. The winner places the lot face-down in their tableau and looks at it. That colour's price rises by 1. If both players drop without any bid, the lot is revealed and discarded, and its colour's price falls by 1.
3. **Market.** The non-consignor, then the consignor, each take one action:
   - **Pass.**
   - **Sell** one tableau lot to the Tender: reveal it, gain *price + grade* crowns, then lower that colour's price by 2.
   - **Deliver** one commission.
4. **Firing** (after rounds 5, 10 and 15). For each colour, announce its *melt*: the total grade of that colour across both tableaux. That colour's price then changes by **2 − ⌊melt/2⌋**.

Prices are always clamped to 1–9.

**Commissions** (each needs a set of tableau lots):

| Commission | Requirement | Pays |
|---|---|---|
| Cobalt / Ruby / Amber / Verdant Service | 3 lots of that colour, total grade ≥5 | 11 |
| Rose Window | 1 lot of each colour | 10 |
| Crystal Cabinet | three grade-3 lots | 12 |
| Seed Ware | four lots of grade ≤1 | 10 |
| Long Run | four lots of one colour | 10 |

To **Deliver**:
- Reveal the card and the qualifying set with the lowest total grade. Ties are broken by colour order: Cobalt, Ruby, Amber, Verdant.
- Remove those lots from your tableau and gain the card's value.

**End.** After round 16's market:
- Each player delivers every commission still possible, choosing the order that pays most. Each commission delivered now pays 2 less than its value.
- Each remaining lot scores its grade.

The player with more crowns wins. Equal crowns is a draw.

**Observations.** All bids, colours, sales, deliveries, discards, melts and prices are public. You privately know your commissions and the grade of every lot you have held.

## Hidden information and chance
Each player hides three things:
- their 2 commissions;
- the grades of their hand lots;
- the grades of tableau lots they won from their own consignment.

A lot won by the non-consignor is known to both players. Chance only decides the order of draws (a colour node, then a grade node). Draws determine what each player knows and can consign; who owns each lot is decided by bidding.

## Market dynamics
**Price movers.**
- Both players' auction wins push prices up (+1).
- Sales push prices down (−2), and so do discards (−1).
- Firings apply a public rule to hidden states. Colours that nobody holds rise. Colours heavy with high grades crash. Low-grade stock props prices up.

**Hidden valuations.** A grade-0 Cobalt lot is roughly worth:
- price + 0 to a Tender trader;
- a near-liability to a Cobalt Service holder, who must then find 5 grade elsewhere;
- prime stock to a Seed Ware holder;
- any-colour filler for Rose Window.

**Informed seller.** The consignor knows the grade; the opponent does not. Every auction is therefore adverse selection. Information is a by-product of winning, never a paid enquiry.

**Speculation.**
- Buy a colour before a firing that will lift it.
- Sell high grades before a firing that will glut them.
- The first seller of a colour gets the best price.
- Unsold lots score only their grade at the end, and you can sell only one lot per round. Liquidation timing is therefore a scheduling problem against the rival's own exit.

**Two-player limits.** No trades pass between the players. Auctions are contests for scarce public supply. Money goes to the bank, so outbidding is only worth it at a price below your plan value. The Tender is the simulated third side. It follows public rules, yet each firing forces decisions (sell now or after the melt) and leaves memory (sums).

There is no single equilibrium price. A lot's value depends on:
- which of eight plans its holder pursues;
- the price path that both players' sales create;
- whether the coming melt crashes or lifts the colour.

**Hard constraints the sampler sees.**
- Melt sums. Each player subtracts their own part to learn the rival's hidden total per colour at each firing.
- Revealed sales, deliveries and discards, which pin individual grades.
- Fixed per-colour grade multisets.
- Visible colours of every hand, tableau lot and draw.

## Why it is strategically deep
Every lot is priced against four interacting clocks:
- the Tender price path;
- the next firing;
- the end-game liquidation limit of one sale per round;
- your own cash, since crowns are both bidding power and score.

The consignment choice sets the auction's information asymmetry. You can consign a strong lot hoping the rival underbids, or a dud to drain the rival's cash. Melt sums reveal how close the rival is to a Service. For example: "their 3 Ruby lots total 4, so they need another Ruby; bid it up." The same sums predict the next price swing, which drives sell-or-hold timing.

## Competing plans and room for creativity
1. **Commission builder.** Assemble sets, accepting overpayment on key colours, and deliver early for cash.
2. **Tender trader.** Buy lots in colours that will rise, sell first, and time sales around firings. Commissions become a bonus.
3. **Contrarian / quality-blind.** Seed Ware or Long Run collects lots the rival avoids at 1–2 crowns. Low-grade stock also inflates its own colour's firing gain.
4. **Cash hoard and denial.** Win only what the rival needs most, let them overpay, and finish with crowns as points.

**Open positions** (several moves roughly equal):
- Market with a high-priced Amber 3 one round before a firing. Selling now, holding until after a low-melt rise, and delivering Rose Window for cash are all close.
- Consignor with Ruby 3, Ruby 0 and Cobalt 2 in hand. Consigning the dud (bleed), the strong lot (cheap win while the rival is short of cash) or the Cobalt (deny a rumoured Service) can all be right.
- Bid steps where +1 and +2 differ only in tempo against the rival's cash.

**Deviations from principle.**
- Overbid a dud to finish a Long Run.
- Sell your Service's third lot because the melt proved the rival will crash that colour anyway.
- Let a grade-3 lot go cheap to empty the rival's purse before round 15.

## What a strategy book would say
1. **Bid at most price + 1 on a rival's consignment.** *Wrong* when you hold Seed Ware or Long Run (grade is irrelevant), or when the rival's melt shows its remaining hidden lots are low grade.
2. **Consign your worst lot.** *Wrong* when the rival is short of cash: consign your best and win it for 1–2.
3. **Sell high grades before a firing.** *Wrong* when the rival's known Ruby total already guarantees a crash. Then sell a different colour first and keep the lot for a Service.
4. **Deliver commissions as soon as possible.** *Wrong* when delivery would strip lots out of a colour whose firing gain you want, or when the cash is idle.
5. **Keep about 6 crowns entering the final five rounds.** *Wrong* if the rival's tableau and melts show no live commission. Spend it all on trading stock.
6. **Start liquidating three rounds before the end.** *Wrong* when the rival must sell the same colour. Wait and let them eat the −2 first, if your grades still clear the end value.
7. **Never buy a colour after a high melt.** *Wrong* when its price has hit 1 and the next firing will add +2: that is the best buy on the board.

## Learnable structure
**First-time mistakes.**
- Overpaying for unknown grades (the winner's curse).
- Ignoring firings.
- Holding lots to the end, where they score only their grade.
- Failing to subtract one's own part from the melt.

**What 3–10 games teach.**
- A price-to-plan valuation table.
- The liquidation schedule.
- The melt arithmetic.
- Consign-to-bleed timing.

These lessons are about rules, not about any one deal, so they transfer. A record (~3.5k tokens) shows each lesson directly: bids next to the grades revealed later, sale timings against firings, and leftover lots at the end. Fixed opponents' habits are also visible and exploitable. For example, a bot that always bids up to the price can be fed grade-0 lots; a bot that always sells immediately can be front-run.

## Reference player and the value of information
**Recommended player.** Plain IS-MCTS with the exact sampler below. An optional behaviour-aware variant could weight rival commissions by tableau composition.

**How information value shows up.**
- Grades are learned by winning lots, which has mechanical value of its own.
- Melts are free public events, and their consequences appear in sampled worlds as later price moves and commission feasibility. Search can therefore see them.
- The only "paid" information is the small learning component of a non-consignor bid, which search ignores harmlessly.

## Tracks served
- **Creativity: 4/5.** Four plans stay viable to the end, and consignment, market and bid choices are frequently close.
- **Learning: 4/5.** There is a clear skill curve: winner's curse, melt arithmetic and liquidation. Exploitable bot habits leave visible traces in records.
- **Memory: 2/5.** Melt sums matter later, but the game is short and has no natural long form.

## Seat balance
- Consignorship alternates, 8 rounds each.
- The second player gets +1 crown.
- The non-consignor has market priority, which offsets the consignor's information edge.
- The second player consigns the final, low-value lot.

The starting crowns should be tuned to a 40–60% first-player win rate.

## Why simple play loses
**Greedy one-move play.**
- It sells immediately. That forfeits commissions, feeds the −2 price drop to the rival, and ignores the melt.
- It bids its current point value, so it overpays on duds.
- It hits the end holding lots that score only their grade, because it never plans the one-sale-per-round exit.

**Random and first-legal play.** Both bleed crowns at auction.

Immediate points conflict with timing, cash tempo and denial at every step.

## Closest existing games and how this differs
- **Stockpile.** Auctions plus price tracks moved by private forecasts. Here prices move by public rules from aggregated hidden grades and by players' own buys and sells. Lots also serve hidden tableau commissions. The informed seller competes in their own auction. Forecasts are never privately known.
- **Modern Art.** Players auction their own cards and the seller is paid. Here the bank is paid, there is a single open ascending format, and plan value is private.
- **Biblios.** Colour values shift by actions, but there is no informed seller and no firing sums.
- **Ferryman's Assay** (benchmark game). Goods trading with price impact, valued by hidden seals. Here the values are holder-known grades, revealed through melt sums, and acquired by consignment auctions.
- **Meridian Ledger and Slag Ledger** (benchmark games). Neither uses informed-consignor auctions or a melt-driven Tender.

## Determinization sampler
**Commissions.** Sample the rival's 2 uniformly from the 6 unseen, excluding delivered cards.

**Grades.** Colours are independent, since all colours are public. For each colour, take the multiset of grades not yet known to me (≤8 values) and split it into groups:
- the rival's hidden tableau lots in **layers**: lots present at firing 1, added by firing 2, added by firing 3, and added since;
- the rival's hand lots;
- the bag.

The rival's hidden lots never leave its tableau unseen, because sales and deliveries reveal them. So the sets present at each firing are nested, and each layer has an exact target sum: the firing melt, minus my own part, minus lots revealed since, minus earlier layers.

Sample the layers sequentially. Use a DP over multiset counts that counts completions meeting each remaining target. This is exact and uniform, with no rejection. Draw order is handled by the chance nodes.

## Size estimate
- **Decisions:** about 16 × (1 consign + ~3.5 bids + ~1.8 market) ≈ 100. The hard bound is 16 × 16 + 8 = 264, because bids are capped at 12.
- **Branching:** 2–25 per decision.
- **Action ids:** 53 in total:
  - 16 consign (colour × grade);
  - 4 bid (Drop / +1 / +2 / +4);
  - 1 pass;
  - 16 sell;
  - 8 deliver;
  - 8 chance.
- **Playout:** under 2 ms.
- **Record:** about 250 event lines, roughly 3.5k tokens.

## Risks
- The firing formula and clamps may need tuning: a colour could sit at 1 or 9 for too long.
- The consignor's edge could dominate. The levers are market priority and bid steps.
- Commission inference is weak until deliveries happen, which may limit how much hidden information matters. Mitigation: melt-based Service feasibility.
- Auctions could run long if both players' cash is high.
- The draw rate is expected to be about 2–3%.

## Mechanics tags
open ascending auction; informed-seller consignment; hidden objectives; plan-dependent valuation; public price tracks; sum-revealing settlement; speculation and liquidation timing; set collection; cash-as-score.
