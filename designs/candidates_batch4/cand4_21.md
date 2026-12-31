# Chartwire

## Pitch (2 sentences)
Two rival map-brokers trade sealed survey dossiers through a neutral Exchange. Some couriers lie, and either broker may doctor a dossier before reselling it. Each broker then prices land contracts against an opponent whose beliefs they partly planted, so winning depends on remembering who has read what, from whom, and when.

## Components
- Map of R regions with 6 sites each (A1–A6, B1–B6, …). Each site has a secret value from 0 to 5.
- C courier names. Exactly half of them are secretly Crooked.
- The Dossier Book: a fixed, published table of 900 templates. Each template lists 4 clauses and either marks one clause with a direction (up or down) or marks nothing.
- Dossier cards. The back shows the courier. The face shows 4 clauses.
- The Exchange: a row of face-down slots numbered from the left, at most 9 cards.
- Contract cards (3 sites each), coins, and a score track.

## Rules
**Setup.** The load table gives R (regions), C (couriers) and N (seasons). Chance deals every site a value from 0 to 5. Chance then secretly marks exactly C/2 couriers Crooked. Each player starts with 10 coins and an empty hand (hand limit 4). The Exchange starts empty.

**Dossiers.** Templates use three clause kinds:
- Band: "A2 High" (Low = 0–1, Mid = 2–3, High = 4–5).
- Order: "A2 > C5" (or =, <).
- Trio: "A2+C5+F1 = 8".

When a dossier is posted, its clauses state the current true values. The exception: if the courier is Crooked and the template marks a clause, that clause is printed shifted in the marked direction. Shift rules:
- Band moves one band, cyclically.
- Order moves one step around the cycle >, =, <.
- Trio moves ±1; if that leaves 0–15, it moves the other way.

**Seasons.** The game has N seasons of 8 rounds. At each season start, chance charters a region uniformly from all regions except last season's. Quoter and responder alternate every round. P1 quotes first in odd seasons and P2 quotes first in even seasons.

**Round.**
1. **Post.** Chance draws 3 dossiers (a courier, then a template) and places them face-down at the right end of the Exchange. Chance draws this round's contract: 3 distinct sites of the chartered region. On every third round of the game, chance resurveys one site outside the chartered region, giving it a new value 0–5. Everyone is told which site was resurveyed, but not its new value.
2. **Broker.** The quoter takes exactly one action:
   - Buy slot k: pay 2 coins, hand must be below 4. Take the card and read it.
   - Sell hand card j: gain 1 coin; the Exchange must hold fewer than 9 cards. Next decision: choose Truthful, or Doctor (clause 1–4, up or down), which rewrites that clause shifted. The card then goes face-down to the right end.
   - Audit hand card j: pay 2 coins (see below).
   - Pass.
3. **Quote.** The quoter names q from 0 to 15. The responder chooses Take (the responder owns the contract) or Give (the quoter owns it). The owner pays q coins to the bank. Coins may go negative.
4. **Leak.** While the Exchange holds more than 5 cards, the leftmost card is turned face-up for both players and then discarded face-down.

**Audit.** The audited card leaves play. A public verdict states:
- its courier;
- whether the courier shifted a clause, which exposes the courier as Crooked;
- every player who doctored the card since it was posted.

Each named player pays 3 coins to the auditor. The card's face is not shown.

**Season end.** Each contract's 3-site sum is revealed, and its owner scores that many points. The chartered region does not drift during its own season.

**Observations.**
- Public: charters, contracts, postings (courier and slot), Buy (slot only), Sell (courier and new slot), audit verdicts, quotes, responses, leaks (full face), resurveyed sites, and settlements.
- Private: only the buyer reads a bought face, and only the seller knows what they wrote when selling.

**End.** The game ends after season N settles. Score = coins + points; the higher score wins. P2 wins exact ties (komi ½). The game lasts exactly 8N rounds with at most 4 decisions per round.

## Load parameter
| load | regions / sites | couriers | seasons / rounds | decisions | history at last decision |
|---|---|---|---|---|---|
| 0 | 5 / 30 | 4 | 5 / 40 | ~126 | ~8.5k |
| 1 | 10 / 60 | 6 | 19 / 152 | ~480 | ~32k |
| 2 | 20 / 120 | 8 | 38 / 304 | ~960 | ~65k |
| 3 | 40 / 240 | 10 | 76 / 608 | ~1,920 | ~130k |

**Decisions per round:** 1 broker action + 0.15 sell-mode (sells are about 15% of broker actions) + 1 quote + 1 response ≈ 3.15.

**Tokens per round in a player's own log:**

| Line | Tokens per round |
|---|---|
| Header and contract | 20 |
| Posting | 18 |
| Broker line | 12 |
| Own read or sell face (~0.5 per round × 36) | 18 |
| Quote | 9 |
| Response | 12 |
| Leaks (~2.7 × 36) | 97 |
| Resurvey (⅓ × 24) | 8 |
| Settlement, amortised | 15 |
| Audits | 4 |
| **Total** | **≈213** |

That is about 68 tokens per decision. Totals:
- load 1: 152 × 213 ≈ 32.4k tokens;
- load 2: 304 × 213 ≈ 64.8k tokens;
- load 3: 608 × 213 ≈ 129.5k tokens.

**What grows with load.** Doubling the regions doubles the gap between charters of the same region:
- ~80 rounds ≈ 17k tokens at load 1;
- ~320 rounds ≈ 68k tokens at load 3.

Site lifetime between resurveys also doubles (~160 rounds at load 1). More couriers means more trust variables to remember. Clause density per site stays constant, so difficulty does not drift while the remembered state doubles.

## Hidden information and chance
Hidden state:
- **World:** site values and the timeline of resurveys.
- **Couriers:** which ones are Crooked.
- **Market:** faces of cards in the Exchange, of cards the opponent bought, and of discarded cards.
- **Opponent's private items:** their hand faces and every doctoring they did.

Chance only decides what is posted, chartered, contracted and resurveyed. Values are fixed between public resurveys, and contract values never change after being drawn. Points come only from pricing better than the opponent: a fully informed quoter quotes the true sum and gains nothing. So luck shifts who knows what, while skill decides who profits. Occasional reveals by choice exist (selling, auditing), but there is no forced-reveal loop.

## Why it is strategically deep
Several viable plans:
- **Hoarder:** buy trusted couriers' cards just before they leak. This gives private information and denies the free leak to the opponent.
- **Poisoner:** resell doctored cards from couriers the opponent trusts, timed so that they buy them or so that they leak publicly.
- **Auditor:** audit suspicious resales to collect fines and expose Crooked couriers.
- **Banker:** sell stale or already-public truths for coins.

Concrete tensions:
- Buying costs coins now for an edge that may only pay off when a random future region is chartered.
- Selling truthfully earns a coin but educates the opponent.
- Doctoring risks a 3-coin fine, but only for cards that end up in a hand. Doctored leaks are unpunishable cheap talk, and only a player who remembers provenance can discount them.

Reading the opponent:
- A quote exposes the quoter's beliefs.
- Take/Give exposes the responder's beliefs relative to q.
- Purchase timing and couriers show what the opponent might know.

Best exploitation example: you know the opponent bought your doctored "H3 High" five seasons ago. You also know they never audited it. On H3 contracts you quote slightly above the true value as quoter (they Take), and as responder you Give against their inflated quotes.

## What a player must remember
The current position does NOT show:
- any discarded or leaked face;
- the faces of cards you sold;
- which Exchange slots are resales and by whom;
- past quotes, responses and purchases;
- past settlement sums;
- the resurvey history;
- audit verdicts;
- courier types;
- which cards the opponent has read.

It shows only: round and season, the chartered region, this season's contracts with owner and price, both players' coins and points, Exchange courier backs, the opponent's hand backs, and your own hand faces.

| Fact | Appears | Used | Cost of forgetting |
|---|---|---|---|
| Leaked clauses with courier | every round | at the charter of that region, ~80 rounds / 17k tokens later (load 1) | 1–3 points per misquoted contract |
| Previous settlement sums of a region, plus which of its sites were resurveyed since | season end | its next charter, ~17k–68k tokens later | the exact anchor for 6 sites |
| Courier of every clause | posting | when an audit or settlement exposes that courier, possibly 100+ rounds later | all of that courier's old clauses become misweighted |
| Slot provenance (whose resale leaked or was bought) | sale; tracking over 1–3 rounds | at charter | trusting planted lies |
| Own sold faces, doctoring, and whether the opponent bought them | sale | when the opponent quotes or responds on those sites, much later | losing the main exploitation edge |
| Opponent's past quotes and responses with context | each round | re-read after settlements and exposures | loss of the opponent model |
| Order of resurveys versus clauses | throughout | when combining clauses | treating void clauses as live |

## Why it is hard to summarise
**Best 1,500-token note:**
- per-site estimates for 60 sites (~300 tokens);
- courier suspicion scores (~50);
- region anchors with resurveys folded in (part of the per-site table);
- ~40 suspect resale clauses (~400);
- the opponent's planted misbeliefs (~250);
- a condensed opponent purchase and quote profile (~300).

**What it loses:**
1. **Re-interpretation.** Per-site estimates mix clauses under the trust held at the time. When a courier is later exposed (at load 1 roughly 30% of the clauses a player sees come from Crooked couriers), un-mixing needs the raw clauses, and a full player has hundreds of them.
2. **Joint constraints.** Order and Trio clauses couple 2–3 sites. Marginals discard that coupling, so when an anchor or resurvey changes one site, its partners cannot be updated.
3. **Locating the lie.** A Crooked courier shifts exactly one clause, and only on marked templates. Finding which clause needs the whole dossier together with later facts.
4. **Behavioural evidence.** A past quote is informative only together with what the opponent could have read by then.

**Memory-aid table.** A printed table would list every seen clause with courier, round and provenance, plus settlements and verdicts: about 1,000 rows, or ~10k tokens at load 1. Honestly, such a complete table captures most of the world-value edge. The full history keeps only behavioural inference (quotes, responses and purchase timing in context) and some ordering subtleties. The design's claim is against short notes, not against a complete printed clause table.

## Seat balance
- Quoting is a disadvantage (the responder has the option). Roles alternate every round, each player quotes 4 times per season, and the first quoter alternates by season.
- Only the quoter brokers, so brokering opportunities are equal.
- Neither player acts last in a way that sees outcomes: settlement happens after all quotes.
- Komi ½ to P2 is purely a tie-break. Scores are integers with a spread of tens, so ties are expected around 3%. Adjust komi if self-play shows a skew.

## Why simple play loses
- **Greedy one-move player:** never pays 2 coins for information that pays off later, never audits, and sells truths for +1. It quotes on public knowledge only, so the opponent's private edge and planted lies bleed it on every contract.
- **Random player:** a random q loses about E|v−q| ≈ 5 points per quoted contract.
- **First-legal-move player:** always buys slot 1 (the card about to leak for free anyway) and always quotes 0, so the opponent takes every contract free and wins by about 25 points per season.

The deep advantage comes from deciding when information is worth paying for and from exploiting the opponent's beliefs. A 1000-simulation search that models those beliefs should clearly beat a 10-simulation one.

## Closest existing games and how this differs
**Cryptid** (clue deduction about a hidden map):
- Cryptid's clues are honest and fixed.
- Here clues are bought, resold, doctored and leaked.
- Here the world drifts, and nobody deduces a single location.

**Figgie / market-making games:**
- Those use continuous two-sided trading of goods.
- Here each contract has one quote and one Take/Give on a hidden sum.
- The edge comes from tracked information provenance, not order-book play.

**Sheriff of Nottingham** (declared contents, inspection with penalties):
- Here the "inspection" is an audit of an information card, possibly long after the lie.
- The penalty exposes third parties (couriers), and lies can be laundered through public leaks.

There are no bids or bluff-calls; this is a single quote with a take-or-give response.

## Determinization sampler
Variables:
- one value variable per (site, survey epoch) touched by a remembered clause or settlement;
- C courier bits, with exactly C/2 Crooked;
- for each opponent resale I later read: a doctoring choice (none, or clause × direction: 9 options).

Given the discrete choices, every remembered clause is a hard constraint. Crooked shifts are deterministic from the template, so they are inverted directly. Settlements and audit verdicts are also hard constraints.

Procedure:
1. Run Gibbs sweeps over the courier and doctoring choices, warm-started from the previous sample.
2. For each proposal, run randomized backtracking with forward checking over the value variables (domain size 6, sparse constraints) to test consistency and draw a world.
3. Unseen faces (opponent purchases, Exchange cards, forgotten leaks) are redrawn from the chance prior: courier, then template. Their text follows from the sampled world.
4. The opponent's doctoring of unseen resales is drawn from a fixed prior (30%).

The method is near-exact (MCMC), with about 150–400 variables at load 1 and a cost of 1–3 ms per sample. All chance is explicit: values, courier marks, charters, contracts, resurveys, posting courier and template. A forgetful sampler simply drops forgotten constraints and redraws those outcomes.

## Size estimate
- **Decisions:** ~126 / 480 / 960 / 1,920 at load 0 / 1 / 2 / 3.
- **Branching:**
  - broker ≤ 18 options (buy ≤ 9 + sell 4 + audit 4 + pass);
  - sell-mode ≤ 9;
  - quote 16;
  - response 2.
- **Action ids:** buy 9, sell 4, audit 4, pass 1, truthful 1, doctor 8, quote 16, Take/Give 2 = 45.
- **Chance nodes:** templates use two nodes of ≤ 30 outcomes each. Region choices above 30 are split into two nodes. About 11 chance nodes per round, so a load-1 playout is ~1.7k chance steps plus 480 decisions, roughly 15 ms in lean Python.
- **Events per decision:** about 4.5 log lines.

## Risks
1. **The world may become too solvable from public leaks.** Short notes would then hold solved values and the summary edge collapses. Tuning knobs: clauses per dossier, posts per round, resurvey rate, share of Crooked couriers.
2. **The skill signal may be noisy.** Single quotes with a responder option could reward information luck over judgement. Self-play variance must be checked, and the stake (q range) or season length tuned.
3. **Memory effects may not show in search players.** MCTS with a short sampler chain may not exploit long-range re-interpretation (courier exposure, planted misbeliefs). Sampler mixing under many doctoring choices could also be slow at load 3.

## Mechanics tags
information brokerage; provenance tracking; unreliable informants; doctored resale; audits with fines; take-or-give pricing; drifting hidden world; random charter order; joint constraint deduction
