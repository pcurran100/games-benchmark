# Lantern Cant

## Pitch (2 sentences)
Two smugglers signal their boats with lantern pairs read through a secret arithmetic key. Each landing quietly builds hidden majorities in seven coves, and each landing also teaches the rival customs cutter a little more of the key.

## Components
- **Coves:** seven coves, 0–6, on a ring. Each has a public price from 1 to 5.
- **Lanterns:** each player has seven lantern colours, A–G (Amber, Blue, Crimson, Dun, Emerald, Flax, Grey).
- **Key:** each player has a secret key that assigns the values 0–6 to their colours (a permutation).
- **Other pieces:** one cutter per player, hidden crates (each player's per-cove counts are behind a screen), a tide queue of three cove cards, and score tokens.

## Rules
**Setup.** Chance deals each player's key one colour at a time (7, 6, …, 1 outcomes). Chance sets each cove's price (1–5). Chance then draws three tide cards (cove 0–6, repeats allowed) into the public queue. The game lasts S seasons of W watches, with W even. The lookout width is w (see Load). Player 1 starts watch 1, and the starter alternates every watch.

**Watch.** The starter plays a half-watch, then the other player plays one.

**Half-watch** (X is the active player, Y the opponent):
1. **Signal.** X chooses one of two options:
   - **Hoist:** X hoists two different own colours (21 choices).
   - **Retrim:** X retrims (1 choice), then chooses two own colours (21 choices) and secretly swaps their values. Only "X retrims" is announced, not the colours. Go to step 4.
2. **Patrol.** Y moves their cutter to any cove (7 choices). This is announced.
3. **Landing.** The destination is d = (value₁ + value₂) mod 7 under X's current key.
   - **Seized:** if Y's cutter is at d, "seized at cove d" is announced and Y scores 2.
   - **Landed:** otherwise X adds a hidden crate at d. Chance draws a lookout r in 0…w−1, and "landed; light within coves d−r … d−r+w−1" is announced (mod 7).
   - **Gossip** (only after a landing): chance picks two distinct coves p and q. It is announced whether X has more crates at p, more at q, or equal.
4. **Drift.** Chance picks one cove and a new price for it (1–5). This is announced.
5. **Tide.** The cove on the front queue card tides. The player with more crates there scores its price. Only the winner (or "tied") is announced, never the counts. The card is discarded and chance draws a new card for the back of the queue, which is announced.

**Season end.**
- **Ebb:** every player's crate count at every cove halves, rounded down.
- **Informant:** if seasons remain, chance picks one colour of each player, and its current value is announced.

**End.**
- After the last half-watch of season S, before the ebb, all crates are revealed. Every cove pays its price to the player with more crates there.
- The higher score wins. Player 2 adds komi 0.5, so there are no draws.
- The game lasts exactly 2SW half-watches, each with at most 2 decisions.

**Observations.** Every announcement is one log line seen by both players. Each player also always sees their own key and their own crate counts.

**Position** (shown at each decision):
- **Shown:** season, watch, half and phase; prices; the tide queue; scores; current cutter positions; your key; your crates per cove.
- **Not shown:** any past hoist, patrol, seizure, lookout arc, gossip result, tide winner, informant value, retrim, or the timing of a retrim. Past prices and past queues are not shown either. Nothing is shown about the opponent's key or crates.

## Load parameter
Rules are identical at every load; only the parameters change:

| load | S | W | w (lookout width) | half-watches | decisions |
|---|---|---|---|---|---|
| 0 | 2 | 14 | 3 | 56 | ≈115 |
| 1 | 5 | 24 | 4 | 240 | ≈490 |
| 2 | 10 | 24 | 5 | 480 | ≈980 |
| 3 | 20 | 24 | 6 | 960 | ≈1,950 |

Decisions are 2 per half-watch: hoist + patrol, or retrim + swap.

**Log lines per landing half-watch: 7.** These are hoist, patrol, landing/lookout, gossip, drift, tide and new card. A seizure or retrim half-watch has 4–5 lines. That averages about 6.6 lines per half-watch, or about 3.3 lines per decision.

**Line length.** Lines are short but complete, for example "Watch 37b: Player 1 lands unseen; light within coves 2–5." They average about 19 tokens. That gives about 126 tokens per half-watch, or about 63 tokens per decision.

**History at the last decision:**
- load 0: 56 × 126 ≈ 7k tokens.
- load 1: 240 × 126 ≈ 30k, plus about 5 seasons × 3 lines × 19 tokens ≈ 0.3k, so about 32k.
- load 2: 480 × 126 + about 0.6k ≈ 61k + 0.6k, so about 64k.
- load 3: 960 × 126 + about 1.1k ≈ 121k + 1.1k, so about 128k.

**Why the needed information grows with load, not just the length:**
- **Crates are permanent** apart from halvings, so the joint state behind the final reckoning covers twice as many landings at each step.
- **Evidence gets thinner:** the lookout arc widens with load (3→6 coves). Each landing therefore leaks less, so cracking a key needs proportionally more history, and the inference horizon stays a fixed fraction of the game.
- **Key histories get longer:** there are more retrims and informants, so the swap chains that must be untangled are longer.

## Hidden information and chance
**Hidden information.** Each player's hidden information is their key history: the initial permutation plus every retrim swap. Each player's crate counts follow deterministically from that history and the public record.

**What chance controls:**
- **Mostly knowledge:** lookout offsets, gossip pairs and informant colours decide what players learn.
- **Some scoring:** prices and tide cards affect scoring, but symmetrically and with three tides visible in advance.

**How the key leaks:**
- **Seizures** pin down an exact pair sum.
- **Misses** exclude one cove.
- **Lookout arcs** restrict the sum to w coves.
- **Gossip and tide winners** give inequalities over crate counts, which are sums over many past landings.
- **Informants** pin down one colour at one moment.

**Your own information as an asset.** The owner never reveals by obligation. Retrims are voluntary and conceal which colours were swapped.

## Why it is strategically deep
**Several viable plans:**
- **Plain speaker:** land efficiently on high-priced coves that are about to tide, and retrim often to stay ahead of decoding.
- **Mumbler:** cycle among the three pairs that hit each cove, plant decoy landings in coves that are not due to tide, and build majorities in coves that only enter the queue later.
- **Hound:** patrol mainly to test hypotheses rather than to seize, and harvest seizures later at the big tides.
- **Sandbagger:** having cracked the key, deliberately patrol wrong on cheap landings. This stops the owner noticing and retrimming, and saves the knowledge for decisive moments.

**Concrete tensions:**
- **Landing where it scores is landing where you are expected.** The opponent reads a hoist together with the prices, the queue and the known majorities.
- **Pair choice trades two kinds of leak.** Reusing one pair keeps the evidence redundant but makes it a recognisable "word". Varying pairs spreads the evidence over more key constraints.
- **Retrimming costs a landing and gives up a tide's worth of tempo.** Swapping the wrong colours wastes it. The right swap targets the colours the opponent's patrols show they know.
- **Patrols leak beliefs.** The owner watches where the cutter goes after each of their hoists to judge how much of the key has been cracked.
- **The ebb creates timing tension.** A big lead built late in a season is halved before it can pay at many tides.
- **Majorities are never shown.** Contesting a cove needs an estimate of the opponent's count from decoded history.

## What a player must remember
Distances below use load 1, where about 126 tokens ≈ one half-watch.

**Facts that matter later:**
1. **Every opponent hoist and its outcome** (patrol miss, lookout arc).
   - **When it appears:** once.
   - **When it is used:** when the key segment is finally cracked, often 30–100 half-watches later (4k–13k tokens). The old hoist is then decoded to locate that crate, which still counts, halved, at every later tide and at the final reckoning.
   - **Cost of forgetting:** opponent crate estimates are wrong by 5–15 crates per season of lost history, so majority fights are misplayed.
2. **Retrim timings, in order.** A retrim splits the hoists into key segments, so decoding a hoist needs to know which segment it falls in. Getting the order wrong mis-decodes whole stretches.
3. **Seizures.** Each gives an exact sum for one key segment. A later informant or seizure that crosses a retrim identifies which swap happened. That retroactively re-interprets every hoist in between (relevance becomes clear only later).
4. **Informant values.** One appears per season, about 6k tokens apart. Each is used both forwards (current key) and backwards, together with the swap chain.
5. **Gossip comparisons and tide winners.** These are inequalities over the counts at that exact moment, so order and timing relative to landings and ebbs matter. They are weak when announced and become decisive once part of the key is known.
6. **The context of each opponent hoist:** prices, the tide queue, and which coves they appeared to be contesting. This is soft evidence about the intended destination.
7. **Your own hoists against their patrols** since each of your retrims. This tells you which of your colours are exposed, and so when to retrim and which pair to swap. Forgetting it means being seized repeatedly or retrimming wastefully.

**The position does not show** any of 1–7 (see Rules). A player who remembers only the last ~8k tokens has about two seasons of evidence. They cannot place the opponent's older crates, which carry most of the count. They also lose seizures and informants from before the window, and the swap chain linking them to the present.

## Why it is hard to summarise
**The best short note (≤1,500 tokens):**
- a 7×7 marginal belief matrix over the opponent's current key (about 250 tokens);
- estimated opponent crates per cove with uncertainty (about 60);
- the opponent's hoists since the last ebb, with arcs (about 400);
- per earlier season, a pair-count vector of opponent hoists (21 numbers per season; about 300 at load 1);
- retrim watch numbers;
- a sketch of which of my colours are exposed.

**What the note loses:**
- **Joint structure.** Marginals throw away the correlations between colour values. The true posterior is a set of key histories, 5040 × 21^R of them.
- **Retroactive re-decoding.** After compression, a later swap identification cannot re-decode the hoists in that segment. The arcs and misses were folded into marginals under the wrong hypothesis.
- **Order.** Pair-count vectors drop the order of hoists relative to tides and gossip. The inequality constraints are therefore unusable, and those constraints are exactly what ties hidden counts to keys.
- **Context.** All contextual evidence (item 6) is gone.
- **Scale at load 3.** The raw per-season vectors alone, 20 × 21 numbers, plus segment markers, exceed the budget.

**What a printed "memory aid" table would hold.** It would list seizure sums, informant values, retrim times, gossip and tide results, and all hoists with their arcs. A player with that table recovers most of the deductive value. Honesty requires saying so.

**What the table still loses:**
- the situational context of each hoist (target inference);
- the opponent's patrol pattern as evidence of their beliefs, which drives retrim timing and choice.

Those are strategic, not deductive, so the gap between table and full history is moderate. The gap between a note and full history should be large.

## Seat balance
**Sources of seat advantage:**
- **Starting.** The start player alternates every watch and W is even, so each player starts exactly half the watches. Every per-half-watch asymmetry is balanced: the tide immediately after one's own landing, gossip about the active player, and seeing the other's patrol first.
- **Last landing.** The last half-watch belongs to Player 1, because Player 2 starts the even-numbered final watch.

**Compensation.** Player 2 gets komi 0.5, which also breaks every tie. The estimated value of the last landing is about 1 point: average price 3 × roughly a 0.3 chance of swinging a majority, against the cutter's 1/7 baseline. Self-play should tune the komi among 0.5, 1.5 and 2.5, keeping it half-integer.

## Why simple play loses
- **Greedy.** It always lands on the front-queue cove with the highest price and never retrims. Its destinations become predictable from context alone, so it is seized at high rates by about mid-season. It also never invests in majorities of coves that are not yet queued.
- **Random.** It patrols at the 1/7 baseline, leaks nothing useful, but also builds nothing. Its landings are spread evenly, so focused majorities beat it.
- **First legal move.** It always hoists colours A+B (a constant destination) and always patrols cove 0. It is seized every half-watch after one observation.
- **No free information.** Information costs something now: a retrim gives up a landing, a test patrol gives up a likely seizure, and a decoy gives up majority efficiency. Lookahead search weighs these trade-offs; one-step play cannot.

## Closest existing games and how this differs
- **Decrypto** (teams infer secret code mappings from clue history and attempt interceptions). Lantern Cant differs in several ways:
  - There are no semantic clues: the mapping is arithmetic on a ring.
  - Signals have hidden, permanent board effects (crates).
  - Interception is a spatial guess with point stakes, made with the signal visible.
  - Keys are rekeyed mid-game by hidden swaps.
  - Scoring comes from hidden area majorities revealed only as winners.
- **El Grande's castillo / hidden-majority placement.** In those games the placement location is chosen openly. Here it is encrypted.
- **Mastermind** (sum feedback). There, the code breaker chooses the queries. Here, the code owner chooses them, adversarially.

## Determinization sampler
**What is hidden.** From player i's view, the only hidden object is the opponent's key history H = (σ₀, swap₁ … swap_R). Everything else follows deterministically from H and public lines: decoded destinations, crate counts after each landing and ebb, lookout offsets (r = d − arc start must lie in 0…w−1), gossip results and tide winners.

**Exact phase.** Before the first opponent retrim, keep a 5040-bit mask of consistent σ₀, filtered event by event. This is exact.

**Branching particle filter.** At a retrim, each surviving particle is branched into its 21 swaps. Each particle stores (current key, per-cove crate counts). Each new public event filters the particles with an O(1) check. If more than N = 4,096 survive, subsample uniformly. If fewer than N/8 remain, rejuvenate:
- propose re-drawing one past swap or transposing two values of σ₀;
- replay the opponent's landing list (≤960 landings at load 3, vectorised in numpy);
- accept only if every constraint holds.

The result is near-exact.

**Cost:**
- incremental: about 0.2 ms per event;
- one sample: O(1);
- full rebuild from a log: about 20–40 ms.

Unseen future chance is drawn fresh.

**Compatibility with redrawing forgotten events.** If the generic forgetful sampler redraws forgotten public events (opponent hoists or patrols, lookouts, gossip pairs, drift), it passes the altered record to the sampler, which rebuilds the filter. All chance happens at explicit nodes with at most 7 outcomes and replays deterministically.

## Size estimate
- **Decisions:** about 115 / 490 / 980 / 1,950 at loads 0–3.
- **Branching:** 22 (signal), 21 (swap), 7 (patrol).
- **Action ids:** 50 in total (21 hoists, 1 retrim, 21 swaps, 7 patrols).
- **Chance nodes:** key deal (≤7), lookout (≤6), gossip (7 then 6), drift (7 then 5), tide card (7), informant (7).
- **Events:** about 3.3 log lines per decision.
- **Playout:** about 10 integer operations and 5 chance draws per half-watch. A random load-1 playout runs in roughly 3–6 ms in Python.

## Risks
1. **Leak-rate calibration.** Keys may be cracked within a few dozen landings, so the recent window suffices, or never cracked, so memory is useless. The tuning knobs are w, gossip frequency, informant frequency and seizure value (2). Target: an untouched key is cracked about once per season.
2. **The note may close the gap at load 1.** A disciplined note keeping per-season pair counts plus the top 50 key hypotheses may come close to full memory at load 1. The summary-resistance claim rests mainly on loads 2–3, retrim chains and contextual reading, and must be measured.
3. **Sampler degeneracy and seat bias.** Long retrim chains may leave the particle filter with few or no consistent particles, making it slow or inaccurate. The last-landing edge may also need a larger komi.

## Mechanics tags
private arithmetic cipher; signal decoding; interception; hidden area majority; rekeying by secret swap; inequality gossip; periodic halving; constraint-based deduction; contextual inference; tide scheduling.
