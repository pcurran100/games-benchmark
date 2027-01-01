# Overdue Book

## Pitch
Two underwriters write lines on a steady stream of voyages. Each ship hides its hull strength, and each route hides a reef that each player half-knows. Overdue risk is traded against a public Room whose quotes move with every fill and every loss report, and every few rounds the Adjusters draw a ruling over the raw ledger (who wrote or held which lines, on what, when, at what premium, with what fate) and the two players bid for its proceeds.

## Components
- **Fleet** of named ships (24 / 48 / 56 / 64 by load), each with a hidden **Hull** 4–7, plus a list of replacement names.
- **Routes**: 5 (load 0: 4). Each has a public **Quote** track (1–8) and a public **Sea table** (probabilities of Sea 0/1/2/3, differing by route).
- **Reef tiles**: each player holds one face-down tile per route, value 0–2. A route's Reef is the sum of both players' tiles.
- **Survey cards**: one per ship, showing its Hull. It goes exclusively to the first player who writes that ship's lead line.
- **Cargoes**: 6 (load 0: 4), each with a public price track (3–9).
- **Slip cards** for unreported voyages, **Overdue price** markers, cash, and **Ruling** cards assembled from chance draws.

## Rules
**Setup.** Each ship gets a hidden Hull (uniform 4–7). Each player is dealt, privately, one Reef tile (uniform 0–2) per route. Quotes start at 3, cargo prices at 6, cash at 30. Player 1 leads odd rounds and Player 2 leads even rounds. The leader acts first in every phase.

**Each round r = 1…R:**
1. **Weather.** Each route draws a Sea value (0–3) from its table. Every voyage at sea on that route adds it to the voyage's damage. A voyage whose damage reaches its Hull is lost now (casualty round r).
2. **Prices.** Each cargo price moves −1, 0 or +1 (equally likely), staying within 3–9.
3. **Landfall.** Each surviving voyage in its due round adds its route's Reef to its damage. If the total reaches its Hull, it is lost (casualty round r); otherwise it arrives. Finished voyages are not announced.
4. **Reports.** Each finished, unreported voyage is reported with probability 2/3 if it arrived and 1/3 if it was lost.
   - A loss report names the casualty round. Each line's current holder pays the cargo's price in that round.
   - The lost ship is replaced by the next name, with a fresh Hull and an unclaimed survey card.
   - Each loss report raises its route's Quote by 1.
   - Reported voyages leave the table.
5. **Offers** (r ≤ R). K voyages are drawn attribute by attribute: a ship whose last voyage is reported, a route, a cargo, and a duration of 2–4 rounds. Each voyage has a **lead line** (premium = route Quote) and a **follow line** (Quote − 1, minimum 0).
6. **Subscription.**
   - Players alternate: either write the next open line of an offered voyage (receiving its premium) or pass. Passing, or writing your second line, ends your subscription for the round.
   - Writing a lead line gives you that ship's survey card if it is unclaimed.
   - Unwritten lines go to the Room.
   - Each route's Quote then falls by 1 (minimum 1) for every two lines players wrote on it. Voyages sail.
7. **Overdue market.** A finished, unreported voyage is **overdue**. Its price O is 2 in the round after its due round, rises 1 each round, moves with trades, and stays within 1–9. Players alternate single actions until both pass, with at most two actions each. An action names one of the ten oldest overdue voyages, then:
   - **Cede** one of your lines on it. The opponent may take the line, receiving O from you. Otherwise you pay O to the bank, the Room takes the line, and O rises 1.
   - **Assume** a Room line on it: receive O from the bank, and O falls 1.
8. **Ruling** (every 3rd round at load 0, every 4th otherwise). Chance draws four parts:
   - *Basis*: either lines written by each player in Subscription (the Room counts as writer of unwritten lines), or lines held at the end of a named round (any past round, or the next round).
   - *Window*: voyages offered in a block of 4 or 12 consecutive rounds.
   - *Filter*: one route, one cargo, one ship, lead lines only, premium ≥ x (x = 1–6), or one duration.
   - *Outcome*: lost, arrived, unreported at settlement, or any.

   **Lot auction.** Players alternately raise by 1, raise by 3, or drop out. Dropping is final. Bids start at 0 and cap at 40. If the first player drops at 0, the other wins for 0. The winner pays the bid to the bank. At settlement (immediately, or at the end of the named round if that is later) the winner collects 2 from the opponent per matching opponent line and 1 from the bank per matching Room line.

**End.** After round R, rounds continue with only Weather, Prices, Landfall, Reports and Market until no voyage is at sea (at most 4 rounds). Then every unreported voyage is reported. Most cash wins; ties go to Player 2.

**Observation.** Everything is public except Hulls (known only through your own survey cards) and Reef tiles (known only to their owner). Each event is one log line, e.g. "Round 17: Player 1 writes the lead line of voyage 131 (Heron, Cape, tea) at premium 4; takes Heron's survey."

**The table shows:** slip cards of unreported voyages (ship, route, cargo, due round, current line holders), Quotes, cargo prices, O prices, cash, your own survey cards and Reef tiles, which player holds each survey card (backs only), and any pending ruling.

**It does not show:** premiums received, original writers of traded lines, damage totals, past Sea values, past prices, reported voyages, past rulings, or which ships were lost.

## Load parameter

| load | R | K | fleet | rulings | decisions | history tokens |
|---|---|---|---|---|---|---|
| 0 | 12 | 4 | 24 | 4 | ~128 | ~7k |
| 1 | 42 | 8 | 48 | 10 | ~490 | ~32k |
| 2 | 84 | 8 | 56 | 21 | ~960 | ~64k |
| 3 | 168 | 8 | 64 | 42 | ~1,920 | ~128k |

**Arithmetic at load 1, per round:**
- Decisions: subscription ~4.5 + market ~5 (an action can take two decisions) + take/decline ~0.3 + lot bids ~1.5 ≈ 11.3. Over 42 rounds plus ~15 in the wind-down, that is ≈ 490 decisions.
- Chance lines (word-tokens):
  - offers 8 × 15 = 120
  - weather 22
  - prices 28
  - reports, batched, 8 × 7 = 56
  - ruling text 60/4 = 15
  - total ≈ 241.
- Player lines: 11.3 decisions × 26 = 294, plus consequences (claim settlements ~25, quote updates ~20, ruling settlements ~15) ≈ 354.
- That gives ≈ 595 word-tokens per round. Digit-heavy lines are counted at ×1.25 for a real tokenizer, giving ≈ 745 tokens. Over 42 rounds that is ≈ 31k, plus ~2k for the wind-down and setup, so ≈ 33k in total. That is ≈ 66 tokens per decision.
- **Chance share:** 241 / 595 ≈ 41% of tokens.

**What loads 2 and 3 scale:** they double the rounds on the same reef tiles and enlarge the fleet, which adds more tracked hulls and longer ship lifetimes. Ruling windows are drawn from the whole history, so what matters grows with length.

## Hidden information and chance
- **Hidden to everyone:** Hulls, until you hold the ship's survey card.
- **Hidden per player:** the opponent's Reef tiles (5 tiles) and the Hulls on the opponent's survey cards.
- **How it is uncovered:** only through reports. Each report is a hard inequality:
  - lost at sea in round c: damage(c−1) < Hull ≤ damage(c);
  - lost at landfall: damage < Hull ≤ damage + Reef;
  - arrived: damage + Reef < Hull.
  Landfall outcomes tie one ship's Hull to one route's Reef, so later reports on the same ship or route re-interpret earlier ones.
- **Chance decides what players know:** weather, offers, prices and report timing. Winning comes from pricing the risk better.

## Market dynamics
- **Route Quotes** are posted prices moved by both players and by hidden states:
  - every two lines written on a route lower its Quote, so writing competes directly with the opponent's next premium;
  - every loss report raises it (a public rule applied to hidden Hull and Reef).
- **Subscription** is a first-come ladder: the lead line pays one more and carries an exclusive survey.
- **Overdue market** (speculation with impact): O drifts up because losses report more slowly, then trades push it. Assuming lowers O for the opponent; ceding to the Room raises it.
- **Hidden valuations:** a line's value is P(lost | Hull, Reef, voyage damage) × the cargo price at the casualty round. Players hold different hulls and reef tiles, so they disagree about value.
- **Pricing of information:** lots are auctions on ledger-defined contingent claims. Drop-outs are binding.
- **Settlement:** claims go to the current holder at report time, at the historical cargo price.
- **Zero-sum limits:** there are no gains from trade between the players. A direct transfer occurs only when the opponent takes a ceded line, which it does only if its private view says O exceeds the expected claim. Most risk moves to and from the Room, a public-rule counterparty that informed players beat. The players compete for the same mispricings: line caps, exclusive surveys, and price impact.
- **Why prices do not settle:** losses keep re-raising Quotes, fills keep lowering them, and the two players' private edges differ by route and ship.
- **Hard constraints the sampler sees:** reports, casualty rounds, weather, who holds which survey, fills, and ruling matches.

## Why it is strategically deep
- **Tensions:**
  - A lead line gives premium plus a survey, but the two-line cap means it displaces a safer follow line elsewhere.
  - Writing pushes down your own later Quotes.
  - Ceding early is cheap but forfeits the chance the voyage arrives.
  - Assuming Room lines pays O now but adds exposure to ruling bases.
- **Plans:**
  - Surveyor: lead unknown ships to own information.
  - Reef specialist: write routes where your tile is 0.
  - Overdue speculator: write little, trade the market.
  - Ledger-shaper: position holdings ahead of forward rulings.
- **Opponent reading:** the search cannot see it. What matters mechanically is the opponent's *survey holdings*, which are public: you avoid routes where the opponent's inferred Reef tile makes its writing cheaper for it.

## What a player must remember
- **Weather per route per round.**
  - Appears: every round.
  - Used: at each report (2–8 rounds later) to turn it into a Hull/Reef inequality, and in the overdue market to estimate damage on voyages still at sea or unreported.
  - Not on the table.
- **Report outcomes and casualty rounds.**
  - Used: for the ship's whole life (~20–30 rounds ≈ 15–20k tokens) and for Reef inference all game.
  - Tiles are never re-observed directly.
  - Hulls are re-observed only through further reports, about once per 4–6 rounds per ship.
- **Your lines' premiums, original writers, and the holder on each past round.**
  - Used: by rulings up to the whole game later, and by forward rulings that drive cede/assume choices.
- **Voyage attributes of Room-held and settled voyages.**
  - Used: for Room-line matches in rulings.
- **Cargo price history.**
  - Used: to value overdue lines at their possible casualty rounds.

**Decisions informed by memory:**
- which line to write (Hull and Reef posterior);
- whether to cede, assume or take in the overdue market (damage so far, casualty-round prices, forward-ruling exposure);
- how high to bid in lot auctions (match counts).

**Cost of a last-8k window:** it loses the landfall evidence on reefs and long-lived ships, and most ruling windows. Late in the game, about 70% of ruling windows overlap rounds older than the window.

## Questions drawn at use time
Each ruling draws one combination from:

| component | options |
|---|---|
| Basis | written, or held at end of round t (~R+2) |
| Window | ~R starts × 2 lengths |
| Filter | 5 routes + 6 cargoes + ~60 ships (living and dead) + lead + 6 premium thresholds + 3 durations ≈ 81 |
| Outcome | 4 |

- **Size:** at R = 42, that is 44 × 84 × 81 × 4 ≈ 1.2M predicates. Each answer is a pair of counts (opponent, Room), plus a private-information estimate for the "lost"/"unreported" filters.
- **Forward bases depend on actions taken after the draw**, so answers cannot exist in advance.
- **Why no small table works:** a per-entry verdict table fails because matches depend on conjunctions (writer × window × attribute × fate × holder-at-t). The smallest index that answers every predicate is the raw record of each line: voyage attributes, writer, order, transfers with rounds, and fate.

## Non-derivable record and the 1,000-token note

**Load 1 count (entropy-based, minus derivable):**

| item | count × bits | total |
|---|---|---|
| Voyages | 336 × (ship 5.6 + route 2.3 + cargo 2.6 + duration 1.6) | ≈ 4.1 kbit |
| Fates and casualty offsets | 336 × ~2.5 | 0.8 kbit |
| Weather | 5 × 42 × 1.8 | 0.4 kbit |
| Player line choices | ~170 × 4 | 0.7 kbit |
| Market transfers | ~100 × 5 | 0.5 kbit |
| Irrelevant (old prices, settled lots, pure-Hull facts of dead ships) | | −0.7 kbit |
| **Total** | | **≈ 5.8 kbit** |

- **Load 2 ≈ 12 kbit; load 3 ≈ 25 kbit.**
- **Honest verdict: load 1 misses the 15 kbit target.** A ≤500-decision log with readable lines carries roughly this much entropy, and I did not pad chance into dense numeric tables.
- **It is not a current-state table:** holder-at-t, writer and fate conjunctions are queried combinatorially.
- **The best 1,000-token note** keeps:
  - Hull intervals per ship, conditional on Reef (~0.4 kbit);
  - player-line records with premium and writer (~3 kbit readable).
  
  It must drop Room-voyage attributes and most holder-at-t detail. The cost is Room-match errors of ±3–5 per ruling, which misbid about 2 points per lot (~20 per game), plus mispriced forward-ruling cedes.
- **Risk:** a dense-coded note (6+ bits per token) could nearly fit load 1. Loads 2–3 are clearly beyond it.

## Memory value under a uniform opponent model
All memory value comes from hard constraints:
- report inequalities, which combine weather sums, casualty rounds and the opponent's Reef tile;
- the public fills (who wrote which line, at which Quote);
- transfers;
- ruling matches and settlements.

None of it requires interpreting why the opponent chose something.

## Reference player and the value of information
- **Search sees the main edges:** IS-MCTS samples Hulls and opponent Reefs, then scores premiums, claims, O trades and lots directly, so pricing skill is visible to it.
- **Invisible to search (~15% of skill):** survey acquisition and denial. Inside a sampled world the Hull is already fixed, so the search credits only the lead line's premium and misses the value of the survey itself. A value-of-information rollout heuristic, or a learned prior, would fix this.
- **Signalling and concealment (~10% of skill):** writing patterns leak survey knowledge; the uniform model ignores this.
- **Verdict:** adequate. A better player would gain mainly on survey timing.

## Creativity: competing plans and the strategy book
**Plans:** surveyor; reef specialist; overdue speculator; ledger-shaper.

**Open positions (about equally good, different plans):**
- Lead an unknown ship on a mid-Quote route, or follow a surveyed Hull-7 ship at premium 2.
- Assume a Room line at O = 6 on a voyage that is likely safe, or cede your own line ahead of a forward ruling.

**Book principles and when each fails:**
1. *Lead unknown ships early.* Wrong late in the game, when the ship has few voyages left, or on high-Reef routes where a loss is likely anyway.
2. *Never write a follow line below 2.* Wrong when you hold a Hull-7 survey and your Reef tile is 0.
3. *Cede once O exceeds the expected claim.* Wrong just before a "held at next round" ruling whose filter excludes that line, or when your survey shows the ship surely arrived.
4. *Bid up to 2 × (both players' matches) + Room matches.* Wrong for "lost" or "unreported" filters, where your private information shifts the true value.
5. *Chase high Quotes.* Wrong when a high Quote reflects repeated landfall losses that reveal a high Reef.

## Learning: skill curve and records
- **First-game errors:**
  - writing for premium alone;
  - ignoring that long-overdue voyages are usually lost;
  - overbidding lots;
  - ignoring the price impact of their own writing.
  
  Together these cost roughly 20–40 points.
- **Lessons from games 3–10:** reading Reef from landfall losses; the value of surveys; report-delay Bayes; keeping your own ledger for rulings. These transfer because the rules and distributions are fixed while the deals change.
- **Records:** a load-0 record is ~7k tokens. A compact record (lines, reports, lots) is ~4k.
- **Exploitable scripted habits:**
  - *Always takes ceded lines when O ≤ 3.* This shows in records as takes. Exploit: cede your likely-lost lines at low O, gaining ~5 per game.
  - *Drops out of lots at half value.* This shows in its final bids. Exploit: bid just above its half-value drop point and win lots cheaply, gaining ~8 per game.

## Tracks served
- **Memory: 3/5.** Use-time ledger rulings and reef inference hold up, but load 1 is under the bit target.
- **Creativity: 4/5.** Four plans remain viable, and the line cap forces trade-offs.
- **Learning: 4/5.** There are clear, transferable lessons and visible habits to exploit.

## Seat balance
- The leader alternates every round in every phase.
- Lot openers alternate.
- Ties go to Player 2, worth about 0.5 point, offsetting Player 1's round-1 first pick of a lead line. Its size should be tuned in self-play.
- Draws are impossible.

## Why simple play loses
- **Greedy on premium:** takes every lead line and is crushed by claims.
- **Greedy with a correct posterior:** writes positive-EV lines but ignores its own Quote impact, the option value of waiting on overdue lines before reports, and forward-ruling exposure. Expected ≤35%.
- **Random and first-legal players:** bleed premiums and overbid lots.

## Closest existing games and how this differs
**Published games:**
- *Stockpile*: insider information on price moves. Here the valuations come from joint Hull × Reef physics and delayed claims, not stock tips.
- *Modern Art*: values are set after the auction. Here the auctioned goods are ledger predicates, not items.
- *Merchants & Marauders*: shipping risk, but no underwriting.

**Benchmark designs:**
- *Ferryman's Assay*: price impact only.
- *Brinebill* and *Usance Fair*: instruments with hidden shortfalls, but no use-time ledger lots.
- *Stewards' Reel* and *Moot Roll*: re-judge old events, but with no market.

Overdue Book's loop is different: subscribing to risk with a cap and price impact, inferring risk from reports that constrain hull and reef jointly, trading overdue lines against the Room, and auctioning ledger rulings.

## Determinization sampler
- **Known to the player:** its own Reef tiles and surveyed Hulls.
- **Step 1 — cache:** for each remaining ship and each Hull value, compute a reef-free feasibility bit and a per-route mask of allowed opponent-tile values, from its reports (including report-delay likelihoods of (2/3)^k or (1/3)^k for its pending voyage).
- **Step 2 — sample the opponent's tiles:** enumerate the 3^5 = 243 combinations of opponent tiles. Weight each by the product over ships of the sum over Hulls of prior × mask. Given tiles, ships are independent, so this is exact.
- **Step 3 — sample hulls:** draw the tile combination, then each Hull from its conditional.
- **Step 4 — future chance:** sample forward from the public tables.
- **Cost:** ~5 ms per decision to refresh the cache with bitmasks; < 0.1 ms per sample.
- **Forgetful variant:** build constraints only from reports whose weather lines lie in the retained subset. Constraints that cannot be rebuilt are dropped, which is exact for a weaker evidence set.

## Size estimate
- **Decisions:** ~128 / 490 / 960 / 1,920 by load.
- **Branching:** 2–11 options per decision, lots 3.
- **Action ids:** 43 in total (write slot 8, pass 1, voyage slot 10, cede lead/follow/assume 3, take/decline 2, raise 1/raise 3/drop 3, plus spares).
- **Events:** ~1.3 per decision.
- **Chance nodes:** ~60 per round, each ≤ 30 outcomes.
- **Random playout:** load 1 ≈ 3,000 nodes ≈ 30 ms; load 0 ≈ 6 ms.

## Risks
1. **Load-1 compressibility.** About 6 kbit is near what a dense note can hold.
2. **Rulings feel like a quiz.** Symmetric lot values leave little strategy for perfect-memory players. This is mitigated by the fate filters and forward bases.
3. **The Room is too exploitable, or too harsh.** The Sea tables and O drift need tuning so that ≥20% of positions are open.

## Mechanics tags
underwriting; posted-price ladder with impact; delayed settlement; overdue speculation; public-rule counterparty; joint hidden constraints; exclusive by-product surveys; ascending lot auctions; use-time combinatorial ledger rulings
