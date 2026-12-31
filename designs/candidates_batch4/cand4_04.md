# Long Bore Post

## Pitch (2 sentences)
Two rival clerks share a sorting office of long pneumatic bores. Every capsule pushed into a bore's intake shoves the oldest capsule out of its outlet, so the clerk who remembers what went in, when, and by whom knows what will come out.

## Components
- **Bores** A–G (T = 7; T = 5 at load 0). Each is an opaque FIFO tube with a fixed length L, always full. Slot 1 is the outlet.
- **Capsules**: 5 colours (Amber, Blue, Coral, Dove, Emerald) × 6 values (−3, −2, −1, +1, +2, +4), with `c` copies of each type, shuffled into the deck.
- **Tray**: a face-up queue, ordered oldest to newest.
- **Racks**: one per player, face-up.
- **Hands**: 3 secret capsules per player.

## Rules
**Setup.**
1. Shuffle the deck.
2. Fill every bore from outlet to intake. Reveal each capsule to both players as it is placed, then hide it inside the bore.
3. Deal each player 3 capsules secretly.
4. Reveal 3 capsules onto the tray.

**Turns.** Play lasts turns t = 1…N. P1 moves on odd turns and P2 on even turns. The mover is M.
1. **Post (the only decision).** M chooses one hand capsule and one bore X, and pushes the capsule into X's intake face-down. Every capsule in X shifts one slot. The outlet capsule is ejected, revealed and placed in M's rack. The opponent learns only which bore was used.
2. **Sweep 1.** The top deck capsule is shown to M only and pushed into bore s1 = (2t−2) mod T. The capsule it ejects is revealed and appended to the tray.
3. **Sweep 2.** The oldest tray capsule is pushed into bore s2 = (2t−1) mod T. The capsule it ejects is revealed and appended to the tray.
4. **Take.** M takes the oldest tray capsule into hand. This is public.

The tray always returns to 3 capsules. With this queue order, a Sweep-1 ejection on your turn becomes your opponent's next take, and a Sweep-2 ejection is re-posted by the next turn's Sweep 2.

**Legal actions.** Any distinct hand capsule (hand sorted by colour, then value) × any bore. That gives at most 21 options, or 15 at load 0. Action id = 7 × handIndex + bore.

**Observations.** Each event is one line in the player's log, for example:
- "T41: P2 posts a capsule into bore F." (in P2's own log: "T41: you post Coral+4 into bore F.")
- "T41: bore F ejects Blue−2 to P2's rack."
- "T41: sweep posts a sealed capsule into bore C (shown to P2)." (P2's log names it.)
- "T41: bore C ejects Amber+1 to tray."
- "T41: sweep posts Dove−3 from tray into bore D."
- "T41: bore D ejects Emerald+2 to tray."
- "T41: P2 takes Amber+1 from tray."

Setup lines read like "Setup: bore C slot 17 = Blue−2." Each player's own dealt hand is shown privately.

**End and scoring.** The game ends after turn N (N is even). Each player scores:
- the sum of the values in their rack;
- **B** for each colour in which their rack holds strictly more capsules than the opponent's;
- minus the absolute value of every negative capsule left in their hand. Positive capsules left in hand score nothing.

P2 adds komi κ (a half-integer, calibrated by self-play; initial value 1.5). There are no draws.

**Position shown.**
- Turn number, bore letters and lengths, and this turn's s1/s2.
- Tray contents in order.
- Both racks.
- Own hand, opponent's hand size (always 3), deck size.

**Position NOT shown.**
- Any bore content, including capsules once revealed and later reinserted.
- Who posted into which slot, and when.
- Push counts.
- Your own past private sightings.
- The opponent's hand.
- Which capsules have already circulated.

## Load parameter

| load | T | bore lengths | S = Σ L | N turns | copies c | B |
|---|---|---|---|---|---|---|
| 0 | 5 | 12, 15, 18, 21, 24 | 90 | 120 | 8 | 5 |
| 1 | 7 | 48…84 step 6 | 462 | 330 | 27 | 10 |
| 2 | 7 | 96…168 step 12 | 924 | 664 | 54 | 15 |
| 3 | 7 | 192…336 step 24 | 1848 | 1330 | 107 | 20 |

The deck must cover S + 9 + N capsules. For example, at load 1: 801 needed ≤ 810 available.

**Log size.**
- Each turn produces 7 lines of about 11.5 tokens, so about 80 tokens per decision.
- Setup produces S + 6 lines of about 11 tokens.

| load | setup tokens | turn tokens | total history | decisions |
|---|---|---|---|---|
| 0 | 96 × 11 ≈ 1.1k | 120 × 80 = 9.6k | ≈ 10.7k | 120 |
| 1 | 468 × 11 ≈ 5.1k | 330 × 80 = 26.4k | ≈ 31.5k | 330 (≤ 500) |
| 2 | 930 × 11 ≈ 10.2k | 664 × 80 = 53.1k | ≈ 63.3k | 664 |
| 3 | 1854 × 11 ≈ 20.4k | 1330 × 80 = 106.4k | ≈ 126.8k | 1330 (≤ 2000) |

**Delay.** Each bore receives on average 3/T pushes per turn (two sweeps plus one post), so a capsule spends about T·L/3 turns inside it.

| load | transit (turns) | transit (tokens) |
|---|---|---|
| 0 | 20–40 | — |
| 1 | 112–196 | 9k–16k |
| 2 | 224–392 | 18k–31k |
| 3 | 448–784 | 36k–63k |

Every bore cycles about 1.7–3 times per game, so every setup line and every insertion reaches an outlet at least once. Load doubles both the number of tracked slots and the delay. The rules do not change.

## Hidden information and chance
- **P1 and P2 each hide:**
  - their initial hand of 3;
  - which hand capsule they posted on each turn (the opponent knows the candidate set, because takes are public);
  - every deck capsule their Sweep 1 showed only to them.
- **Chance** decides the setup fill, the sweep-1 draws and the initial tray. Almost all of it is revealed to at least one player. Chance therefore decides who knows what. Value is earned by choosing outlets and timing.
- **Reveals** are automatic (ejections) and never chosen. This is not a forced-reveal game.

## Why it is strategically deep
- **Exposure parity.** Taking a +2 outlet exposes the next slot. If that slot is a +4, you have handed it to the opponent. Each bore behaves like a coin-row, and seven of them interlock with a public, deterministic sweep schedule that pushes two bores per turn. You can stall on a bore you know the sweep will clear, or force the opponent to break a jam.
- **Tray steering.** Pushing s1 or s2 yourself before the sweep changes which capsule the sweep ejects. A Sweep-1 ejection becomes your opponent's next hand capsule, so you can feed them a −3 they must eventually post or eat. You can also deny them a +4.
- **Posting is long-range planning.** Hand positives are worthless at the end, so every good capsule must eventually go into a bore, where whoever pushes at the right moment gets it. You either bank it where the opponent's model predicts junk, or bury negatives where they will surface at forced moments.
- **Majorities.** A Coral−1 can be worth +9 if it clinches Coral. "Good" and "bad" depend on both racks.
- **Reading.** The opponent's posts are drawn from a known shell of 3 capsules. You can play "shell games", holding a +4 for many turns while posting decoys. Their reluctance to push a bore whose outlet you cannot see (because they sighted it) is evidence about what is in it.

Viable plans include harvester (tempo and parity control), trapper (timed negatives), majority hunter, and fog-keeper (maximise the opponent's uncertainty about your posts).

## What a player must remember
1. **Setup reveals** (462 at load 1). Used when each slot nears its outlet: 112–196+ turns later, at 9k–16k+ tokens. Forgetting them makes all outlets blind for the first transit.
2. **Sweep-2 reinsertions.** These were public tray capsules, then hidden. Used one transit later. Same cost.
3. **Your own posts and private sightings,** together with the push count since each one. Used one transit later. These are your only private edge.
4. **The opponent's take chain and post times.** When one opponent post emerges (one transit later), its identity re-resolves all their posts in that hand window. Example:
   - P2 took Coral+4 at T60 and posted at T62 (D), T64 (A) and T66 (F).
   - At T240, A ejects Blue−3, which you compute is the T64 post.
   - So D's and F's slots are now each roughly 50% Coral+4.
5. **Opponent behaviour in context.** Examples: which bores they avoided while a particular slot sat at an outlet, and what they posted right after a private sighting. This only means something relative to the bore state at that moment.
6. **Order and timing.** Slot positions are push counts since insertion. Knowing that capsules entered is useless without knowing exactly when relative to every later push.

A player who remembers only the last ~8k tokens (about 100 turns at load 1) knows only capsules still deep in the bores. Every outlet is then a blind draw (mean value about 0.17). The full-memory player picks the best of seven known outlets every turn and handles exposure correctly. This should be a decisive gap. A present-only player is fully blind.

## Why it is hard to summarise
**Best note.**
- Seven per-bore strings of type codes ("b-2 C4 a1 ?p …"), shifted every push. Slots unknown to you are marked with the opponent's post time or sighting time.
- The opponent's unresolved take/post chain as candidate sets.

**What that note costs.**
- Load 1: about 462 slots × 2 tokens + about 60 unresolved opponent posts × 7 tokens ≈ 1,350 tokens. That is at the budget, with zero slack. Any bookkeeping slip is permanent, because nothing can be re-observed.
- Load 2: 2× the budget.
- Load 3: 4× the budget. The writer must drop colour detail (and so majority play), or drop deep slots. Deep slots become outlets later, so dropping them produces scheduled blindness.

**Why the opponent layer resists notes.** Candidate sets are joint. Storing marginals loses the coupling that resolves when one post emerges. Behavioural evidence can only be judged against the bore state at that moment, which the note no longer has.

**Memory-aid table.** It would print, for each bore and slot, the type or the candidate set. To be honest, such a table captures most of the hard value at every load. Full history would keep only the joint opponent-chain deduction and behavioural reading: a real but moderate edge. The design's claim against notes rests on table size scaling past 1,500 tokens (loads 2–3) and on the joint chain, not on facts being unstorable in principle.

## Seat balance
- **First pick.** P1 takes the first known outlet. P2 gets the last ejection.
- **Sweep schedule.** It cycles every 7 turns over 7 bores. T is odd, so over 14 turns each player meets every (s1, s2) pair equally.
- **Tray feeding.** Each player's sweep ejection feeds the other. This is symmetric.
- **Komi.** The remaining first-pick value is compensated by komi κ, set to the median P2 deficit in 2,000 strong self-play games and rounded to a half-integer. Expected size: 1–3 points, about one capsule's value.

## Why simple play loses
- **Greedy** (maximise immediate rack value) ignores the second slot, so it routinely exposes +4s and walks into bores the sweep was about to clear. Its posts and tray steering are arbitrary: no immediate points ride on them.
- **Random and first-legal players** pick blind among outlets and post capsules in a predictable or wasteful order. They should land well under 35%.
- **Search depth matters.** Exposure and sweep interactions run 2–6 plies deep across 7 queues, so 1000 vs 10 simulations should separate clearly.

## Closest existing games and how this differs
- **Patchwork** (pick from the front of a circular market) and **coin-row games**: these are public, single queues taken from the front. Here, seven hidden FIFO delay lines are fed by both players and the house, and what emerges was inserted hundreds of turns earlier, partly secretly.
- **Sushi Go** (circulating cards): it has open drafting, not long delays.
- **Monsoon Ropewalk**: a single draining hazard queue. Here, many persistent loops circulate, items re-enter and outputs are harvested.
- **Homing Season**: captured cards return after a timer. Here, emergence timing is set by the joint push history of both players and a schedule, and posting is the core decision.

## Determinization sampler
For player i:
1. **Unseen pool U** = deck multiset − everything i has seen.
2. **Required initial types R:** revealed opponent posts that their takes cannot cover. A forward pass with greedy matching finds them.
3. **Opponent initial hand** = R + a uniform draw from U − R.
4. **Opponent's unrevealed sightings:** sequential draws without replacement from the rest of U. Sightings that have since been ejected are fixed.
5. **Opponent post identities, forward in time:** at each unrevealed post, choose uniformly among hand items not reserved for a later revealed post.
   - The number of non-reserved items at each step is the same on every consistent path, and it is always ≥ 1.
   - So this samples exactly uniformly over consistent histories, without rejection.
6. **Replay** the game to rebuild bore contents.

Cost is O(S + N), about 1–3 ms in Python. All chance (setup fill, sweep draws, tray) consists of explicit chance nodes with ≤ 30 outcomes, so forgotten outcomes and moves can be redrawn the same way, by conditioning on still-remembered later observations.

## Size estimate
- **Decisions:** 120 / 330 / 664 / 1330 at loads 0 / 1 / 2 / 3.
- **Branching:** ≤ 15 at load 0 and ≤ 21 at loads 1–3; 21 action ids.
- **Events:** 7 lines per decision (about 80 tokens).
- **Chance nodes:** S + N + 9.
- **Playout:** load-1 random playout ≈ 330 turns × 3 deque pushes plus about 800 draws, ≈ 8–12 ms in Python.

## Risks
1. **A dominant heuristic.** "Take the best known outlet, post the worst capsule" may come close to optimal for a player with full information, shrinking search-skill gaps. Majority bonuses, exposure parity and end-hand penalties may need strengthening, for example a larger B.
2. **Note resistance at load 1 is marginal.** A meticulous compact note may nearly match full history. The claim is strong only at loads 2–3, and a memory-aid table would erase most of the gap.
3. **Luck.** Sweep draws shown to one player only could swing games if those capsules cluster in value. Watch the variance of the margin and the 1000-vs-10 simulation result.

## Mechanics tags
long delay lines; shared FIFO queues; push-out harvesting; public schedule tempo; hidden post identity (shell tracking); private sightings; revealed-then-hidden tracking; colour majority; deduction with joint constraints; no betting; no forced reveal
