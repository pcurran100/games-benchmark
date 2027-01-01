# Cellarage

## Pitch (2 sentences)
Two affineurs rent shelves in a shared cheese cave whose cellars drift through hidden humours. They buy green wheels, age them, shuffle them past mouldy Blue neighbours, and sell into three shared price tracks that every sale knocks down, while Fair orders and Recalls ask about where and next to what an old wheel sat, seasons ago.

## Components
- **Cave:** cellars North, Mid and Deep, each a row of shelves 1–4. Load ≥2 adds a fourth cellar, Low.
- **Wheels:** each has a stamped id and entry season, a public kind (Bloom, Wash or Blue), a hidden curd (0–4) and a hidden grade.
- **Market:** three price tracks (2–18), coins, order and Recall slips.
- **Chance decks:** fair demand, humour drift, thermometer noise, outside lots, dairy lots, order/Recall grammar, sniffs.

## Rules
**Table.** Shelves 1-2, 2-3 and 3-4 of the same cellar are neighbours. Each kind's price starts at 10 (range 2–18). Each player starts with 20 coins and may own at most 6 wheels. The game lasts 16 / 66 / 132 / 264 seasons at load 0 / 1 / 2 / 3. Player 1 is *starter* in odd seasons and Player 2 in even seasons; the other player is the *taster*.

**Hidden world.** Each cellar has a humour in {−1, 0, +1, +2}, drawn uniformly at the start and seen by nobody. A wheel's grade starts equal to its curd and is revealed only when the wheel is sold.

**Season s**
1. *Fair:* each price rises by 0–3 (chance).
2. *Humours:* each cellar keeps its humour with probability ½; otherwise it steps one up or down, with equal odds (from an end value it steps inward). Each cellar's *thermometer* then shows its humour plus −1, 0 or +1 (chance).
3. *Outside lots* (from season 3): twice per season, chance draws a kind, a cellar, a length L (2–5, L < s) and a curd. The lot's grade is its curd plus that cellar's humours over the previous L seasons. Each lot is announced with its grade and sold to the market (see Selling).
4. *Order:* chance composes an order (see below) with a premium of 3–6. It stays open this season and the next. Every 6th season chance also composes a Recall.
5. *Dairy:* chance draws one lot (kind and curd). Only the taster sees the curd. The ask is price − 2 (minimum 1).
   - The starter may buy at the ask or pass.
   - If the starter passes, the taster may buy at ask − 2 (minimum 1) or pass, and the lot is discarded.
   - A buyer needs the coins, fewer than 6 wheels and an empty shelf. The buyer shelves the wheel at once and then sees its curd.
6. *Actions:* starter, taster, starter, taster. Each takes one action per turn:
   - **Sell** an own wheel to the market or to an open order;
   - **Move** an own wheel to any empty shelf (costs 1 coin; each wheel at most once per season);
   - **Rest.**
7. *Season end:*
   - Every wheel's grade changes by its cellar's humour.
   - A Bloom with a Blue neighbour gets −1, a Wash with a Blue neighbour +1, and a Blue with a Blue neighbour −1.
   - Each player pays 1 coin per wheel owned. Coins may go negative.
   - Wheels matching last season's Recall are destroyed.
   - *Sniff:* chance picks an occupied shelf and a threshold from 3 to 7, and announces whether that wheel's grade is at least the threshold.

**Selling.** Income is max(0, price + grade), and the grade is announced.
- If the wheel is sold to an order and matches it, the seller also gets the premium and the order closes.
- If it does not match, the sale counts as a market sale and the seller pays a 2-coin fine.
- After any sale (by a player or an outside lot), that kind's price falls by 3 if the grade is ≤ 2, by 2 if it is 3–5, and by 1 if it is ≥ 6 (minimum 2).

**Orders and Recalls** read: "a [kind | any] wheel that sat in [cellar] at the end of some season in [a–b], and [qualifier]", with b < s and b − a ≤ 3. The qualifier is one of:
- had a Blue neighbour then;
- had a rival-owned neighbour then;
- was moved during a–b;
- was bought for ≤ X, or for ≥ X;
- was bought by its taster;
- has ever been sniffed;
- shared that cellar then with a wheel later sold at grade ≥ X;
- that cellar's thermometer showed ≥ X during a–b;
- none.

Truth is judged on the full record at the moment the order or Recall is used.

**End.** After the last season comes the Grand Fair. Each kind's price falls by 2 per wheel of that kind still in the cave. Then every wheel pays its owner max(0, price + grade). Most coins wins; equal coins is a draw.

**Information.** Every action and chance outcome is public except humours, curds (seen by the owner, and by the taster of that lot) and grades until sale.
- *The position shows:* season, prices, coins, open order, pending Recall, every wheel's id, kind, owner, entry season and current shelf, and your own wheels' curds.
- *It does not show:* past shelves, moves, neighbours, sales, grades, outside lots, thermometer or sniff history, purchase prices, or curds you tasted on lots the rival bought.

## Load parameter
| | L0 | L1 | L2 | L3 |
|---|---|---|---|---|
| Seasons | 16 | 66 | 132 | 264 |
| Cellars | 3 | 3 | 4 | 4 |
| Decisions | ~122 | ~500 | ~1,000 | ~2,000 |
| History tokens | ~7.4k | ~30k | ~63k | ~127k |

**Decisions per season:**
- dairy 1.6 + placement 0.8;
- a Sell is a single decision (its target, market or order, is part of the action id);
- a Move is 2 decisions (wheel, then destination): 1.2 moves × 2 = 2.4;
- sells 2.0 + rests 0.8.

That gives about 7.6 decisions per season.

**Tokens per season at L1 (real-tokenizer estimates, digit-heavy lines):**
- *Chance lines:* fair 24, thermometers 20, two outside lots 84, order 45, Recall ≈8 amortised, dairy 16, taste 10, sniff 20. Total about 227.
- *Player lines:* dairy calls 22, shelving 18, sales 2×55, moves 1.2×30, rests 6, season-end consequences (rent, mould, condemnations) 40. Total about 232.
- *Season total:* about 460 tokens, i.e. 60 tokens per decision. Chance share is about 49%.

**What grows with load:**
- The span of queryable past (order windows can fall in any past season).
- The number of hidden cellar-seasons to infer.
- The number of wheels whose paths matter, and the maximum ageing length.
- The fourth cellar at L2 and above.

The season count is the calibration knob if measured tokens per season differ.

## Hidden information and chance
- **Shared hidden world:**
  - the cellar-humour chain, about 200 cellar-seasons at L1;
  - curds, each private to its owner (and to the taster of that lot).
- **Partial revelations, each a hard constraint:**
  - outside lots give exact window sums of humour;
  - your own sales give exact path sums, because you know the curd;
  - rival sales give curd + path sum;
  - sniffs give inequalities;
  - thermometers are noisy readings.
- Chance mostly decides what players learn; prices recover by public demand. Wheel values average out, and skill decides sell timing, placement and order capture.

## Market dynamics
- **Prices:** three shared tracks are pushed down by every sale, by either player or an outside lot. The size of the drop is set by a public rule from the hidden grade, so dumping a bad wheel crashes a kind for both players. Prices recover by public chance demand.
- **Dairy:** a two-step descending offer to an informed taster and an uninformed starter. The starter's pass is binding, and the taster's alternative is cheaper but riskier for the starter to concede.
- **Speculation:** holding inventory bets on recovery, on humours, on future orders, and on the Grand Fair glut that both players' inventories create.
- **Settlement:** the Grand Fair, plus rent every season.
- **Two-player zero-sum honesty:** players never trade with each other. The third side is public-rule supply and demand: outside lots, fair demand and orders. Each of these moves prices, reveals constraints or opens races. There are no gains from trade; the interaction is through shared prices, shared shelves, mould adjacency, order races and glut.
- **Why prices don't settle at one equilibrium:** prices are set by sale order and hidden grades. Neither "sell first" nor "hold" dominates, because the price impact depends on grade and premiums arrive by chance.
- **Hard constraints the sampler sees:** all grades, prices, fills, fines, condemnations and sniff results.

## Why it is strategically deep
- **Tension 1:** selling now earns money but reveals your path sums to the rival, and drops a price you share with them.
- **Tension 2:** good cellars are known only from noisy, decaying evidence. Moving costs coin and actions.
- **Tension 3:** a Blue wheel is both your stock and a weapon next to rival Blooms, and a gift next to rival Washes.
- **Tension 4:** the 6-wheel cap and shared shelves create denial. Occupying the shelf next to the rival's Wash, or the only humid shelf, is a real move.
- **Tension 5:** orders reward having parked diverse wheels in diverse places. Recalls punish the same diversity.
- **Reading the opponent:** which of its wheels match the open order (a race), and which kind it is long in (crash it first).

## What a player must remember
- **Wheel paths and neighbours.** Each placement or move appears once (about 0.5k–25k tokens before use). They are queried by orders and Recalls, and needed for path sums. Forgetting them causes 2-coin fines, missed premiums (3–6) and unsold condemned wheels.
- **Outside-lot grades and own or rival sale grades.** These constrain humours on past cellar-seasons that held wheels still occupy. Forgetting them leaves long-aged wheels mis-valued (sell versus hold to the Grand Fair) and misleads placement.
- **Purchase prices, tasters, sniffs, thermometer readings.** Each is a qualifier field.
- **Tasted curds of rival-bought lots.** These let you split a rival sale into curd and humour exactly, sometimes 20k+ tokens later.

**Decisions that memory informs:**
1. Which wheel to sell, and to which target.
2. Where to shelve or move.
3. Whether to buy at the dairy.
4. What to carry into the Grand Fair.

**Re-observation:** none. A wheel's past shelves are never re-shown, and each grade is revealed once.

## Questions drawn at use time
- **The grammar (at L1):**
  - kind: 4 options;
  - cellar: 3 options;
  - window: about 65 start seasons × 4 lengths;
  - qualifier: 9 types, many with a threshold X.
- **Size:** about 4 × 3 × 260 × ~20 ≈ 60k predicates per draw, and 77 draws per game. Each is applied to every held wheel.
- **Delayed meaning:** two qualifiers ("later sold at grade ≥ X", "has ever been sniffed") depend on events after the window, so the meaning of an old placement changes with later play.
- **Why no answer table is small:** a per-wheel verdict table would need tens of thousands of entries per wheel. The minimal sufficient record is the raw occupancy and event history itself, not a verdict list.
- **Honest caveat:** that raw record is compact-ish (see below).

## Non-derivable record and the 1,000-token note
**Naive count at L1** (fields at full width, excluding everything visible or derivable):

| Record | Count × bits | Total |
|---|---|---|
| Placements | 53 × 21 | 1.1k |
| Moves | 80 × 20 | 1.6k |
| Sales | 50 × 25 | 1.25k |
| Outside lots | 132 × 24 | 3.2k |
| Thermometers | 66 × 3 × 2 | 0.4k |
| Sniffs | 66 × 16 | 1.05k |
| Tastes | | 0.1k |
| **Total** | | **≈ 8.7 kbit** |

**Entropy-coded floor:** with season stamps implicit and ids coded relative to the cave, about **5 kbit**.

**Other loads:** L2 ≈ 18k naive / 10k coded; L3 ≈ 36k / 20k.

**Honest verdict:** the L1 target of 15 kbit is not met. A readable 32k-token log carries about 0.3 bit/token, so the target is reachable only by naive counting.

**Why it is not a current-state table:**
- The record is an event history. Paths of sold wheels still matter for neighbour qualifiers.
- The humour posterior is a joint constraint system. Its marginals lose the correlations that later sales re-interpret.

**Best ~1,000-token note at L1:**
- *Keeps:* held-wheel paths with neighbour summaries, humour marginals for recent and occupied cellar-seasons, tasted curds.
- *Drops:* sold wheels' neighbour detail, old outside lots, sniffs, purchase prices, thermometers.
- *Cost:* roughly 3 of the ~10 order/Recall resolutions per game become guesses, and long-held wheels are mis-valued by about 1–2 grade.
- *Expected result:* full memory beats the note by roughly 0.57–0.62 at L1, and more clearly at L2+.

## Memory value under a uniform opponent model
None of the memory value comes from reading the opponent's choices. It comes from mechanical facts:
- every shelf and move, which are public actions treated as facts, not signals;
- announced grades;
- price impacts;
- order fills and fines (each reveals whether a predicate held);
- condemnations;
- sniff results;
- outside-lot window sums;
- tasted curds.

## Reference player and the value of information
- **Information arrives as a by-product.** No action buys information. It comes from sales (which earn money), chance lines and tastes.
- **Search sees the value of memory mechanically.** Inside a determinized world the full public record is known, so order matches, Recall hits, mould effects and price impacts are exact outcomes the search evaluates.
- **Concealment is invisible to search.** Withholding sales so the rival can't split them into curd and humours is roughly 10% of skill.
- **Guided IS-MCTS should suffice.** It needs a cheap rollout policy (sell when the order matches, otherwise hold if the estimated grade is rising).

## Creativity: competing plans and the strategy book
**Plans:**
- **Turnover:** buy, sell young into high prices, reveal little.
- **Cellar-master:** age wheels in pinned humid cellars for orders and the Grand Fair.
- **Saboteur/raider:** Blue placements against rival Blooms, and dumping low grades to crash the rival's long kind.
- **Order-hunter:** diversify shelves and neighbours to match future predicates, accepting Recall risk.

**Typical open position:** an order fits your Wash (premium 5), but selling it drops Wash by 1 while you hold two more. Two moves are about equally good:
- dump a grade-2 Bloom first to crash Bloom ahead of the rival's three Blooms;
- move your Blue beside the rival's best Bloom in Mid while the thermometers read high.

**Book principles, each with a counterexample:**
1. *"Sell a shared kind before the rival."* Wrong when an order for that wheel opens next season.
2. *"Trust a thermometer only after two agreeing seasons."* Wrong just after an outside lot has pinned that cellar exactly.
3. *"As starter, pass asks ≥ 9."* Wrong when the taster is at the wheel cap or lacks coins, so the lot would otherwise spoil cheaply into nothing for you.
4. *"Use Blue as a weapon beside rival Blooms."* Wrong in a negative-humour cellar, where your Blue rots faster than the damage you do.
5. *"Enter the Grand Fair with at most one wheel per kind."* Wrong in a kind the rival is not holding, when your wheel's grade is high.

## Learning: skill curve and records
**First-game errors:**
- overbuying, then holding into rent;
- selling in price-impact order that hurts yourself;
- chasing noisy thermometers;
- fined order attempts;
- ignoring Recalls;
- Grand Fair glut.

Together these cost roughly 15–30 coins.

**Lessons from 3–10 games** (rules are fixed and the hidden world is fresh each game, so they transfer):
- humour persistence (about 2 seasons);
- how far to trust one thermometer versus an outside lot;
- the grade-dependent crash;
- order frequency by qualifier;
- the value of the cap.

**Record of a load-0 game:** about 7.4k tokens raw, or about 4k compressed (actions and reveals only).

**Exploitable fixed opponent habits:**
- *(a) It never sells a kind priced below 8.* Records show stuck wheels. Exploit: crash that kind early and let the glut eat its stock, worth about 8–12 coins.
- *(b) It shelves new wheels on the leftmost empty shelf of the highest-thermometer cellar.* Exploit: pre-place a Blue beside that shelf when the lot is a Bloom, worth about 3–6 coins.

## Tracks served
- **Memory 3/5:** genuine late raw-event queries and joint constraints, but the L1 record is only ~5 kbit coded.
- **Creativity 4/5:** four plans and frequent multi-plan positions.
- **Learning 4/5:** a clear economic skill curve and visible habits.

## Seat balance
- The starter role alternates each season, and every load has an even number of seasons.
- The starter's first refusal and first action are offset by the taster's information, cheaper ask and last action.
- No komi is planned initially; use one if self-play shows the first starter winning outside 45–55%.
- Draws need exactly equal coins, which is rare.

## Why simple play loses
- **Greedy with a correct posterior:**
  - sells whenever income is maximal now, crashing its own other wheels;
  - ignores position (mould adjacency, cap denial) and Recall preparation;
  - never ages wheels for the Grand Fair or for later orders;
  - reveals path sums cheaply.
- **Random or first-legal-move play:** pays rent on rotting stock and incurs fines.

All three are expected to score ≤ 30%.

## Closest existing games and how this differs
- **Published games:**
  - *Vinhos* and *Viticulture* have ageing and selling, but quality is public and there is no shared moved price or history queries.
  - *Brass*-style market tracks have no hidden inventory quality.
- **This benchmark:**
  - *Reprise Cellar:* vats with known stock, and salons replay an old vat state. Here humours are hidden, prices are shared, and queries are predicates over paths and neighbours.
  - *Ferryman's Assay:* final assay seals. Here grades are revealed continuously and humours are joint.
  - *Brinebill:* a dryness chain on traded slabs, with player-to-player trades. Here there are none.
  - *Canker & Comb:* public evolution of hidden rot. Here there is market sale and a predicate grammar.

## Determinization sampler
- **Humours:** sequential importance resampling over seasons.
  - At season s, enumerate joint humour vectors (64, or 256 with four cellars).
  - Weight each by the Markov transition × thermometer likelihood.
  - Restrict to constraints ending at s: outside-lot sums exact; own sales exact; rival sales feasible within curd 0–4 (exact if you tasted the lot); sniff inequalities.
  - Bound-check constraints still open, sample a vector, and carry the weight. Resample when the effective sample size falls below N/2.
- **Rival curds:**
  - for sold rival wheels, the curd is fixed by the residual;
  - for held rival wheels, sample uniformly within sniff bounds, factorised per wheel;
  - tasted curds are known.
- **Future chance:** drawn from the public distributions.
- **Subset views:** drop the constraints from forgotten lines. A present-only view assumes each held wheel stayed on its current shelf since entry.
- **Cost:** about 66 × 64 × 5 checks per particle at L1, about 8 ms in Python (about 1 ms vectorised). This sampler is approximate (SIR), not exact.

## Size estimate
| | L0 | L1 | L2 | L3 |
|---|---|---|---|---|
| Decisions | ~122 | ~500 | ~1,000 | ~2,000 |

- **Branching:** 2–25. The first action menu is 6 wheels × 3 targets + 6 move-selects + rest = 25 at most.
- **Action ids:** about 70.
- **Log lines:** about 1.3 per decision.
- **Playout:** L1 about 25 ms; L0 about 6 ms.

## Risks
1. **L1 note-compressibility.** The coded record is ~5 kbit, so the full-versus-note margin may fall below 0.60.
2. **SIR degeneracy.** Exact outside-lot sums can starve particles; this may need constraint-directed proposals.
3. **Economy tuning.** "Sell high grades early" may dominate if the price-impact or rent numbers are off.

## Mechanics tags
hidden-quality inventory ageing; shared hidden Markov field; grade-dependent price impact; descending informed/uninformed offer; adjacency effects; combinatorial history predicates; public-rule supply and demand; glut settlement; hand cap.
