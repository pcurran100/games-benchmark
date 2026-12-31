# Stewards' Reel

## Pitch (2 sentences)
Two stables station hidden-aptitude runners at racecourses whose going (ground condition) both players work every round. At random, the stewards re-run an arbitrary old heat with the same starters, lanes and secret form chips, but under the course's current going and the runners' current owners, so every heat ever run can be decided again.

## Components
- K courses (Ashby, Brae, Corrie, Dunmore, Elm, Fenn). Each has a going marker (Firm–Good–Soft–Heavy) and a printed lane table that gives +1 in two lanes: Ashby 1,2; Brae 5,6; Corrie 3,4; Dunmore 1,6; Elm 2,5; Fenn 3,6.
- R named runners per player. Each runner has a face-down **profile card**: one of the 24 permutations of the values 0,1,2,3 over the four goings.
- 24 **lane cards**. Each is a permutation of lanes 1–6.
- **Form chips** (0 or +1), drawn from a bag and returned after viewing.
- Purse tokens labelled with round and course. They are two-sided: Plain = 1 point, Reviewed = 2 points.
- T claim tickets per player, and a Dispute pool.

## Rules
**Setup.** Chance sets each course's going uniformly. Chance deals each runner a profile, and only its owner looks. Players alternate, starting with P1, and station one runner at a time: either at a course (at most 3 per side per course) or at Rest. This continues until all runners are placed.

**Round r = 1..N.** P1 starts odd rounds and P2 starts even rounds.

1. **Weather.** Chance either shifts one course one step wetter or drier, or leaves everything calm (2K+1 equally likely outcomes).
2. **Actions.** The start player completes (a)–(c), then the other player does the same.
   - (a) **Relocate**: move one own runner to a course with room, or to Rest. You may pass instead.
   - (b) **Work**: shift one course's going one step, choosing a course not yet worked this round. You may pass instead.
   - (c) **Claim** (needs a ticket, at most once per round): name an opponent runner X, or decline. If you name X, the opponent then names any runner Y of yours. X and Y exchange owners and both go to Rest. Each new owner looks at the profile card they received, and the claimer spends one ticket.
3. **Heats.** A heat runs at each course, in alphabetical order, that has at least one runner of each side.
   - Chance draws a lane card. The starters, listed P1's alphabetically then P2's, take lanes in card order.
   - Chance deals each starter a form chip. Each player sees only their own runners' chips.
   - Each starter's score = profile value at the current going + form + lane bonus.
   - Every pair of *opposing* starters duels. The higher score wins; on equal scores the lower lane wins.
   - The side with more duel wins takes that heat's purse token. If duel wins are equal, the token goes to the Dispute pool.
4. **Reviews** (from round D+1). For each of Q reviews, chance draws a heat uniformly from all heats run in rounds ≤ r−D.
   - The heat is re-run with the same starters, the same duel pairs, lanes and form chips, but at the course's **current** going.
   - Each duel credit goes to the **current** owner of the winning runner.
   - The side with more credits receives the purse token, wherever it lies. If credits are equal, the token stays where it is.
   - Either way, the token turns to Reviewed.

**Observations.** Every player receives the following as one-line events:
- weather, relocations, works and claims (but not the profile cards seen in a claim);
- each heat's course, going, and starters with lanes;
- each duel result and each purse movement;
- each review's duel results and purse movement.

Form chips and profiles are seen only by their owner.

**End.** The game ends after round N. Score 1 per Plain purse and 2 per Reviewed purse held. P2 adds 0.5 (komi), so there are no draws, and the higher score wins.

**Position shown.** A player sees:
- all goings and all stations;
- their own runners' profiles;
- the purse tokens each side holds (label and side), and the Dispute pool;
- tickets left and the round number.

**Not shown:** past starters, lanes, form chips, duel results, past owners of runners, profiles of runners you used to own, and which going a review used.

## Load parameter
| load | K | R | N rounds | Q | D | T |
|---|---|---|---|---|---|---|
| 0 | 3 | 5 | 16 | 1 | 3 | 2 |
| 1 | 4 | 9 | 64 | 2 | 6 | 4 |
| 2 | 5 | 11 | 105 | 3 | 8 | 6 |
| 3 | 6 | 13 | 185 | 3 | 10 | 8 |

**Tokens per event line** (one-word runner names):
- heat lane line ≈30;
- private form line ≈15;
- duel line ≈28;
- purse line ≈10;
- so one heat ≈83 tokens, and one review line ≈50.

Round overhead (header and goings, 2 relocations, 2 works, weather, amortised claims) ≈80 tokens at load 1, rising to ≈95 at load 3.

**Decisions per round:** 2 players × (2 relocation + 1 work) = 6. Claims add about 2.5 decisions per ticket.

- **Load 0:** about 2.5 heats per round → 2.5·83 + 50 + 70 ≈ 330 tokens/round × 16 rounds ≈ **5.3k tokens**. Decisions: 10 setup + 96 + 6 ≈ **112**.
- **Load 1:** about 3.5 heats per round → 290 + 100 + 80 = 470 tokens/round × 64 rounds ≈ 30k, plus 1.5k setup ≈ **32k**. Decisions: 18 + 384 + 20 = **422**, which is ≈76 tokens per decision. There are about 224 heats and 116 reviews.
- **Load 2:** about 4.3 heats → 357 + 150 + 90 ≈ 597 tokens/round × 105 rounds ≈ 62.7k, plus setup ≈ **64k**. Decisions: 22 + 630 + 30 ≈ **682**. There are about 450 heats and 290 reviews.
- **Load 3:** about 5.2 heats → 432 + 150 + 95 ≈ 677 tokens/round × 185 rounds ≈ 125k, plus 3k setup ≈ **128k**. Decisions: 26 + 1110 + 40 ≈ **1,176** (under 2,000). There are about 960 heats.

Higher loads raise what must be remembered, not just the log length:
- More heats per round (because K is larger).
- More runners whose profiles must be inferred.
- Longer review delays.
- More claims, each of which re-interprets more old heats.

## Hidden information and chance
**Hidden from the opponent:**
- each runner's profile (24 options);
- each player's form chips in every heat they ran. These are private, are never re-shown, and are **reused by every later review of that heat**.

**Revealed gradually:**
- Duels give threshold constraints on an opponent runner's (profile value at that going + chip).
- Reviews at a different going reveal the same runner at new goings, with the same chip.
- A claim reveals one profile outright.

**Chance:** profiles, weather, lane cards, form chips, and review draws. Lane cards and chips create per-heat raw detail that cannot be compressed. Over about 220 heats and 116 reviews the noise averages out, while stationing and going control decide the result.

## Why it is strategically deep
**Plans:**
1. **Course specialist:** concentrate on two courses and own their going.
2. **Breadth:** contest every course for volume of purses.
3. **Review banking:** steer goings toward ground where your *old* fields win, even at a cost to today's heats.
4. **Claim raid:** take an opponent runner that starred in many old heats, so its old duel credits become yours in every future review.

**Tensions:**
- Working a course's going affects today's heat there and every eligible old heat at that course, and the two often pull in opposite directions.
- Racing a runner at its best going wins now but exposes its profile.
- Claiming early buys information and future heats. Claiming late re-assigns more history.

**The claim response is a real decision.** The responder gives away a runner. That transfers all of its old credits, so the responder wants a runner whose old heats sit at courses where it now loses. The responder also learns a profile.

**Reading the opponent** comes from hard constraints: duel thresholds and their re-interpretation once a profile is learned.

## What a player must remember
1. **Starters and lanes of every heat.**
   - Appears: when the heat is run.
   - Used: in any review of it (uniform over all eligible heats), and in every going-work and claim evaluation that touches that course or runner. Typically 20k+ tokens later.
   - Re-observed: only if that heat happens to be reviewed (about 0.5 times per heat on average at load 1), and the form chips never again.
   - Cost of forgetting: that heat becomes a coin flip in going and claim choices.
2. **Your own form chips in every heat.**
   - Private and never re-shown.
   - Needed to predict reviews even of heats containing only your runners' known profiles.
3. **Duel results.**
   - These constrain opponent profiles and, crucially, the opponent's chip *in that specific heat*.
   - When a later duel or claim pins a profile, the old result re-interprets the chip (for example, "X beat Ash in R12 ⇒ X carried +1 then"). That changes the forecast of R12's review under every going.
4. **Profiles of runners you used to own.**
   - Seen privately and never shown again after a claim.
5. **Ownership history.**
   - Who ran for whom at the time defines the duel pairs.
6. **Review results at other goings.**
   - These add profile and chip information at goings never raced live.

The current position shows only purse labels and holders. It shows none of items 1–6.

## Late-reference mechanism
Each round, chance draws Q heats uniformly from all heats at least D rounds old. Each one is re-resolved from its **raw** details (starters, lanes, private chips, original duel pairs), but under conditions that did not exist when it was logged: the going players have since worked, and owners changed by claims since.

When a heat is logged, no one knows:
- whether it will be drawn;
- what the going will be when it is drawn;
- who will own its runners then.

So no heat's details can be judged unimportant at logging time.

## Sufficient statistic and the 1,000-token note
**Decision-sufficient summary.** For each eligible heat the summary must hold:
- course and original side of each starter;
- lanes;
- own chips;
- duel outcome bits.

That is about 16 compact tokens per heat ("R23A: Fen1 Ash2+ Gale3 Holm4 Ivo6+ | AF AH- GF- ..."). On top of that:
- opponent profile constraints, about 20 tokens per runner;
- former-owned profiles and ownership history, about 100 tokens.

| load | eligible heats at end | summary size |
|---|---|---|
| 1 | ≈220 | ≈3,800 tokens |
| 2 | ≈450 | ≈7,700 tokens |
| 3 | ≈960 | ≈16,000 tokens |

**Why it is not a current-state table:**
- Reviews are majority votes over duel credits, which is non-additive.
- Outcomes depend jointly on going and ownership.
- Each claim re-assigns credits in about 50 old heats.
- Each profile revelation re-interprets old opponent chips heat by heat.

An aggregated table such as "net review value per (course, going)" is wrong after every claim or profile update, and it cannot be recomputed without the raw heats.

**The best 1,000-token note at load 1:**
- opponent profile posteriors (about 200 tokens);
- former profiles and ownership (about 100 tokens);
- about 45 heats chosen as most fragile under likely goings or involving likely claim targets.

It drops about 75% of heats, plus the chips and duel bits for those heats.

**Cost of dropping them:**
- Going work becomes nearly blind to most of the review pool, which holds 3–6 times the current heat's weight late in the game.
- Claim and response choices misjudge which credits move.
- My estimate is that the full-memory player wins about 8–12 more percentage points of the ~116 reviews (worth 2 points each). That is roughly 65% game wins. This is unverified.

**Printed "memory aids" table.** One could list per course per going "my expected review swing". Honestly, until the first claim or profile reveal, this recovers perhaps 40% of the going-work value. It supports no claim decisions and decays at each of the roughly 8 claims.

## Memory value under a uniform opponent model
Every constraint that carries memory value is hard:
- duel outcomes (thresholds on score);
- public lane cards;
- your own private chips;
- profiles revealed by claims;
- review outcomes reusing the same chips.

The opponent's relocation, work and claim choices are never needed as evidence. Even treating them as uniform, a player who remembers R12's starters, lanes, chips and duels can compute R12's review outcome under each going. A forgetful player cannot.

## Seat balance
- **Start player alternates each round**, and N is even. The start player gets first claim on locking a course's going. The second player relocates seeing the first player's move. These roughly offset.
- **Reviews and heats resolve after both players act**, so there is no last-mover heat advantage.
- **Komi 0.5 to P2** removes draws. It is small because the alternation already balances the seats. Tune it to 40–60% in self-play.
- **Claim tickets are equal.** The responder's choice compensates the claimer's choice of target.

## Why simple play loses
- **Greedy** (maximise today's purses) works going for live heats and ignores a review pool worth more late in the game. It never banks goings, and it spends claims on immediately strong runners while handing over high-credit runners in responses.
- **Random** spreads runners into lopsided fields and works goings against itself.
- **First-legal** always relocates the first runner (or passes) and works the first course. That leaves the opponent free to control goings.
- **Deep search** wins because value comes from multi-round going control, profile inference and the claim/response trade.

## Closest existing games and how this differs
**Published games:**
- *Royal Turf*, *Camel Up*, *Long Shot*: these are races driven by betting. Here there is no betting, no movement track and no wagering; races are pairwise duel majorities.
- *El Grande*: area majority. Here majority is over duels of hidden-aptitude runners, and an old majority is re-decided later.
- *Condottiere*: a contest per region. Here there are no cards played into contests.

No published game re-resolves arbitrary past contests under present conditions with ownership transfer.

**Benchmark games:**
- *Belated Salon* re-judges a past epoch chosen by secretly seated critics. Here chance picks single heats, with live re-scoring under player-controlled conditions, and old private chips are reused.
- *Spurious Hands* and *Leat Assize* rule on archived lots and noise slips. Here the old event itself is re-played under new conditions.
- *Firn Line* and *Glacier March* replay claims over fixed hidden terrain. Here the terrain (going) is public and steerable, and the hidden values are runner profiles and per-heat chips.
- *Turning Point* scores grounds via a pendulum, *Gaffer's Frontier* scores colour majorities, and *Writ & Tithe* audits crates. None of these re-runs past contests or transfers past credits through ownership.
- Not forced-reveal: claims are occasional and reveal only to the claimer.

## Determinization sampler
**From my view, the unknowns are:**
- profiles of runners I never owned;
- opponent chips (and chips of runners while the opponent owned them);
- future chance.

**Why it factorises.** Every duel, live or reviewed, pairs a runner that was mine at the time with one that was not. I know my runner's score (my profile and my chip). So each constraint involves exactly one unknown runner and one heat chip.

**Per unknown runner X:**
- For each profile p (24 options), the weight is w(p) = ∏ over X's heats h of Σ_{f∈{0,1}} ½ · [all of X's duels in h and in its reviews are consistent with (p, f)].
- I keep a 24×2 consistency table per (X, h) and update it incrementally.
- Sample p ∝ w, then sample each chip from its table row given p.
- For runners whose profile is known (acquired, or formerly mine), only the chips are sampled.

This is exact. Cost per sample: about 9 runner draws plus about 500 chip draws, roughly 0.3 ms. Incremental updates cost about 50 µs per event.

**Subset views** (present only, last 8k tokens, or the summary):
- Constraints come only from the remembered events.
- For forgotten heats, the state still needs starters, lanes and chips. These are sampled independently per heat from the prior: field size, runners from the side's current stable, a uniform lane card, uniform chips.
- Each heat is optionally accepted only if consistent with the purse label and holder (per-heat rejection, about 3 tries).
- Cost is about 5 ms for 200 heats.

All chance is explicit and replayable.

## Size estimate
**Decisions per game:** about 112 / 422 / 682 / 1,176 for loads 0–3.

**Branching:**
- relocate runner ≤14;
- destination ≤7;
- work ≤13;
- claim ≤14;
- response ≤13.

**Action ids:**
- 26 runner ids for relocation + 1 pass;
- 7 destinations (6 courses + Rest);
- 13 works;
- 26 claim targets + 1 decline;
- 26 responses.

Total ≈100.

**Chance nodes:** per heat, 1 lane card (24 outcomes) + 2 chip nodes (≤8 outcomes each). Per round, 1 weather node, and 2 nodes per review (a block of ≤30 heats, then a heat within it).

**Events:** about 4 to 6 log lines per decision.

**Playout cost:** a load-1 game has about 64 × 33 ≈ 2,100 nodes. With array-based state that is ≈20–35 ms in Python.

## Risks
1. **Review weight versus live heats.** If live purses dominate, memory value shrinks. Mitigations: the Reviewed ×2 value, and raising Q or the review value.
2. **Profiles learned too fast.** Profiles have only 24 options and scores range 0–5. This makes profile knowledge a small table; the per-heat raw detail and chips must carry the memory value. If tests show a weak memory gap, add a second chip level or widen the lane tables.
3. **Playout speed and search cost.** About 2,100 nodes with a rising review pool may brush the 50 ms limit. Precompute review outcomes per heat per going, and invalidate them on claims.

## Mechanics tags
reruns of past contests; area/course majority via pairwise duels; hidden runner aptitudes; private per-event chance chips reused later; player-steerable shared conditions; ownership transfer re-attributing history; threshold-constraint deduction; late reference to arbitrary old events.
