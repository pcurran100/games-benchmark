# Chandler's Slate

## Pitch
Two river chandlers take turns chalking a two-sided quote onto a shared slate of goods whose values are hidden in face-down consignment tiles. Each player sees one tile per good. Passing boats fill or turn away each standing quote by a public rule applied to the hidden tiles. Every quote and every boat served or turned away stays in the Warden's book, and late writs let the rival enforce any of those old terms against today's cargo.

## Components
- Goods: 3, 4, 5 or 5 (by load).
- Consignment tiles A, B, C per good, each valued 0–5.
- The slate: at most one standing quote per good.
- Cash and inventory counters.
- Chance boats with six attributes each.
- A writ deck, drawn attribute by attribute.

## Rules
**Setup.** The load sets G goods, W watches and B boats per watch.

- Each good has one open consignment of three tiles A, B, C, each uniform 0–5. Its value is V = A+B+C.
- Player 1 privately sees A and Player 2 privately sees B. C lies face down.
- Each consignment also gets a hidden delay d, uniform 0–7.
- The i-th good's first consignment (i = 0…G−1) counts as opened at watch 1−6i.
- Both players start with 0 cash (credit is unlimited) and 0 inventory.
- Each good's inventory must stay within −6…+6. Any trade that would break this is reduced to the largest legal quantity, possibly 0.
- A standing quote has a bid, an ask (= bid + 2), size 2 and an owner.

**Each watch w = 1…W:**

1. **Quote.** The maker (Player 1 on odd watches, Player 2 on even) must choose a good and a move m ∈ {−2,…,+2}.
   - New ask = that good's standing ask (9 if none) + m, kept within 2–16. Bid = ask − 2.
   - This replaces the standing quote, and the maker now owns it.
2. **Take.** The other player may buy 1 or 2 at the ask, sell 1 or 2 at the bid, or pass.
3. **Boats.** B boats arrive one at a time.
   - Chance draws each boat's good, side (buying/selling), quantity (1–2), pricing pair (AB, AC or BC), premium (0–5) and landing (one of four).
   - Its limit = the sum of the pair's tiles in that good's open consignment + premium.
   - A buying boat buys from the owner at the ask if ask ≤ limit. A selling boat sells to the owner at the bid if bid ≥ limit.
   - Either way the boat is *served*; otherwise it is *turned away* by the owner. With no standing quote the boat passes.
4. **Lading.** A consignment opened at watch o turns C face up at the end of watch o+12.
5. **Settlement.** At the end of watch o+24+d:
   - A, B and C are revealed. Each player gains V × their inventory of that good (a short inventory loses).
   - That good's inventories return to 0 and its standing quote is removed.
   - A new consignment (new tiles, new d) opens at watch w+1.
6. **Writ.** At the end of every 8th watch a writ is drawn.
   - The Holder alternates, Player 2 first. The other player is Liable.
   - Chance draws:
     - side: Holder buys or Holder sells;
     - source: the Liable's quotes, boats the Liable served, or boats the Liable turned away;
     - good: one good or any;
     - landing: one landing or any (boat sources only);
     - a window of 8, 12, 16 or 20 consecutive past watches (shorter if the history is shorter).
   - *Matching entries.* For the quote source: each quote the Liable posted on a matching good in the window. Its price is the ask if the Holder buys and the bid if the Holder sells; quantity 2.
   - For boat sources: each matching boat of that source whose side equals the Holder's side. Its price is the traded price if served, or its limit if turned away. Its quantity is the boat's quantity.
   - The Holder names one watch of the window, or passes.
   - If that watch holds a matching entry, the entry best for the Holder is announced with its price (lowest price to buy, highest to sell; then larger quantity). The Holder then chooses 0 up to that quantity and trades it with the Liable at that price, in that good.
   - Otherwise the writ lapses.

**End.** After watch W every open consignment settles. Higher cash wins. If cash is equal, Player 2 wins.

**Observations.**
- Every event is a public log line, except private tile deals (seen only by their owner) and d (hidden until settlement).
- The position shows:
  - the watch number;
  - both players' cash and inventories;
  - the slate;
  - face-up C tiles;
  - each open consignment's opening watch;
  - your own private tiles.

## Load parameter
| load | G | W | B | writs | decisions | tokens/watch | history |
|---|---|---|---|---|---|---|---|
| 0 | 3 | 64 | 4 | 8 | 128+16=144 | ~107 | ~7k |
| 1 | 4 | 208 | 6 | 26 | 416+50=466 | ~148 | ~31–32k |
| 2 | 5 | 416 | 6 | 52 | 832+100=932 | ~150 | ~63k |
| 3 | 5 | 832 | 6 | 104 | 1664+200≈1,870 | ~150 | ~125k |

**Load-1 token budget per watch:**
- Quote line ~14 tokens ("W37 P1 quotes tar 9/11 (m+1).").
- Take line ~11.
- 6 boat lines × ~18 = 108 ("W37 boat: Elm buys 2 tar @A+C+3 vs P1 ask 11: served 2.").
- Lading/settlement ~4.
- Writ lines ~8.

That gives ~67 tokens per decision. Loads 1–3 grow the number of book entries and writs linearly, and goods increase to 5. Windows range over the whole history, so what must be remembered grows with load, not just the length.

**Chance share.** Chance tokens per watch are about 54 of boat specs, 4 of reveals and 3 of writ predicates. Player tokens are about 14 + 11 + 54 of boat outcomes (consequences of the owner's quote) + 5 of writ naming and trades. That puts chance-generated tokens at about 43%.

## Hidden information and chance
- **Hidden:** the opponent's tile per open consignment, face-down C tiles until lading, and each consignment's d.
- **Chance decides:** tiles, boats, delays and writ predicates.
- Each player's information advantage is one tile per good, renewed every ~28 watches. Information arrives gradually through boats, lading, settlement and writ announcements.
- Chance mostly decides what is known. Outcomes follow from quoting, ownership, positions and recall.

## Market dynamics
**What moves prices.**
- The slate price moves only through the makers' ±2 adjustments. It is path-dependent and sticky, and both players push it.
- Boats are public-rule demand and supply: each fills at limit = V + (premium − omitted tile), i.e. V plus zero-mean noise.
- A quote centred on V earns about +1 per served unit. A quote 3 off bleeds about −1.3 per boat.
- Ownership passes to whoever last quoted, so players fight over profitable slates and abandon bleeding ones. A stale quote bleeds its owner until someone re-quotes.

**Hidden valuations and speculation.**
- Taker trades are pure transfers, each side betting on a different private tile.
- Inventory is held to a settlement date that is partly random.
- Writs are options on old terms exercised against the *current* consignment's V.
- Information is "priced" only as a by-product: quoting near V earns flow and also probes boats.

**Zero-sum limits, handled.**
- There are no gains from trade between the players. Every taker or writ trade is a transfer justified by private tiles or forced by old entries.
- Boat profit is not zero-sum, but the score is relative cash.
- Prices do not settle at one equilibrium because of three things:
  - the two players' posteriors differ;
  - the ±2 steps keep the slate lagging V;
  - writ exposure pulls quotes away from the posterior mean.

**Hard constraints a sampler sees.**
- Each served or turned-away boat gives an inequality on a two-tile sum.
- Settlements give exact tiles.
- Writ announcements give limits, i.e. pair sums.
- The quote book and ownership are public facts.

## Why it is strategically deep
Players must trade off four things:
- boat income from owning well-priced slates;
- writ exposure, since every owned slate creates entries whether boats are served or turned away;
- tempo, since only ±2 per quote means a mispriced slate takes several turns to fix;
- capacity, since inventory limits cap both taker trades and writ trades.

A Liable player at the limit on a side *blocks* writs on that side, so positions double as shields. A quote made just before settlement creates ownership that expires soon; one made on a young consignment exposes the owner for ~25 watches of boats. Reading the opponent comes through mechanics: their bleeding quotes, their inventory at limits, and which writ sides they can still absorb.

## What a player must remember
1. **The Liable's old quotes** (good, watch, price). Logged at any time and used in writs up to ~200 watches (~30k tokens) later.
2. **Boat outcomes by landing, side, good and quantity, and who owned the quote.** Used by writs on the whole history.
3. **Pair and premium of turned-away boats, plus the tiles revealed once at settlement.** The limit of a turned-away boat is only known at settlement, ~10–30 watches after the boat. It is needed up to 200 watches later.
4. **Boat constraints on open consignments.** Used for pricing over ~30 watches (~4.5k tokens).
5. **Your own exposure profile.** Which goods, sides and landings carry your worst entries. This drives shielding and ownership.

**Decisions memory informs:**
- (a) writ naming;
- (b) writ quantity and taker trades (value posterior);
- (c) quote choice: which good to own, the move m, and which inventory to hold as a shield.

**Re-observation and the position.** Nothing is re-observable: boat lines never repeat, tiles are revealed once, and quotes are overwritten. The position does *not* show old quotes, past owners, boat outcomes, settled tiles, past writs, the opponent's tile or d.

**Cost of forgetting.** An 8k-token player recalls only ~55 watches, about 26% of the load-1 history. Roughly 75% of its writs are named blind.

## Questions drawn at use time
Each writ draws, at the moment of use:
- the holder (fixed by alternation);
- side × source × good (G+1) × landing (5 for boat sources) × window length (4) × window start (~190 at load 1).

That is about 2·(1·5·1·4·190 + 2·5·5·4·190) ≈ 84k predicates per Liable, or ~170k in total. The best answer to each is a (watch, price, quantity) triple, so a table of all answers would be about 1 Mbit.

The answer's worth also depends on state written later: the good's consignment at writ time. A turned-away entry's price only exists after its consignment settles. Because windows can be as short as 8 watches, nearly every entry is the best match for some predicate. The sufficient statistic is therefore the raw entry list itself, not a per-entry verdict table.

## Non-derivable record and the 1,000-token note
**Load 1 count:**
- About 1,248 boats, ~95% with an owner.
- Needed per boat entry:
  - side 1 bit;
  - good 2;
  - landing 2;
  - quantity 1;
  - source 1;
  - liable 1;
  - price ~3.5 bits (limits coarsened after settlement).
  - Total ≈ 11.5 bits, giving ~13.6 kbit.
- Drop ~20% whose prices are never worth exercising (buy ≥13, sell ≤2): ~11 kbit.
- Quote entries: 208 × (good 2 + price 3.5) ≈ 1.1 kbit.
- Open-consignment feasible sets: ~0.2 kbit.

**Totals:**

| load | kbit |
|---|---|
| 1 | ~12 |
| 2 | ~24 |
| 3 | ~48 |

Honest caveat: load 1 is below the 15 kbit target.

**Against the note.** The densest 1,000-token note (~6–8 kbit) holds about 55–65% of the entries. It must drop a random-looking share, because windows are uniform over the history. That loses ~40% of writ value, ~35 points per game, against boat-income differences of ~±25. A note written in ordinary language (~2–3 kbit) does far worse. This is not a state table maintained line by line. The list only grows, and a turned-away entry's price is completed only at settlement.

## Memory value under a uniform opponent model
All memory value comes from hard facts:
- served and turned-away outcomes (inequalities on hidden tiles);
- settled tiles, which re-price old turned-away boats;
- writ announcements;
- public quote prices and ownership, used as *terms*, not as evidence.

Nothing depends on inferring the opponent's tile from its bids.

## Reference player and the value of information
IS-MCTS fits. Information arrives only as a by-product:
- boats fill against quotes with immediate cash value;
- writ announcements come with a trade.

Writ naming is a move whose payoff the search evaluates directly from the public history and sampled tiles. There are no paid peeks.

Concealment and signalling are about 5% of the skill: quote levels leak tiles only softly. A better reference player is not required. The main search burden is evaluating long-horizon exposure, where rollouts with a slate-aware default policy help.

## Creativity: competing plans and the strategy book
**Plans:**
- **Flow maker:** own 2–3 centred slates and harvest boats, accepting exposure.
- **Lean book:** quote goods near settlement and let the opponent own young consignments.
- **Speculator:** build inventory through takes and writs on goods where you hold information, steering the slate to lure fills.
- **Shield-and-strike:** time positions at the limits around writ watches.

**Typical open positions:**
- As maker: re-quote your bleeding tar +2, take over the rival's well-priced rope, or quote salt, which settles in 2 watches. All are about equal.
- As taker: buy 2 versus buy 1 to keep capacity for the next writ.

**Book principles, each with a case where it is wrong:**
1. *Centre the slate on your posterior.* Wrong when the opponent owns a bleeding quote on another good: leave it bleeding and quote elsewhere.
2. *Avoid the ±6 limit.* Wrong when you are Liable at the next writ with bad entries on that side: the limit blocks the writ.
3. *As Holder, name the extreme remembered price.* Wrong when a near-equal entry is a turned-away boat of an open consignment, because its announced limit also reveals a pair sum you need.
4. *Don't own young consignments.* Wrong when your tile is extreme and boats are certain to fill profitably.
5. *Take every mispriced quote at full size.* Wrong late in a consignment when capacity is needed to absorb writ trades favourably.

## Learning: skill curve and records
**What a first-time player gets wrong:**
- quoting from its own tile and ignoring boat constraints;
- leaving stale quotes to bleed;
- ignoring writ exposure;
- never shielding;
- forgetting entries.

Each costs about 20–60 points.

**What 3–10 games teach (and why it transfers).** The lessons are structural, so they carry over to any deal:
- the noise model of boat limits;
- that exposure is a maximum over entries, not a sum;
- how settlement timing interacts with ownership;
- how to use limits as shields.

**Records.** A full load-0 record is ~7k tokens. A condensed record (quotes, takes, served boats, settlements, writs) is ~3.5k.

**Scripted-opponent habits:**
- **Tile-anchored maker.** Always moves the slate by the full 2 toward 3× its tile on the good with the largest gap. Records show quote moves revealing its tiles. Exploit: take against it, gaining ~15 points per game.
- **Never re-quotes its own goods.** Records show long gaps on quotes it owns. Exploit: never take over those goods and let boats bleed its stale quotes, gaining ~20 points.

## Tracks served
- **Memory: 4.** Long-range writs over raw, combinatorial entries. The bit count (~12 kbit) is somewhat under target.
- **Creativity: 4.** Good choice, ownership, shields and capacity are real competing plans.
- **Learning: 4.** Structural lessons transfer, and opponent habits are clearly visible in records.

## Seat balance
- Makers alternate and W is even.
- Writ holders alternate over an even number of writs.
- Tile roles are symmetric and initial consignments are staggered identically.
- Ties (rare, since cash is integer and widely spread) go to Player 2, to offset Player 1 quoting first. Adjust with komi if measurements show first-player share outside 40–60%.

## Why simple play loses
- **Random:** bleeds to boats and lets writs lapse.
- **First legal move:** drives good 0 down to ask 2 and loses every boat.
- **Greedy with a correct posterior:** takes well, but as maker it values only this watch. It ignores:
  - the standing quote's future boat flow;
  - entries it creates;
  - shields;
  - ownership timing;
  - capacity.

  Expected ≤35%, but this must be measured.

## Closest existing games and how this differs
- **Figgie and interview-style market-making games** (open-outcry or quote trading on a hidden count). This design differs by:
  - alternating, compulsory ±2 quotes on a persistent, owned slate;
  - mechanical boat fills against hidden-tile limits;
  - old quotes and turn-aways that become enforceable terms.
- **Ferryman's Assay:** price impact with assay seals, and no persistent terms.
- **Chartwire:** take-or-give quotes without a standing book.
- **Quill & Docket:** card-driven registry entries ruled on automatically. Here the Holder must *find* the best old watch under a fresh predicate, and the trade lands in today's consignment.
- **Millrace Writs and Brinebill:** forward writs and receipts, with no alternating maker/taker slate.

## Determinization sampler
- For each open consignment, maintain a 36-cell feasible mask over (opponent tile, C), or 6 cells after lading. Each boat or writ announcement updates it in O(36).
- The sample is exact and factorised:
  - (opponent tile, C) drawn uniformly from the feasible cells;
  - d drawn uniformly from values not yet elapsed;
  - future chance drawn from the priors.
- Cost is ~20 µs per sample.
- **Forgetful variants** rebuild the masks from the remembered lines only; this stays exact with respect to that subset. Forgotten watches' book entries are regenerated from the prior: boat specs, a slate random walk, and outcomes computed from the regenerated tiles. This is not conditioned on present cash and inventory, which is flagged as an approximation.

## Size estimate
- **Decisions per game:** 144 / 466 / 932 / 1,870.
- **Branching:**
  - maker ≤25;
  - taker 5;
  - naming ≤21;
  - quantity 3.
- **Action ids:** 25 + 5 + 21 + 3 = 54.
- **Chance nodes per boat:** 3 (good ≤5; side×quantity×pair 12; premium×landing 24).
- **Events per decision:** about 4.5.
- **Playout:** load 0 ~4 ms, load 1 ~25 ms.

## Risks
1. **Writ variance.** Entry luck may dominate. Tune writ size and frequency.
2. **Memory bits are under target at load 1.** If price coarsening compresses better than estimated, note players may pass the 0.60 test.
3. **Greedy or near-greedy makers may hold up** if boat flow dominates the long-horizon terms.

## Mechanics tags
alternating market maker; owned standing quotes; public-rule simulated demand; hidden-tile fundamentals; staggered random settlement; inventory limits as shields; enforceable historical terms; combinatorial recall writs; factorised constraint sampling
