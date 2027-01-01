# Ebbclock Assize

## Pitch (2 sentences)
Two fish factors buy from a harbour of crates on open ascending clocks. Guild buyers drop out at prices fixed by public formulas over hidden ground, boat and freshness values, and every recorded drop-out, stop price and payout becomes evidence. Each crate a factor buys is also an option for the rival, who may later seize it at the price where the rival themself dropped out, whenever a randomly drawn Assize writ names it.

## Components
- **Grounds** (6 / 8 by load). Each has a hidden Richness R ∈ {0,1,2}.
- **Boats** (6 / 8 / 10 / 12). Each has a hidden Care C ∈ {0,1,2}.
- **Crates.** Catches of k crates (k = 8 at load 0, 12 otherwise), lettered a, b, c and so on. Each crate is publicly **cod** or **herring**, is chalked **High** or **Low**, and has a hidden Freshness F ∈ {0..5}.
- **Chits** giving true R or C values.
- **Coins**, kept behind screens.
- **The Store**, a non-player stack of crates.
- **The Writ deck**, a grammar of drawn clauses.

## Rules
**World.** Chance deals R for every ground, C for every boat, and F for every crate as its catch arrives. A crate's value is V = R(ground) + C(boat) + F. High chalk means F ≥ 3.

**Setup.** Each player privately receives chits for 2 random grounds and 2 random boats (1 and 1 at load 0). Each player gets 15 coins per game day.

**Days.** The game lasts D days. Each day has 5 catches followed by one Assize. Today's Demand d is posted:
- Day 1: d = 2.
- Later days: d = 2, 1 or 0 if the players together bought ≤10, 11–25 or ≥26 crates the previous day.

**Catch.** The arrival line names the catch number, its boat, its ground, and each crate's kind and chalk. The Guild holds a hidden ceiling on every crate:
- cod: the Monger, ceiling = R + F + d
- herring: the Salter, ceiling = C + F + d

**Clock.** The price starts at d. The two players alternate decisions, starting with the catch lead (the lead alternates every catch).
- **While both players are in:** Raise1, Raise2, or Drop. A Drop is logged with its price and becomes that player's binding **drop-out record** for these crates.
- **When one player is alone:** Raise1, Raise2, or Stop.
- **Guild exits:** whenever the price passes a crate's ceiling, the Guild leaves it. The log names the crate and its exact ceiling, and the crate is *freed*.
- **Price cap:** at price 15, Raise is illegal.

**Stop at price q.** The stopper buys freed crates in letter order, at q each, while they can afford them. Every other crate goes to the Store at q. Each crate the stopper buys is opened privately: the buyer alone sees its F.

**Assize.** Chance draws a Writ. A Writ has two clauses from different families plus a basis.
- *Families:*
  - ground = g
  - boat = b
  - kind
  - chalk
  - sold on days a..a+2
  - catch stop price ≥ t, or ≤ t
  - bought by its catch lead, or by the non-lead
  - freed by a Raise2, or by a Raise1
- *Basis:* Ground (pays R), Boat (C), Fresh (F), or Whole (V).
- A crate matches if both clauses hold.

The Assize then runs in three steps:
1. **Claims.** The Assize lead (alternating by day) acts first, then the other player. Each may Pass, or name a catch number digit by digit.
   - Every crate of that catch that matches the Writ and is held by the opponent passes to the claimant.
   - The claimant pays the opponent a **strike** per crate, while affordable, in letter order. Strike = claimant's drop-out record on that crate's last clock + 2; if the claimant has no record there, that clock's stop price + 2.
   - If the named catch holds no such crate, the claimant pays the opponent 1.
2. **Dividend.** Each matching crate held by a player pays its holder its basis value from the bank. Payouts are logged crate by crate.
3. **Release.** Up to 4 matching Store crates (oldest first) are re-sold together on one clock as a catch, using today's d, with the Assize lead as lead. Unbought crates return to the Store.

**End.** After the last Assize, every player-held crate is assayed publicly and its holder scores V. Score = coins + sum of V. The higher score wins. On a tie, the player who did not lead catch 1 wins.

**Observation.** Everything is public except each player's chits and the F values seen in their own opened crates.

**Position shown:**
- day and d
- the current catch: kinds, chalks, current price, who is in, crates freed so far with their ceilings
- the current Writ
- own coins, own chits
- own crate ids, grouped by catch, with no F and no price shown
- the opponent's crate count and the Store's crate count

**Position NOT shown:**
- past exits, stops and drop-outs
- F values seen earlier
- which crates the opponent holds, and their coins
- the Store's contents
- past dividends
- any score

## Load parameter
| | Load 0 | Load 1 | Load 2 | Load 3 |
|---|---|---|---|---|
| Days × catches | 6 × 5 | 20 × 5 | 40 × 5 | 80 × 5 |
| Grounds / boats | 6/6 | 8/8 | 8/10 | 8/12 |
| Crates per catch | 8 | 12 | 12 | 12 |
| Crates in game | 240 | 1,200 | 2,400 | 4,800 |
| Writ day-window range | 6 | 20 | 40 | 80 |

**Per-catch cost.** A catch takes about 4 decisions: about 2 while both players are in, about 2 for the player left alone. Its log lines:

| Line | Count | Tokens each | Tokens |
|---|---|---|---|
| Arrival (chance) | 1 | ~45 | 45 |
| Decisions | 4 | ~10 | 40 |
| Exit lines (one per raise, listing crates and ceilings) | ~4 | ~22 | 88 |
| Result | 1 | ~40 | 40 |
| Private opening (own history only) | — | ~25 | ~12 average |
| **Total** | | | **~225** |

**Per-Assize cost.** About 5 decisions (claims plus a release clock). Lines:

| Line | Tokens |
|---|---|
| Writ (chance) | ~25 |
| Claims | ~35 |
| Dividend list (counted as chance) | ~70 |
| Release clock | ~130 |
| **Total** | **~260** |

**Load 1:**
- Decisions: 100 × 4 + 20 × 5 = **500**.
- Tokens: 100 × 225 + 20 × 260 ≈ **28k words-based**. The lines are digit-dense (crate ids, ceilings), so real tokens should be about 30–34k.
- That is about 60 tokens per decision.

**Other loads:**

| Load | Decisions | History tokens |
|---|---|---|
| 0 (8-crate catches ≈ 170 tokens each) | ~130 | ~6.5k |
| 2 | ~1,000 | ~60–65k |
| 3 | ~2,000 | ~120–130k |

**Chance share.** Arrivals (45 per catch), Writs (25) and dividend lists (70) make up about 6.4k of 30k at load 1, roughly **21%**. Everything else is actions and their mechanical consequences.

Information that matters grows with load: more hidden boats, more persistent crates, and deeper Writ windows.

## Hidden information and chance
**Hidden information:**
- R and C: 16–20 shared values.
- F per crate.
- Each player's chits, which differ.
- The F values each player saw when opening crates. These are private: the holder knows them, the rival does not.

**How hidden values come to light:**
- **Exits.** Exact for every freed crate: R+F+d or C+F+d.
- **Store crates.** Only a lower bound: ceiling ≥ stop price.
- **Chalk.**
- **Dividends.** Exact R, C, F or V of named crates.
- **The final assay.**

Each observation ties a shared component to a per-crate one, so later fragments re-value old crates. For example, a Boat dividend fixes C(Wren), which turns every old herring exit on Wren into an exact F, and so an exact V.

**What chance decides:** catch composition, the Writs, and the deals. Chance decides what is known, not prices: prices come from players' raises against formula ceilings.

## Market dynamics
**Price setters:**
- Both players' raises move the clock.
- The Guild's public formulas set reservation prices from hidden states.
- Players' buying volume moves tomorrow's Demand (glut lowers every ceiling by up to 2). Heavy buying today cheapens tomorrow for both players, which makes it a timing gamble.

**Uniform-price residual supply.** The player left alone chooses a stop price q. Raising frees more crates but raises the price of all of them. The freed crates are adversely selected: they are the ones whose formula value is lowest. A cod crate is worth to the player (ceiling − d) + C. So cod profit hinges on Care, which the Monger ignores, and herring profit hinges on Richness. A player's chits make them the informed buyer on some catches and the uninformed buyer on others.

**Speculation:**
- Crates bought early collect more expected dividends.
- Releases re-price old Store crates under today's d.

**Settlement:** dividends at drawn Assizes, the final assay, and claim strikes.

**Zero-sum limits.** Players never trade voluntarily. The only transfer between them is the **forced claim at a recorded strike**, which works like a call option written automatically by every purchase:
- The holder knows F, having opened the crate.
- The claimant knows exits plus whatever components they have deduced.
- Each side expects to win on different information.

**Binding drop-outs.** A drop-out sets the dropper's future strike. Dropping at the opening writes a cheap option on everything the rival buys; fighting on raises the price the rival pays now but makes your own later strike dearer.

**Not an obvious equilibrium.** The Guild's ceilings carry the hidden component the players lack, and claim exposure is random and limited to one catch per Assize. As a result, no single stop rule dominates.

**Hard constraints a sampler sees:**
- exact exits and Store bounds
- chalk
- own F values
- chits
- dividend values
- stop and drop prices that fix strikes

## Why it is strategically deep
**Tensions:**
- Each decision to raise frees crates but taxes all of them.
- Dropping early is both a pass and the purchase of a cheap option.
- Coins are scarce. About 300 coins at load 1 buy perhaps 60 crates out of 1,200. Coins are wanted for catches, for claims and for releases.
- Crates bought cheap and high in value invite claims. Crates bought expensive are claim-proof but thin.
- Glut timing: buying heavily today discounts tomorrow for the rival too.

**Reading the opponent is mechanical, not psychological:**
- The opponent's holdings, strikes and coins follow exactly from the public log.
- So does their exposure to your claims.
- Their chit-driven edges show only as hard outcomes, namely which crates they actually hold.

## What a player must remember
| Fact | Appears | Used | Decision informed |
|---|---|---|---|
| Kind and chalk of each crate | arrival line | any later Writ matching it, up to 20k tokens later | which catch to claim |
| Exact exit ceilings | during the clock | when a later dividend reveals R or C, turning ceilings into exact V | claim targets; stop prices on new catches of that ground or boat |
| Who holds which crates, after claims | result and claim lines | every Assize | claim; dividend expectation |
| Own drop-out records and stop prices | clock lines | strike cost of any claim | claim profitability |
| Store crates' lower bounds and pairs | result lines | when a release names them, possibly 15k tokens later | release bidding |
| Own opened F values | private line | claim defence, final planning | whether to buy more of the pair |
| Opponent's coins (sum over log) | throughout | price wars, claim affordability | raise or drop |

**Kinds of decision memory informs:** at least three — clock raise/stop/drop, claim targeting, and release bids.

**Re-observation:** essentially never. Exits occur once per crate. Dividends name a crate only when a random Writ matches it.

**Cost of forgetting:**
- Claims miss (−1 coin), or pay strikes above value.
- You fail to seize high-V crates that the rival bought cheaply.
- You misprice catches whose component was revealed long ago.

## Questions drawn at use time
Each Writ is two clauses from 8 families plus a basis.

| Load | Distinct two-clause predicates | × 4 bases |
|---|---|---|
| 1 | (Σsize² − Σsize²)/2 with sizes 8,8,2,2,20,16,2,2 → (60² − 800)/2 = 1,400 | 5,600 |
| 3 | 4,688 | 18,800 |

The answer to a Writ is a set of crates partitioned by holder. That answer also depends on later claims and releases (state written later) and on catch-level raw facts: day, stop price, who bought, and the size of the raise that freed a crate. The Writ's clause values are drawn on the spot, so no precomputed table of answers is smaller than the per-crate record itself. The only compact structure is the record.

## Non-derivable record and the 1,000-token note
**Load 1 count (honest):**

| Item | Per-unit bits | Units | Bits |
|---|---|---|---|
| Kind + chalk | 2 per crate | 1,200 | 2.4k |
| Ceiling knowledge (35% exact ≈ 2.6 bits beyond chalk ≈ 1.6; Store bound ≈ 1) | ≈ 1.2 per crate | 1,200 | 1.45k |
| Holder (mostly Store) | ≈ 1 per crate | 1,200 | 1.2k |
| Freed-by-Raise2 flag | ≈ 0.5 per crate | 1,200 | 0.6k |
| Catch: pair 6, stop 3, drop 3, winner 1 | 13 per catch | 100 | 1.3k |
| Own F not derivable | | | 0.2k |
| Dividend facts beyond exits | | | 0.3k |
| **Total** | | | **≈ 7.5 kbit** |

| Load | Record |
|---|---|
| 1 | ≈ 7.5 kbit |
| 2 | ≈ 15 kbit |
| 3 | ≈ 31 kbit |

**Honest verdict.** The load-1 record is **below the 15-kbit target**. It is about 1–1.5× what a perfectly dense 1,000-token note could hold.

**Best note at load 1:**
- the R/C posterior
- per-catch rows (pair, stop, drop)
- 12-bit holder masks
- kind and chalk masks
- 2-bit F estimates

To fit, it must drop the Raise2 flags, the Store bounds and about a third of the F detail. That costs:
- misjudged releases
- some Writ matches on the trajectory family
- wrong claims on crates whose F was unresolved at the time the note was written

The record is not a small current-state table maintained line by line: almost every crate stays claimable or releasable to the end. But it is a big per-crate table, and the margin over a perfect note is modest at load 1. We expect the summary filter to pass clearly only at loads 2–3.

## Memory value under a uniform opponent model
All memory value comes from rule-produced facts:
- exits (formula values of hidden states)
- Store bounds
- dividend values
- chalk
- the opponent's holdings and strikes, which are mechanical consequences of logged actions
- own opened F values

Nothing depends on interpreting the opponent's bids. A Drop is informative only as a binding strike, never as a signal.

## Reference player and the value of information
Information arrives as a by-product:
- raising frees crates (mechanical value) and shows exits
- buying shows F
- dividends are automatic

No action exists only to buy information. Claim and release values are computed inside each sampled world from constraint-consistent F values, so search correctly credits being well informed at claims.

**Invisible to search:** choosing to raise partly in order to see exits. We estimate this is under 10% of skill.

**Concealment and signalling:** near zero, because there are no hidden choices to conceal.

Guided IS-MCTS should be adequate.

## Creativity: competing plans and the strategy book
**Viable plans:**
1. **Trawler.** Buy volume on catches where your chits give the ignored component, accepting claim exposure.
2. **Raider.** Drop early everywhere to hold cheap strikes, keep coins, and live on claims and dividends from seized crates.
3. **Store speculator.** Let high-F crates pass to the Store, track their bounds, and buy them at releases on low-Demand days.
4. **Glut timer.** Buy heavily to depress tomorrow's ceilings when you hold coins and the rival does not.

**Open positions:**
- Stop now with 3 crates, or raise once more for 5.
- Claim catch 17 (two crates, V known, strike 6) or catch 42 (one crate with a likely V of 8, strike 4).
- In a price war, drop early to cheapen your strike, or stay to tax the rival.

**Book principles, each with a situation where it is wrong:**
1. *"Never stop above d+3."* Wrong late in the game, when few Assizes remain, so claim exposure is small.
2. *"Drop at the opening when uninformed."* Wrong when the rival's coins are nearly gone, so your cheap strike can never be exercised by a funded rival.
3. *"Claim the catch with most matching crates."* Wrong when the strike exceeds the known V of those crates.
4. *"Herring follows Richness; buy herring from rich grounds."* Wrong on d = 2 days, when ceilings already absorb it.
5. *"Avoid glut days."* Wrong when Store releases are due, since releases price at low d.

## Learning: skill curve and records
**First-timer errors:**
- ignoring adverse selection, so they overpay for low-F freed crates
- confusing which component each Guild buyer ignores
- stopping high and being claimed at cheap strikes
- going broke before releases

The cost is typically 15–30% of the score.

**Lessons from 3–10 games** transfer across deals because they are structural, not deal-specific:
- the kind-to-component mapping
- the asymmetry between strike and stop price
- keeping a coin reserve
- pricing early crates for their dividend stream

**A load-0 record** (about 6.5k tokens; ~4.5k in compact tabular form without private lines) shows stops, drops, claims and payouts, so mistakes can be audited.

**Scripted habits:**
- **(a) Always drops at the first decision on herring.** It never contests herring, and its strikes there are always d+2, so you can buy herring freely, but only up to the point where its cheap claims would hurt. Exploiting this gains roughly 8–12%.
- **(b) Never claims, and stops only when all crates are freed.** It overpays and its holdings are never contested. You can raid it with claims and leave it the low-F crates. Exploiting this gains roughly 15%.

## Tracks served
- **Memory: 3/5.** Writs land on arbitrary old raw facts, but the load-1 record (≈7.5 kbit) is near note capacity. The design is strong at loads 2–3.
- **Creativity: 4/5.** Option, volume and speculation plans stay viable to the end, and many stop/claim choices are close.
- **Learning: 4/5.** The structural lessons (adverse selection, strikes, coin reserve) are visible in records, and the scripted habits are exploitable.

## Seat balance
- The catch lead alternates every catch.
- The Assize lead alternates by day.
- The tie-break goes to the non-lead of catch 1. Ties are rare because scores run into the hundreds.

Claiming first matters little, since claims usually target different catches.

## Why simple play loses
A greedy player with a correct posterior buys every crate with positive immediate EV. It ignores:
- claim exposure at the rival's cheap strikes
- coin needs for claims and releases
- the glut it hands the rival

It also never drops early to write options. Random and first-legal players overpay and go broke. We expect each of them to score at most about 35% against search.

## Closest existing games and how this differs
**Real-world precedents.** The clock comes from real Dutch fish clocks and spectrum clock auctions. Here, though, the residual supply is revealed by formula exits over shared hidden components, and purchases become options for the rival.

**Published games:**
- *Fresh Fish* has expropriation by auction. There is no hidden value inference and no recorded strike.
- *Kuhhandel* has forced trades, settled by sealed counter-bids.
- *Hab & Gut* has hidden cards driving prices, with no clocks.

**Games already designed for this benchmark:**
- *Ferryman's Assay*: hidden seals and trade impact, without clocks or options.
- *Spurious Hands*: late verdicts naming old lots, but provenance chains instead of formula exits and strikes.
- *Millrace Writs*: old sum reports and cut-and-choose instead of clocks.
- *Brinebill* and *Chartwire*: no ascending residual-supply clock and no binding drop-outs.

## Determinization sampler
**Given R and C**, each crate's F domain is the intersection of its constraints:
- exit equality
- Store bound
- chalk
- own observation
- dividend

The F values are then independent. Each crate contributes |domain(R_g, C_b)| to a pair factor ψ_gb(r, c), which is updated incrementally as new lines arrive.

**Marginal over R.** Enumerate all 3^8 = 6,561 R-vectors with numpy:

π(R) ∝ prior · Π_b Σ_c Π_g ψ_gb(R_g, c)

This is about 2M operations (~5 ms) and is cached per decision.

**Drawing one world:**
1. Sample R from π.
2. Sample each C_b from its conditional.
3. Sample the vectorised F values.
4. Assign the opponent's chit identities uniformly.

This costs about 0.3 ms per world. Future chance is sampled on the fly.

**Subset view (present only, last 8k tokens, or a note):**
- Each retained line or note fact becomes a factor.
- Factors whose crate pair is unknown are dropped.
- The opponent's holdings are sampled as a uniform subset of the crates not known to be your own, matching the visible counts.

## Size estimate
| | Load 0 | Load 1 | Load 3 |
|---|---|---|---|
| Decisions per game | ~130 | ~500 | ~2,000 |

- **Branching:** 2–3 options in clocks, 11 in claim digits.
- **Action ids:** 15 (Raise1, Raise2, Drop, Stop, Pass, digits 0–9).
- **Events per decision:** 1–3.
- **Random playout:** load 0 ≈ 3 ms; load 1 ≈ 15–25 ms in Python.

## Risks
1. **Summary filter at load 1.** The record is only about 1–1.5× a perfect dense note. At load 1 the memory edge may fall below 0.60 against the best summary.
2. **Claim balance.** Strike = drop + 2 may make early dropping too strong. Tune the +2, or the cap of one catch per claim, in self-play.
3. **Components resolve mid-game.** Once R and C are known, late catches become near-perfect-information. Hidden-information value then rests on F, on memory, and on the rival's private chits.

## Mechanics tags
open ascending clock; uniform-price residual supply; formula-ceiling non-player buyers; recorded binding drop-outs; forced claims at recorded strikes (options); drawn combinatorial writs; dividends; releases; hidden shared components; adverse selection; glut-driven demand
