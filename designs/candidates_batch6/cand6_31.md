# Peltwire

## Pitch (2 sentences)
Two fur factors share one trading post. The fur price is pushed by their own sales and purchases, by Demand cards that each factor glimpses privately two rounds ahead, and by a glut rule that compares demand with both factors' secret warehouses. Each factor can win by trapping and trading, by building rail spurs that flood the market, or by holding secret Long and Short notes that settle at Ledgers.

## Components
- Price track from 1 to 12 with one price marker P.
- Coins (public).
- Each player's secret pelt count (a screened tally).
- 18 Demand cards: two each of the values 3 to 11.
- Spur tokens: up to 3 per player.
- Note cards: Long or Short, laid face-down with their entry price written publicly beside them.
- A yield bag for spur production: outcomes 0/1/2 with odds 1:2:1.

## Rules
**Setup.** Set P to 6. A takes 14 coins and B takes 16 coins. Coins are always public. Each player secretly receives 2, 3 or 4 pelts (chance, equal odds, seen only by the owner). Shuffle the Demand deck. Deal D1 face-down and show it only to A. Deal D2 face-down and show it only to B.

**Rounds.** There are 15 rounds. A starts the odd rounds and B starts the even rounds. At the start of round r (for r ≤ 13), the start player privately looks at a newly dealt card D(r+2). Players then alternate actions, start player first, until each has taken two actions. Market Day follows.

**Actions** (choose one per action):
- **Trap:** gain 1 pelt.
- **Sell k** (k = 1–4): you must hold k pelts, and P−k must be at least 1. You receive (P−1)+(P−2)+…+(P−k) coins. P falls by k.
- **Buy k** (k = 1–3): P+k must be at most 12, and you must be able to pay. You pay (P+1)+…+(P+k) coins and gain k pelts. P rises by k.
- **Build Spur:** your 1st, 2nd and 3rd spur cost 10, 13 and 16 coins. Maximum 3 spurs.
- **Long note / Short note:** pay 1 coin. Lay a face-down note of that direction with its entry price (the current P) shown publicly. You may have at most 2 open notes.
- **Close oldest note / Close newest note:** settle that note now.

**Settlement.** A Long pays its owner 2×(P − entry). A Short pays 2×(entry − P). A negative result is paid by the owner, and coins may go negative. A settled note is revealed and discarded.

**Market Day** (end of every round):
1. Reveal D(r). Let S be the total pelts held by both players, and gap g = D(r) − S. The band is announced and P moves (never below 1 or above 12):
   - Famine (g ≥ 4): +2
   - Short (1 ≤ g ≤ 3): +1
   - Even (−2 ≤ g ≤ 0): 0
   - Glut (−6 ≤ g ≤ −3): −1
   - Flood (g ≤ −7): −2
2. Each spur yields 0, 1 or 2 pelts (odds 1:2:1). Only its owner sees the yield.
3. After rounds 5, 10 and 15, hold a **Ledger**: every open note settles at the current P.

**Observations.** Every action is public, including its k and any note's entry price, but not a note's direction. P, coins, bands and revealed Demand cards are public. Each player privately sees their own pelt count, spur yields, previewed Demand cards and note directions.

**End.** The game ends after the Ledger of round 15. Score = coins + 3 per spur + ⌊P/2⌋ per pelt still held. The higher score wins. On a tie, the player holding fewer pelts wins; if still tied, B wins.

## Hidden information and chance
Each player holds four kinds of secret:
- **Stock:** the starting pelts, spur yields, and the resulting running total.
- **Previews:** the start player of round r knows D(r) and D(r+2); the other player knows D(r+1).
- **Note directions.**
- **Yields:** how many pelts the spurs actually produced.

Secrets are uncovered by the rules, not by enquiries:
- Previews become public at each Market Day.
- Note directions are revealed when notes are closed or settled at a Ledger.
- Stock leaks through two hard channels: every Sell k proves stock ≥ k, and every band confines the combined total S to an interval.

Chance therefore mostly decides **what each player knows and when**. Both players face the same demand. Whether a demand shock helps you depends on the position you chose: your inventory, your notes and your spurs.

## Market dynamics
**What moves P.** Three forces move the price:
1. **Both players' trades.** Each trade moves P by k, with a one-coin spread per unit, so round trips cost money.
2. **The public glut rule.** It sets P's drift from a hidden state, the combined stock, measured against Demand.
3. **The Demand deck.** Its composition is public, so cards can be counted, and each card is previewed by one player two rounds early.

Builders flood the market: spur yields raise S and push P down at every Market Day. Speculators profit from swings they partly cause, by buying into a Long before a Ledger or dumping into a Short.

**Hidden valuations.** A pelt is worth different amounts to the two players. One may know that a Famine card lands next round; the other may hold a Short. Inventory is itself speculation, and it is self-damaging: your own hoard counts toward S, so holding pelts pushes the price down unless you know demand is high. This is the central tension of the game.

**Settlement and inventory.**
- Notes settle at three fixed Ledgers, at double the price movement.
- Spurs keep producing until the end.
- Pelts still held at the end score only ⌊P/2⌋, so every inventory must be unwound at the right moment.

**Pricing of information.** Holding stock leaks information through the bands. A hoarder buys price exposure at the cost of revealing their stock. Previews give a timed edge that has to be spent through trades or notes.

**Structural limits.** The two players never trade with each other, because a direct trade would be a pure transfer. The Post is the third side, run entirely by public rules: a spread-priced bid and ask, plus the Demand deck. It is not filler, because every Post action moves the shared price that the opponent's hidden notes and stock are exposed to. The game is zero-sum through that exposure. My sale lowers the price your Long settles at, and my spurs flood your hoard.

Prices do not settle into one equilibrium for three reasons:
- Demand varies, and each card is previewed by only one player.
- The privilege of acting last before Market Day alternates every round.
- Three Ledgers reset the speculators' incentives during the game.

**Hard constraints a sampler sees:**
- Sell k means stock ≥ k at that moment.
- Each band gives an interval for both stocks combined.
- Starting stock is in {2, 3, 4}.
- Spur counts are public, so yield totals are bounded.
- Revealed notes and their payouts are known.
- Card counting constrains the previewed and future Demand cards.

Bands from round 3 and round 11 combine through the stock arithmetic in between. An old band is reinterpreted whenever a later band or sale arrives.

## Why it is strategically deep
Every action pulls on three things at once:
- **Price level:** trades move P immediately.
- **The next Market Day:** your stock feeds S.
- **The next Ledger:** your open notes are exposed to the final P of the epoch.

For example, selling 3 pelts:
- earns coins now;
- lowers P now;
- *raises* the next band by reducing S;
- leaks a lower bound on your stock.

Order within a round matters. The start player has a preview of the imminent card, while the second player has the last word before Market Day. The approach to a Ledger becomes a fight over the closing price between players who do not know which way the other is exposed. Spurs are a long investment that slowly hurts their own owner's price, so the right number of spurs depends on how many the opponent builds.

## Competing plans and room for creativity
1. **Trapper-trader.** Keep low stock, trap cheaply, and sell into Famine cards you previewed. You leak little through bands and rarely hold notes.
2. **Rail baron.** Build 2–3 spurs early and sell steadily. Pair this with Short notes, because your own floods drive P down.
3. **Speculator.** Hold almost no stock and two notes. Spend coins on Buy k or Sell k bursts just before Ledgers, and use the last-action rounds to push the settlement price.
4. **Hoarder.** Buy when P is low and Long it, timing the hoard to Famine previews. Liquidate in the last epoch.

**Typical open position (round 7).** P is 8. You hold 5 pelts and a Long from 6, and you know D(8) = 10. At least three moves are reasonable:
- Sell 2 now to bank coins.
- Trap and keep holding, because a high card is coming.
- Open a Short as a hedge against the opponent's spur flood.

All three can be close in value. Building now is clearly wrong at this point, because a spur bought this late cannot repay its cost.

**Where a strong player deviates from obvious principles:**
- They deliberately hoard while holding a Short, using their *own* glut to crash P.
- They build a late spur purely to make Flood bands more likely.
- They close a winning Long early because a Glut band showed that the opponent is sitting on a hoard they will dump before the Ledger.

## What a strategy book would say
1. **Keep stock below the demand you can see.** *Exception:* when you hold a Short, a hoard you can unwind later crashes the price for your note.
2. **Build spurs in the first epoch only.** *Exception:* if the opponent is a heavy builder, one late spur, together with Shorts, rides their flood cheaply.
3. **Open notes right after a Ledger so they have the longest time to pay.** *Exception:* as the start player, with D(r) previewed just before a Ledger, a one-round note is nearly risk-free.
4. **Sell before Market Day, not after.** *Exception:* if the bands say the opponent is long on pelts and the card is high, selling after the rise is worth more.
5. **Never hold pelts at the end; they are worth ⌊P/2⌋.** *Exception:* when P is 12 and selling would crash it, the bulk discount beats the spread.
6. **Use your last-action rounds near Ledgers to manipulate the settlement price.** *Exception:* when both players' exposures probably point the same way, revealed by a Ledger or by stock bounds, manipulation just transfers coins to the Post.
7. **Track the opponent's stock interval from bands and sales.** This principle rarely fails; the exception is that it is not worth effort once they have no spurs and have sold out.

## Learnable structure
**First-time mistakes:**
- hoarding into Glut bands, not realising that your own pelts count toward S;
- overbuilding until P sits at 1;
- holding Longs against their own spur floods;
- forgetting end liquidation;
- ignoring the stock leak through bands.

**What 3–10 games teach:**
- the rhythm of Ledgers;
- how to read stock intervals;
- how many spurs the price can absorb against a given opponent.

**Why lessons transfer.** These lessons depend on the rules, not on any particular deal.

**Exploiting a fixed opponent.** Scripted habits show plainly in records. For example, a bot that always sells its maximum on the action before a Ledger can be exploited with pre-placed Shorts.

**Record size.** A record is about 120 event lines, or roughly 3,000 tokens. It shows sales, bands, yields and note settlements, so a player can see each lesson's outcome.

## Reference player and the value of information
**Recommended reference.** Plain IS-MCTS with the exact stock filter described below, using about 1,000 simulations.

**Optional variant.** A behaviour-aware sampler for note directions (for example, Long given subsequent buying) would add strength. It is not required, because note directions are also forced into the open at Ledgers.

**Why search can value the information.** All information comes as a by-product:
- Bands come from the glut rule.
- Bounds come from sales.
- Note directions come from settlements.
- Previews are dealt free by chance.

Search never has to pay for a peek. Its value shows mechanically, through better forecasts of the next band and of opponent liquidation in sampled worlds that are consistent with every past constraint.

## Tracks served
- **Creativity: 4.** Four plans stay viable through three epochs, and the book's principles have mechanically clear exceptions.
- **Learning: 3.** There is a clear skill curve (glut self-harm, Ledger rhythm), and bot habits are exploitable through visible Ledger-timing patterns.
- **Memory: 2.** A game record is only about 3,000 tokens. Old bands do matter late, but there is no natural long form. A multi-season match in which spurs persist is possible but not designed here.

## Seat balance
- The start player alternates every round.
- The start player sees the imminent card; the second player acts last before Market Day.
- Previews also alternate, giving A D1 and B D2.
- A starts 8 of the 15 rounds, so B receives +2 coins and wins exact ties.
- Ledgers fall after rounds 5 (A starts), 10 (B starts) and 15 (A starts). The coin handicap should be tuned in self-play to bring the first player's win rate into the 45–55% range.

## Why simple play loses
**Greedy one-move play:**
- Note premiums and spur costs show as immediate losses, so a greedy player never speculates or builds.
- It sells whenever P is high, regardless of the bands or Ledgers ahead.
- It is crushed by spur yields and by Shorts timed against its predictable dumping.

**Random play** churns the spread, overbuys, and holds notes at random.

**First-legal-move play** always Traps, which hoards into Floods.

**Long-horizon payoffs.** Spurs and notes resolve 3–15 rounds later. This should spread the strength ladder from random to strong search well over 400 Elo.

## Closest existing games and how this differs
- **Brass:** a shared coal and iron price track moved by players' sales. Peltwire has no network or production chains. Its price drift comes from a public rule applied to *hidden* combined inventory against privately previewed demand, plus secret directional notes settling at Ledgers.
- **Stock Ticker / Wall Street-style games:** in those, prices are moved by dice. Here players move prices, and the core is not share trading.
- **Arkwright:** price driven by market demand against goods. That game has open information and no speculation.
- **Benchmark games:**
  - Ferryman's Assay uses hidden end values; Peltwire has no hidden values, only hidden stock exposure.
  - Slag Ledger is engine building on falling prices with forced loans.
  - Quill & Docket and Pilot's Oath use card-driven nudges and oath recalls.
  - Peltwire's loop is different from all of these: inventory that leaks through glut bands, previewed demand, and settlement fights.

## Determinization sampler
For the opponent, the sampler draws three things in turn:
1. **Starting stock and every spur yield.** Use an exact forward filter over the opponent's stock (0..~45):
   - Public actions shift the stock deterministically.
   - Sell k prunes states below k.
   - Yields convolve with the 1:2:1 distribution once per spur.
   - Each band keeps only states s where own + s falls in the band's interval.

   Then sample backward. This gives an exact sample with no rejection.
2. **Unrevealed Demand cards.** The one the opponent previewed, and future cards, are drawn uniformly from the remaining deck composition.
3. **Open note directions.** Drawn uniformly and independently. Coins are public and no hard constraint applies before settlement.

## Size estimate
- **Decisions:** 60 player decisions (15 rounds × 4). There are about 100 chance nodes for starting stocks, Demand cards and yields.
- **Branching:** about 5–11, at most 13.
- **Action ids:** 13 player ids (Trap, Sell 1–4, Buy 1–3, Build, Long, Short, Close oldest, Close newest) plus about 13 chance outcomes.
- **Playout:** 60 actions plus a small arithmetic Market Day each round, about 1 ms in Python.
- **Record:** about 120 lines, roughly 3,000 tokens.

## Risks
- **Last-action manipulation before Ledgers could dominate.** Mitigations are the double-step spread cost, alternating start players, and the start player's preview. If needed, Ledger P could be averaged with the previous Market Day's P.
- **Spur economics.** If spurs are too strong, everyone floods; if too weak, the rail-baron plan dies. Costs (10/13/16) and the 3-point end value need tuning.
- **Information density of bands.** Bands might pin stock too exactly, which would remove the hidden information. The band widths are adjustable.
- **P stuck at a bound.** If P sits at 1 or 12, choice can collapse. Check the share of open positions (target ≥ 20%).
- **Only 60 decisions.** If the skill range compresses, use three actions per player per round (90 decisions).

## Mechanics tags
shared price track; hidden inventory; demand-vs-stock glut rule; private demand previews; secret directional notes; periodic settlement; production flooding; price impact with spread; exact HMM determinization
