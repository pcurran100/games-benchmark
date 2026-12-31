# Weighbridge Night

## Pitch (2 sentences)
Rows of identical sealed crates edge toward a night-market gate. Porters on both sides set junctions that swap crates or "weigh" them, sending the heavier crate one way without anyone seeing whether it moved. Each player knows only their own crates when a row enters, and must track them, and guess the rival's, through a long web of hidden weighings and crier rumours until the row is opened at the stalls.

## Components
- A street of 9 lanes: lane 1 is west, lane 9 is east.
- Stalls: lanes 1–3 belong to Amber, lanes 7–9 belong to Jade, and lanes 4–6 are the Square.
- E rows of 9 crates each. A row holds one Light crate (weight 1–3), one Middle crate (4–6) and one Heavy crate (7–9) of each seal: Amber, Jade and Grey.
- Every crate has the same back.
- Each row has a permanent number (#1, #2, …).
- Score track.

## Rules
**Load.** Two numbers depend on load: D is the number of rows on the street at once, and E is the total number of rows. The values (D, E) are: load 0 = (7, 18), load 1 = (14, 38), load 2 = (20, 58), load 3 = (28, 80).

**Dealing a row.** A row is dealt by chance in two steps:
1. In each weight band (Light, Middle, Heavy), the three weights are assigned to the three seals (6 outcomes per band).
2. The nine crates are dealt into lanes 1→9, one lane at a time.

All weights within a row are distinct.

**Setup.** Deal rows #1…#D into positions 1…D, with position 1 at the gate. Each player privately receives a **slip** for every crate of their own seal. A slip gives row, lane and weight. The remaining E−D rows form the stock.

**Night n (n = 1…E).** Amber is the first porter on odd nights and Jade on even nights.

1. **Work.** For each occupied position, from 1 upward, the porter on duty takes one action on that row. Porters alternate, starting with the first porter. Two kinds of action are possible:
   - **Junction** at gap g, between lanes g and g+1 (g = 1…8). There are three kinds:
     - **Cross:** the two crates swap.
     - **West-weigh:** the heavier crate ends up in lane g.
     - **East-weigh:** the heavier crate ends up in lane g+1.

     The junction itself is announced. Whether a weigh actually swapped the crates is not announced.
   - **Lantern:** then choose a lane. You privately see that crate's seal and weight. The lane you chose is announced.

   After each action the **Crier** (chance) makes two statements about that row:
   - Two distinct uniformly drawn lanes: "same seal" or "different seals".
   - Two further distinct lanes: which crate is heavier.
2. **Dawn.** The row at position 1 leaves. Each crate is opened publicly and goes to the stall of its lane. Each crate in your stall scores for you:
   - Your seal: + its tier (Light 1, Middle 2, Heavy 3).
   - The opponent's seal: +1.
   - Grey: −1.

   Crates in the Square score nothing.
3. **Shift.** All rows advance one position. If the stock is not empty, a new row is dealt at position D, and each player receives slips for their own crates in it.

**End.** The game ends after night E, when the street is empty. The higher score wins. A tie goes to Jade (komi ½).

**Decisions.** An action decision has 25 options (24 junctions + Lantern). After Lantern there is a second decision with 9 options (the lane). Total decisions are finite: placements plus lanterns, at most 2 × placements.

**Observations.** Each observation is one log line naming the night and the row number:
- Public lines: every action, every crier statement, and every opened crate (lane, seal, weight, stall, points).
- Private lines: your slips and your lantern results.

**Position shown.** The position shows:
- the night;
- the scores;
- the porter on duty and the row being worked;
- the grid of numbered rows of identical crates.

It never shows any seal or weight (including your own), past junctions, crier statements, lantern results or opened crates.

## Load parameter
A placement produces about 3 lines of about 17 tokens each, roughly 51 tokens. Example lines:
- "Night 12, row #19: Jade sets an east-weigh at lanes 6|7."
- "Night 12, row #19: crier — lanes 2 and 7 hold different seals."

Each dawn adds 9 opening lines of about 20 tokens (about 180 tokens). Each new row adds 3 slips of about 16 tokens. Lanterns are assumed to be about 8% of placements; each adds one decision and one private line.

Total placements = D(D+1)/2 for the initial rows + (E−D)·D for the rows that enter later.

| load | D | E | placements | decisions | tokens (placements + dawns + slips + lanterns) | entry→exit delay (D × tokens per night) | crates tracked |
|---|---|---|---|---|---|---|---|
| 0 | 7 | 18 | 28+77=105 | ≈113 | 5.4k+3.2k+0.9k ≈ **9.5k** | 7×587 ≈ 4k | 63 |
| 1 | 14 | 38 | 105+336=441 | ≈476 | 22.5k+6.8k+1.9k+0.6k ≈ **31.8k** | 14×944 ≈ **13k** | 126 |
| 2 | 20 | 58 | 210+760=970 | ≈1,050 | 49.5k+10.4k+2.8k+1.2k ≈ **63.9k** | 20×1,250 ≈ **25k** | 180 |
| 3 | 28 | 80 | 406+1,456=1,862 | ≈2,010 | 95.0k+14.4k+3.8k+2.4k ≈ **116k** | 28×1,660 ≈ **46k** | 252 |

Load 3 lands at about 116k tokens. Raising E to 86 gives about 125k tokens and about 2,160 decisions, if the budget allows.

What grows with load:
- the number of rows tracked at once;
- the number of junctions each row passes through (D);
- the delay between a slip and the dawn where it scores.

An 8k-token window covers about 8.5 nights at load 1, 6.4 at load 2 and 4.8 at load 3. That means the scoring-end rows have lost their slips: the bottom 5 of 14, 13 of 20 and 23 of 28 respectively. The rules themselves do not change with load.

## Hidden information and chance
- **Private to each player:** the seals and weights of their own crates (from slips) and their lantern results.
- **Learned by deduction:**
  - Your slip weights tell you the two remaining weights in each band, which belong to the opponent and Grey (8 combinations per row).
  - Each crier statement constrains positions at one moment in time.
  - The opponent's junctions and lanterns are soft evidence about what they hold.
- **Chance decides knowledge, not the winner:**
  - Every row is seat-balanced: each seal gets exactly one crate of each tier, so per-row potential is 6 for both players.
  - Lane positions are random, but 14 or more junctions per row let players relocate crates, and 38 to 80 rows average out the deals.
  - Crier statements are public and symmetric.
- **No single decisive reveal:** scoring happens every dawn.

## Why it is strategically deep
- **Plans:**
  - *Convoy:* move your own crates west or east with Crosses. These are certain moves, but they are public, so they tell the opponent which crates you value.
  - *Fog:* use weighs. You know your crate's weight, so you can often predict the outcome when the opponent cannot.
  - *Spoiler:* read the rival's crosses and drag their crates into the Square, or into your stall for +1 while denying them up to 3.
  - *Grey dumping:* pin down Grey crates by elimination and push them toward the rival.
  - *Scouting:* lantern a row far from the gate. This sacrifices a junction now for knowledge that pays off 10 or more nights later.
- **Tensions:**
  - Every helpful Cross leaks identity.
  - Weighs move Heavy crates regardless of seal, so the same weigh can help both players.
  - The last action on the exiting row decides boundary crates (lanes 3|4 and 6|7). Who gets it alternates each night, so earlier nights are spent preparing for, or defusing, that last word.
- **Reading:** a junction is informative only relative to what its placer knew and how the row was arranged at that time. For example, Jade's east-weigh at 6|7 means "my Heavy is west of 7" only if, at that night, lane 6 plausibly held a Jade crate.

## What a player must remember
1. **Slips.**
   - Appear when a row enters.
   - Used for D nights, until that row exits: 13k, 25k or 46k tokens later at loads 1, 2 and 3.
   - Forgetting them means routing that row blind. A careful router nets about 3–4 points per row; blind routing nets about 0.
2. **The ordered junction sequence on each row.**
   - Appears one junction per night, interleaved with all the other rows.
   - Needed to carry slips, clues and lantern results forward to current lanes.
   - Order matters: a weigh followed by a Cross is not the same as a Cross followed by a weigh.
3. **Crier statements.**
   - Each is a snapshot of lanes at one moment.
   - Often irrelevant when it appears. For example, "lanes 2 and 7 same seal" between two unknown crates becomes decisive many nights later, when one of the two is identified.
   - Heavier/lighter statements retroactively settle which earlier weighs swapped.
4. **Lantern results (yours) and lantern locations (the opponent's).**
   - The opponent's lantern on lane 5 of row #19 matters later, when lane 5's crate has moved and Jade then starts escorting it.
5. **Opponent actions in context.**
   - Evidence for which crates are theirs.
   - It only makes sense combined with what they knew at the time and the arrangement at the time.
6. **Opened rows.**
   - When a row opens, the full truth re-interprets every junction Jade placed on it: did they escort, bluff, or protect?
   - This calibrates the opponent model for the rest of the game.

**The position does NOT show:** any identity (even your own crates'), any past junction, crier statement, lantern, or opened crate. Only cumulative scores are visible.

## Why it is hard to summarise
**The best note.** Per row, it lists for each lane a seal guess with probability and a weight set, plus 2–3 flagged coupled pairs (about 70 tokens per row), and a short opponent-style line.
- Load 1: about 1,000 tokens, which fits.
- Load 2: about 1,400 tokens, which is borderline.
- Load 3: about 2,000 tokens, which does not fit. Rows must be dropped or coarsened.

**What the note loses:**
1. **Joint structure.** An unresolved weigh between two unidentified crates couples their positions. Further junctions chain these couplings, so exact per-row hypothesis sets stay at tens to hundreds of entries. A later "lane 5 is heavier than lane 1" collapses a coupling several junctions back. Marginals cannot perform that update correctly.
2. **Re-interpretation.** Identifying one crate (by lantern or deduction) settles which past weighs swapped. That relocates other crates and reveals what the opponent's earlier crosses were aimed at. The note writer could not know in advance which weighs to keep.
3. **Soft evidence.** The opponent's actions need the arrangement as it was then, not as it is now.
4. **Order.** Sequences of crosses and weighs do not commute.

**Memory-aid table.** A printed table of facts (slips, lantern results, crier statements, openings) is nearly useless without the junction sequence, because every fact refers to stale lanes. A table that includes each row's junction sequence is simply the log. A printed table of exact current marginals per row would recover most of the per-row value at load 1; honestly, perhaps 60–70% of it. The rest is joint correlation and opponent modelling. The advantage of full history over such a table grows with load.

## Seat balance
- The two sides mirror each other: west vs east, Amber vs Jade.
- The first porter alternates each night, and E is even. Over any two nights, both players place equally often.
- The last word on the exiting row alternates by night, so each player has it on exactly half the rows.
- The starting rows are dealt symmetrically. A tie goes to Jade (½ point), because Amber has the last word on night 1's exit. Tune the komi with self-play, for example to ½ or 1½.

## Why simple play loses
- **Greedy (immediate points):** only the exiting row can score immediately, so this player is indifferent on all other rows and wastes about 90% of its actions. It also crosses its own crates openly on the last action, which reveals its identities and invites spoiling on later rows.
- **First legal move:** always "Cross 1|2", which accomplishes nothing.
- **Random:** scrambles its own crates and helps the rival as often as itself.
- **Search players:** search with deep determinization wins on routing, deception and timing. With 1,000 simulations a player can resolve weigh outcomes and last-word fights that 10 simulations cannot.

## Closest existing games and how this differs
- **Shell games / Barker's Quarry:** a secret swap-or-feint by the mover. Here every move is public and nobody chooses an outcome secretly. Uncertainty comes from hidden weights deciding public comparators, which is a true sorting network.
- **Amidakuji (ghost leg):** a fixed lottery ladder. Here the ladder is built during play by adversaries, includes weight-dependent rungs, and is interleaved with scoring.
- **Mr. Jack / Stratego:** a few persistent pieces with hidden identities on a board. Here there are 126–252 identical tokens in a pipeline with delayed reveals.
- **Wreck Almanac:** static deduction of a permutation from pairwise comparisons. Here the items move, the comparisons are themselves moves, and scoring is zone control.
- **Forced reveal:** none. Lanterns are optional peeks, and reveals happen automatically at dawn.

## Determinization sampler
Rows are independent given the public log. For one player, each row k on the street is handled as follows:
1. **Initial set.** Initialise the hypothesis set H_k as every deal consistent with your slips. That is 8 weight-to-seal assignments × 720 placements of the 6 other crates = 5,760 hypotheses, stored as a numpy int8 array.
2. **Incremental update.** For each event on row k, in order:
   - Apply each junction to all rows of the array (vectorised swap or comparison).
   - Filter by each crier statement and each of your own lantern results.
   - Ignore opponent lanterns (their results are not observed).
3. **Sampling.** Pick one uniform element of each H_k independently, and draw rows still in stock from the prior. All likelihoods (crier lane picks and observed actions) are independent of the hidden state, so this is exact uniform sampling over the information set; as usual, it ignores the opponent's policy.

**Cost.** H_k shrinks quickly. The whole game costs O(E·D·5,760) vectorised operations, which takes milliseconds per event. Each sample costs O(D).

**Forgetful sampler.** All chance is explicit and replayable:
- band assignments: ≤6 outcomes;
- lane deals: ≤9 outcomes;
- crier picks: ≤9 outcomes.

To handle forgetting, rebuild H_k from the remembered events, redraw forgotten crier picks and opponent junctions uniformly, and apply them. If H_k becomes empty, drop the oldest conflicting remembered clue and redraw.

## Size estimate
- **Decisions:** about 113 / 476 / 1,050 / 2,010 at loads 0–3.
- **Branching:** 25 options on action decisions, 9 on lantern lane decisions.
- **Distinct action ids:** 34 (24 junctions + Lantern + 9 lanes).
- **Chance nodes:** ≤9 outcomes each.
- **Events:** about 3.2 lines and 65 tokens per decision.
- **Random load-1 playout:** about 2,600 cheap nodes (≈1,760 crier picks + ≈340 deal steps + ≈480 decisions), about 20 ms in Python with a flat-array state.

## Risks
1. **Clue-rate calibration.**
   - Too much crier information: rows collapse to near-certainty and a marginal note suffices.
   - Too little: weighs diffuse belief to uniform and old slips stop mattering.
   - Tuning knobs: crier lines per action (2→1), and limiting Crosses per row.
2. **Weak gap at load 1.**
   - Rows are independent, so per-row notes compress well.
   - The 13k-token delay is only moderately longer than the 8k window.
   - The full-history vs note gap at load 1 may be modest; loads 2–3 carry the claim.
3. **Last-word and tug-of-war dynamics.**
   - Boundary Crosses on the exiting row could dominate and turn earlier nights into mechanical cross/uncross play.
   - Lanterns could also be undervalued.
   - Self-play should check the win rate of a "last-word-only" heuristic.

## Mechanics tags
identity tracking · partially observed sorting network · hidden-weight comparators · pipeline delay · deduction from public rumours · zone scoring · deceptive movement · optional peeks · seat-alternating porter duty
