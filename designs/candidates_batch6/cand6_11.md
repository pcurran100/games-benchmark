# Abacus Serai

## Pitch (2 sentences)
Two traders work a ring of five bazaar stalls. Each stall barters at hidden bead rates that drift with every fill, and every offer is answered in public by all five stalls. Caravans buy goods at one stall's hidden rate, and Reckonings re-price random windows of old fills and refusals at today's rates, so every old answer in the bazaar can come back as marks.

## Components
- Five stalls in a clockwise ring: A (Amber), B (Brass), C (Cedar), D (Dune), E (Ember).
- Five goods: Salt, Silk, Tea, Copper, Indigo, numbered 1–5.
- A hidden bead abacus per stall: one rate per good, always between 1 and 9.
- A bill deck of 100 bills, one for each ordered pair of goods (X≠Y) and each lot a:b in {1:1, 2:1, 1:2, 3:2, 2:3}. A bill reads "give a X for b Y".
- Goods cubes held by the players (the stalls' stock is unlimited) and a mark track.

## Rules
**Setup.** Chance deals every stall a rate for every good, uniform from 2 to 8. Rates stay clamped to 1–9 for the rest of the game.
- Glimpse: at stall k, P1 privately sees the rates of goods k and k+1, and P2 sees goods k+2 and k+3 (mod 5). Neither player sees good k+4.
- Each player starts with 3 of each good and 0 marks.
- Shuffle the bill deck. Each player draws a hidden hand of 4.

**Round.** There are R rounds (see Load). P1 moves first in odd rounds and P2 in even rounds. Each round runs: first player's turn, two pedlars, second player's turn, two pedlars, then scheduled events.

**Turn (one action).**
- *Cry:* choose a hand bill "a X for b Y" where you hold a X, and name a stall.
  - Every stall answers. It takes if a·rate(X) ≥ b·rate(Y); otherwise it refuses.
  - The lot fills at the named stall if it takes. Otherwise it fills at the first taking stall clockwise after the named one. If no stall takes, nothing fills.
  - On a fill you pay a X and receive b Y. Then that stall's rate of X falls by 1 and its rate of Y rises by 1.
  - Discard the bill face up and draw one.
- *Rest:* discard one hand bill face up and draw one.
- When the deck is empty, shuffle the discards into a new deck.

**Pedlars.**
- Chance draws a stall and a give-good X. Chance then draws a sealed get-good Y≠X and a sealed lot.
- The player who just moved is the pedlar's patron and privately sees the seal.
- Only the drawn stall answers, by the same rule. If it takes, its rates drift as above.

**Records.** Every refusal and every fill creates a record: round, owner (the crier or the patron), stall, bill, and whether it was a fill or a refusal. A stall that takes but does not fill creates no record.

**Caravans.**
- At the end of each round ≡ 2 (mod 4), chance draws a stall and a good. The caravan arrives at the end of the round two rounds later.
- The player with fewer marks sells first (tie: the round's second mover), 0–3 units of the good. Then the other player sells 0 to (4 − units already sold).
- The n-th unit bought by this caravan pays max(1, rate − n + 1) marks, using the stall's rate at arrival.
- The rate is announced after all sales. Caravans do not move rates.

**Reckonings.**
- At the end of each round ≡ 6 (mod 8), chance draws four things:
  - a stall S;
  - a good G;
  - a span from {4, 8, 16, 32} (load 2 adds 64; load 3 adds 64 and 128);
  - a start round F, uniform over the rounds played so far.
- The Reckoning resolves at the end of the round two rounds later.
- First, the seal of every pedlar record at S from round F to F+span−1 is broken and announced.
- Then every record in that window whose bill contains G is re-answered at S's current rates:
  - a fill S would still take: owner +2;
  - a fill S would now refuse: owner −2;
  - a refusal S would now take: owner +1;
  - a refusal S still refuses: 0.
- Each verdict is announced.

**End.** After round R's events, each good a player holds scores 1 mark. P2 receives 1 mark of komi. The player with more marks wins; a tie is a draw.

**Observation.** Each event is one log line seen by both players, except glimpses and seals, which only their owner sees. The position shows:
- round and whose turn it is;
- marks and both inventories;
- your own hand, deck and discard counts, and the last discard;
- the pending caravan and the pending Reckoning.

It does NOT show rates, glimpses, seals, records, past answers, fills, caravan prices or verdicts.

## Load parameter
R = 48 / 192 / 384 / 768 rounds at loads 0 / 1 / 2 / 3. The rules and the hidden world stay the same. More rounds on the same 25 rates produce more records, and all of them stay liable to Reckoning. Spans grow at loads 2 and 3.

Log per round (one player's view, in real tokens):

| Source | Tokens | Who generates it |
|---|---|---|
| 2 cry lines × 26 (bill, named stall, takers, fill stall) | 52 | player |
| 4 pedlar lines × 15, plus 2 own-seal lines × 7 | 74 | chance |
| Caravan (announce 13 chance; 2 sales + close 36 player), ÷4 | 12 | mixed |
| Reckoning (announce 18; ~15 verdicts × 14), ÷8 | 29 | mostly player |
| **Total** | **≈167** | |

- Chance share ≈ 79/167 ≈ 47%, which is under the 50% cap.
- Decisions per round: 2 cries + 0.5 caravan sales = 2.5, so about **67 tokens per decision**.

| Load | Decisions | History tokens at the last decision |
|---|---|---|
| 0 | 120 | ~8k |
| 1 | 480 | ~32k |
| 2 | 960 | ~64k |
| 3 | 1,920 | ~128k |

## Hidden information and chance
The hidden state is:
- 25 rates;
- 10 glimpsed rates per player;
- each player's seals (half of all pedlars);
- each player's hand.

Chance decides:
- the initial rates;
- pedlar stalls and bills (these add drift that one side cannot see);
- caravan and Reckoning targets;
- bill draws.

Caravans and Reckonings give two rounds of notice, so both players can react. Chance therefore mostly shapes what is known and where the action is; it does not hand out marks directly. Rates are re-observed only as inequalities. Exact rates appear only at caravans (about one per stall per good per game at load 1).

## Market dynamics
- **Prices.** Every fill moves its stall's rates by ±1 along the traded pair. This applies to both players and to pedlars. Pumping a caravan's price means taking that good out of its stall. Dumping the good into the stall depresses the price for a rival hoarder.
- **Hidden valuations.** Rates are hidden, partly glimpsed, and pushed around by sealed pedlars.
- **Fills against hidden orders.** A cry is a limit order routed around the ring. If the named stall refuses, the lot overflows to the next taker, and that fill is binding even when the crier did not want it.
- **Speculation.**
  - A refusal is a cheap option: it pays +1 if an audit later finds the stall would now take it.
  - A fill is a short position on the rate moving back: it costs −2 if the rate swings against it.
  - Goods are inventory held for caravans whose stall and good are not yet drawn.
- **Settlement.** Caravans sell at a price that decays with each unit sold, and the trailing player gets priority. Reckonings settle old records.
- **Pricing of information.** Every cry publishes five answers to both players. Its real cost is a turn, possible overflow drift, and possibly goods. The information mainly helps the player whose glimpses and seals make those answers sharper.

**Structural limits.** There is no trade between the players, so no gains from trade arise between them. Every mark comes from a third side driven by public rules:
- stalls that follow the acceptance rule;
- caravans as public demand;
- Reckonings as settlement.

The two players compete over:
- shared drift (every fill moves the price for both);
- caravan capacity and unit order;
- steering the same audited stall in opposite directions.

No single equilibrium price emerges. Every fill moves rates, pedlars add hidden noise, demand targets are random, and the two players want opposite rates at audited stalls.

**Hard constraints a sampler sees:** answers, fills, pedlar answers (jointly with seals), caravan rates (exact), broken seals and verdicts.

## Why it is strategically deep
- **An arbitrage loop erodes itself.** Example: 1 Salt → 2 Tea at a stall that rates Salt highly, then 1 Tea → 2 Salt where Tea is rated highly. Each fill drifts against a repeat of the same trade. Repeating a direction at one stall also sharpens your own older fills there.
- **Naming a stall is a wager.** Naming an uncertain stall risks overflow to a stall you did not want. A bill that is too greedy records refusals, which may be worth keeping as options.
- **Pumping the caravan's rate can backfire.** Raising the rate of the caravan's good may flip your own fills at that stall to sharp before a Reckoning.
- **Caravan sales trade off price against supply.** Units sell at a decaying price. Selling early gets the top units but empties stock needed for later caravans.
- **Reading the opponent:**
  - Their inventory is public, which shows what they are hoarding for caravans.
  - Their past fills (which are hard facts) show which directions at which stalls they are exposed to. This gives you a target to steer against during a Reckoning window.

## What a player must remember
**Facts that matter later:**
1. Glimpses: seen at round 0, used until the end (≈32k tokens later at load 1). They give exact anchors that, after drift accounting, still sharpen the rate posterior.
2. Every record: round, owner, stall, bill, fill or refusal. A Reckoning can pull any window starting anywhere in the past, so a fill logged at round 5 can be scored at round 190.
3. Your own seals, and the public parts of the opponent's pedlars. These are needed to reconstruct drift and to predict broken-seal verdicts.
4. Caravan rates: exact anchors, re-interpreted through all later drift.
5. Verdicts: inequalities on rates at the moment of the audit.

**Kinds of decision that memory informs:**
- (a) Cries: which bill, which stall named, and how likely an overflow is.
- (b) Steering during a Reckoning window: which stall to fill, and in which direction, against the actual list of old records in the window.
- (c) Caravan sale quantities, set from a rate estimate.
- (d) Which bills to keep or rest ahead of the next steering window.

**Re-observation.** A record is never shown again unless a Reckoning happens to include it, and that is after the decision that mattered. Rates appear exactly only at caravans. The position shows none of this (see Observation).

**What forgetting costs.** A player who keeps only the last 8k tokens does not know:
- ~75% of the records in a typical Reckoning window;
- the glimpses;
- the early caravan anchors.

It steers blindly, misjudges whether a window holds mostly its own or the opponent's exposure, and plays cries against a washed-out posterior.

## Questions drawn at use time
A Reckoning draws its question when it fires:
- stall (5) × good (5) × span (4–6) × start round (up to R);
- ≈ 19k distinct questions at load 1, and ≈ 110k at load 3.

The answer is not fixed when the question is drawn. It depends on S's rates after two more rounds of fills by both players.

So a player cannot pre-answer with a table of questions, and cannot keep a per-record verdict table, because verdicts are decided in the future. What it needs is, for every record, the ratio b/a with direction, owner, fill or refusal, and round.

Only one compression is exact: grouping records by (stall, pair, lot, owner, type) and keeping a list of rounds in each group. The round lists are the irreducible core, and that is essentially the raw log reorganised.

Old events also change meaning later: a seal broken at round 150 re-interprets every answer at that stall since the pedlar's round.

## Non-derivable record and the 1,000-token note
**Per-round count at load 1 (information-theoretic floor, sequential coding):**
- Each cry: bill 6.6 + named stall ~1.5 (partly implied by the fill) + five answers ~3 ≈ 11 bits; ×2 = 22.
- Own pedlars: stall 2.3 + give 2.3 + seal 4.3 + answer 1 ≈ 10 bits; ×2 = 20.
- Opponent pedlars: 5.6 bits each; ×2 = 11.
- Verdicts and caravan anchors: ~2.

**Totals:**

| Load | Bits per round | Rounds | Raw total | Non-derivable (after discount) |
|---|---|---|---|---|
| 1 | ≈ 55 | 192 | ≈ 10.6 kbit | **≈ 9.5 kbit** |
| 2 | — | 384 | — | ≈ 19 kbit |
| 3 | — | 768 | — | ≈ 38 kbit |

The discount removes ~10% for records that bounded rates can never flip. A note organised by stall, which is what is needed to answer a Reckoning quickly, costs ≈ 16 kbit at load 1.

**Honest verdict:**
- The load-1 floor is **below the 15 kbit target**.
- A perfect dense-coded note (~6–8 kbit) could hold 60–80% of it.
- It is not a current-state table: records are a growing, uniformly-at-risk archive, not state maintained line by line.
- A realistic prose note holds perhaps 300 records out of ~1,100.

**Best 1k note.** It keeps:
- a rate posterior (25 intervals, ~200 bits);
- own seals;
- glimpses;
- a compressed archive of own and opponent fills, with most refusals dropped.

**Cost of the note.** It keeps cries nearly at full strength, but loses ~30–40% of records in each window. Steering misfires cost roughly 3–6 marks per Reckoning against a typical margin of 10–25. Expected full-memory win rate against the note is ≈ 0.6–0.65 at load 1, which is marginal. Loads 2–3 are clearly above target.

## Memory value under a uniform opponent model
All memory value comes from mechanical facts:
- acceptance answers (deterministic in rates and a public bill);
- fill drift;
- pedlar answers tied to seals;
- exact caravan rates;
- broken seals;
- verdict inequalities;
- the opponent's records themselves: they are public facts about their exposure, not inferences about their hand.

Nothing depends on reading intent from the opponent's choices. Their hand is sampled uniformly from the unseen bills.

## Reference player and the value of information
Information is never bought on its own; it arrives as a by-product:
- Every cry has direct mechanical value (goods, drift, records), so a search credits it within a sampled world.
- The value of knowing rates shows up inside one sampled world as fill-versus-overflow outcomes, caravan income, and verdict signs. IS-MCTS sees all of these.
- The one value the search misses is the option value of deliberately generating answers for later inference. That is a small share of the skill: cries are rarely worth making for information alone.

**Concealment and signalling: about 5% of the skill.** It amounts to hand choice and not exposing your seals. No better reference player is needed.

## Creativity: competing plans and the strategy book
**Plans:**
1. *Caravan trader:* run arbitrage loops into the announced good, then pump its rate.
2. *Auditor:* build diversified sound fills and cheap refusal options at a few stalls. Steer windows against the opponent's one-directional exposure.
3. *Denier:* dump the good the opponent hoards into the caravan stall, and sell first when trailing.
4. *Scout:* cry ambitious lots, which earn information plus refusal options, while the opponent pays the drift.

**Typical open position.** A caravan for Brass/Silk is due next round, and a Reckoning for Dune/Tea resolves in two rounds. Three moves are about equally good:
- (a) take Silk from Brass to pump its price;
- (b) fill Tea out of Dune to flip three old opponent fills to sharp;
- (c) a 1-for-2 arbitrage elsewhere.

Each works depending on the state of the opponent's goods and the records archive.

**Book principles, each with a case where it is wrong:**
1. Cry the best-ratio bill the named stall should take. *Wrong* when the drift sharpens your own fills inside a pending window.
2. Never name an uncertain stall. *Wrong* when overflow would land on the caravan stall in a useful direction, or when you want the refusal as an option.
3. Sell to a caravan only at a price of 4 or more. *Wrong* late in the game, or when selling first pre-empts an opponent stockpile.
4. Never fill the same direction twice at one stall. *Wrong* when no Reckoning can reach the stall soon and the arbitrage gap is large.
5. Rest rarely. *Wrong* before a steering window when every bill in hand would fill in the harmful direction.

## Learning: skill curve and records
**First-time mistakes and their cost:**
- repeating one profitable loop until its own fills turn sharp;
- naming doubtful stalls and overflowing;
- over-selling into decaying caravan prices;
- ignoring Reckoning windows.

Together these cost about 20–40 marks per game.

**Lessons from 3–10 games.** These transfer across deals because rules and scoring are fixed and only rates change:
- drift accounting;
- routing risk;
- refusals as options;
- caravan priority;
- steering math.

**Load-0 record.** One compact line per cry and per pedlar, about 4.5k tokens. It shows:
- named stalls, takers and fills;
- verdict tallies by owner, which make exposure patterns and steering gains visible.

**Scripted opponent habits to exploit:**
1. *Always sells the maximum to each caravan.* Its sale lines show it. Exploit: depress the caravan stall's rate before arrival and keep your stock for later caravans. Gain ≈ 8–15 marks.
2. *Always names the stall with its highest glimpsed rate for the give-good.* Its records show a fixed named-stall pattern. Exploit: predict its drift, and pre-place fills and refusals that its drift will turn sound or slighted. Gain ≈ 5–10 marks.

## Tracks served
- **Memory: 3/5.** The archive is growing and questions are drawn at use time, but the load-1 non-derivable floor (~9.5 kbit) is below target.
- **Creativity: 4/5.** Four plans stay viable to the end, and steering, pumping and arbitrage compete every turn.
- **Learning: 4/5.** The lessons are clear and transferable, and the habits are visible in compact records.

## Seat balance
- The first mover alternates every round.
- Caravan priority goes to the trailing player.
- Every Reckoning window gives each player exactly two turns.
- P1 always moves last in the final round, so P2 gets 1 mark of komi. Tune this in self-play to a 45–55% seat split.

## Why simple play loses
**Greedy one-move play with a correct posterior:**
- Cries gain nothing immediate in marks, so greedy play values goods at expected caravan prices.
- It then chases single fills, sharpens its own records, and sells every unit at the first caravan regardless of the decaying price.
- It ignores steering windows and option refusals.
- Expected share against search: ≈ 25–30%.

**Random play** overflows constantly and dumps goods at price 1. **First-legal-move play** rests or cries the same bill slot into the same stall. Both score ≤ 10%.

## Closest existing games and how this differs
**Published games:**
- *Bazaar* (Sackson): public, fixed exchange rates for scoring stars.
- *Catan*'s port ratios.
- Market-microstructure lab games.

None of them has hidden, drifting rates answered by every stall, overflow fills, or re-pricing of records.

**Games already designed for this benchmark:**
- *Harbour Cant*: infers lexicon meanings. Here the inference is bead ratios.
- *Kilnwharf*: hidden conversion chains, but with no per-offer public answers and no audits.
- *Ferryman's Assay*: price impact with final seals.
- *Quill & Docket*, *Moot Roll* and *Stewards' Reel*: they also re-judge old entries under today's state.

In Abacus Serai the re-judging is a settlement layer on top of a barter-routing loop. The state the records are judged against is hidden and multi-dimensional. It is steered by fills during a fixed window, and refusals pay as options.

## Determinization sampler
**Opponent hand.** Draw 4 bills uniformly from the unseen pool (deck plus opponent hand). This is exact.

**Rates and seals: forward-filtering, backward-sampling (FFBS), factorised per stall.**
- The state is the stall's current rate vector: 9⁵ = 59,049 cells, held as a numpy belief. It is initialised uniform on 2–8 and conditioned on own glimpses.
- Events are processed in order:
  - cry answer: a mask;
  - fill: a deterministic clamped index map;
  - own pedlar: mask and map;
  - opponent pedlar: a mixture of 20 sealed outcomes, each with a mask and a map (≈3 ms);
  - caravan rate: an equality mask;
  - verdict: a mask.
- A broken seal conditions an old event. Handle it by recomputing that stall's filter from the nearest checkpoint (stored every 8 events). This costs ~0.2 s, once per real event.
- Sampling: draw the current rates from the final belief, then sample seals backward in O(20) per opponent pedlar. This costs ≈ 3–5 ms per sample.

**Subset views.**
- *Present-only:* start from a diffuse prior over rates. Synthesise the forgotten rounds' records by replaying a uniform-policy history through the sampled world.
- *Last 8k tokens:* run FFBS on the retained window from the diffuse prior. Synthesise the earlier records as above.
- *Note:* the note's stated records and intervals act as constraints; anything missing is synthesised.

All chance is explicit and replayable.

## Size estimate
- **Decisions:** 120 / 480 / 960 / 1,920.
- **Action ids:** 28 (cry: slot × stall, 20; rest, 4; sell 0–3, 4).
- **Branching:** cries ~15–24, sales 4.
- **Chance nodes:** at most 25 outcomes each. The start round F is split into a block and an offset.
- **Events per decision:** ≈ 3.5.
- **Random playout:** load 1 ≈ 20 ms; load 0 ≈ 5 ms.

## Risks
1. **The load-1 memory floor (~9.5 kbit) is below target.** A dense note may pass the summary test at load 1; loads 2–3 are safer.
2. **Five-stall answers may pin rates too fast**, making cries obvious. Fallback: answers come only from the named stall onward until the fill.
3. **Reckoning swings may feel lucky** when a window catches a lopsided archive. Mitigations: two-round notice and moderate per-verdict values; tune ±2/+1.

## Mechanics tags
hidden exchange rates; barter routing; limit orders with overflow fills; trade-driven price drift; sealed simulated supply; caravan demand with decaying price; option-like refusals; retrospective re-pricing audits; forward-filtering inference
