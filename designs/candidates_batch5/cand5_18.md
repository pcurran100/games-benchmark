# Tallyrot

## Pitch
Two clerks in a rope-makers' loft lay tally sticks across a wrap-around lattice of beams. Each stick cuts five notches whose depths only their cutter knows. A Reckoner later reads old time-slices of the lattice along lines, and rot eats whole old slices that a player picks from two chance offers. Whoever holds the deeper notches in more cells at the end wins. Every old slice keeps mattering until it rots: where it lay, how deep your cuts were, and what the Reckoner once read about it.

## Components
- **Loft:** a torus of 8 beams (A–H) × P posts.
- **Lines:**
  - *beams*: the rows;
  - *posts*: the columns;
  - *rises*: cells with (post − beam) mod P constant;
  - *falls*: cells with (post + beam) mod P constant.
- **Six grains**, each read along one line family: ash and beech by beam, oak and pine by post, elm by rise, yew by fall.
- **Sticks:** each has a direction (east, south, south-east, south-west) and five notches. Each notch has a grain and a depth from 1 to 4.
- **Ladders:** one ladder per player, standing at a post.

## Rules
**Setup.** P1's ladder starts at post 1 and P2's at post 1+P/2. P2 receives a komi of 0.5 cells. There are T terms; P and T are set by load.

**Term t (t = 1…T).** P1 is the first player in odd terms and P2 in even terms.

1. **Deal (chance, private).** Each player receives four sticks in a fixed order. Each stick's direction, and each notch's grain and depth, is uniform and independent. You see your own four sticks; your rival's sticks are hidden.
2. **Rot (only when t ≥ 4).**
   - Chance draws two distinct unrotted *units*. A unit is a pair (term u ≤ t−3, grain).
   - The term's first player picks one of the two.
   - Every notch of that term and grain, from both players, is removed from the loft.
   - Log line: `T31 rot offer: T9 elm or T22 oak; Rival rots T22 oak.`
3. **Lay.** Players alternate, first player first, each laying their sticks in dealt order (8 lays per term).
   - **Choosing a start cell:** pick any cell whose post is within 1 of your ladder (24 options).
   - **Placement:** the five notches fill the start cell and the next four cells in the stick's direction, wrapping around the torus. A south-east stick lies along a rise line; a south-west stick lies along a fall line.
   - **Ladder:** your ladder moves to the post of the stick's last notch.
   - **Public log:** term, lay number, start cell, direction, and each notch's grain and cell, e.g. `T31.3 Rival lays east from B2: oak B2, oak B3, ash B4, elm B5, yew B6.`
   - **Private log:** the layer's own copy of the line also shows depths, e.g. `T31.2 You lay south from C7: ash 2 C7, oak 4 D7, …`
4. **Reckoning (chance).** After every lay, the Reckoner makes three readings.
   - A *group* is (term u, grain g, one line of g's family).
   - Each reading first picks a term u ≤ t−2, uniformly among terms that still contain a readable group. It then picks uniformly a readable group within that term.
   - A group is readable if it holds at least one surviving notch and has never been read.
   - The reading reports the total depth of all surviving notches in the group, from both players: `Reckoner: T12 ash on beam D sums 9.`
   - If no readable group exists, no reading is made.
   - Each group is read at most once.

**End.** After term T, all surviving notches are revealed. Each cell goes to the player whose surviving notches there have the larger total depth; a tie gives the cell to nobody. Most cells plus komi wins, so there are no draws.

**Position shown.**
- Shown: term, lay number, whose turn, both ladders, your own unlaid sticks this term, komi, T and P.
- Not shown: anything inside the loft — no notch locations, owners, grains, depths or terms. Also not shown: which units have rotted, any reading, and any running count or score.

**Bound.** The game ends after exactly 8T lays and T−3 rot choices.

## Load parameter

| load | P | T | decisions (8T + T−3) | history at last decision |
|---|---|---|---|---|
| 0 | 8 | 12 | 105 | ~6.9k tokens |
| 1 | 10 | 56 | 501 | ~32k |
| 2 | 14 | 112 | 1,005 | ~64k |
| 3 | 20 | 224 | 2,013 | ~129k |

**Tokens per term,** counted for a real tokenizer (coordinates and term ids cost 2–4 tokens each):
- own lay line ≈ 37 tokens; rival lay line ≈ 30; average ≈ 33.5; 8 lays → 268;
- 24 readings × ≈12 → 288;
- rot line ≈ 20;
- total ≈ 576 per term over 9 decisions, i.e. **64 tokens per decision**.

Load 1 then gives 56 × 576 ≈ 32.2k tokens. Every line names cells, grains, depths or sums; there are no headers or filler lines.

**What load scales.** More terms on the same rules, and a wider loft (more posts, so more rise and fall lines). The live units that may be offered for rot are about 200 at load 1, 400 at load 2 and 800 at load 3. Reading delays and rot delays stretch accordingly.

## Hidden information and chance
- **Your private information:** the depths of all your own notches (logged once, at laying) and your unlaid sticks.
- **Your rival's private information:** the mirror of yours.
- **What chance decides:**
  - deals, which are symmetric in expectation;
  - which old groups get read;
  - which pairs of old units are offered for rot.

  So chance mostly decides *what becomes known* and *what is put at risk*. Players decide where depth goes and which offered unit dies.
- **How the rival's depths become known:** only through readings, which are combined two-player sums, and the final reveal.

## Why it is strategically deep
- **Hostage exposure.** A cell lead resting on one unit (term, grain) can be wiped when that unit is offered to your rival. Spreading your contested cells across many terms and grains is insurance that costs depth now. Building leads that depend on the *rival's* units sets up favourable rot offers.
- **Stick geometry.** Five notches arrive in a fixed sequence. Choosing the start cell aligns your deep notches with contested cells and dumps the 1s into cells already settled. Every option is a compromise.
- **Ladder tempo.** East, south-east and south-west sticks carry your ladder 4 posts; south sticks leave it in place. A lay that scores well now can strand you far from the cells you need next term.
- **Rot choice.** You compare two old units cell by cell — your depths, the rival's read-bounded depths — and remove the one that swings more contested cells your way. Sometimes the better choice is to leave a unit alive because it remains a threat to the rival in future offers.
- **Public readings.** Both players learn from every reading. Racing to exploit a freshly read near-tie matters, because the rival can reinforce that cell on their next lay.
- **Viable plans:**
  - Fortress: a compact, grain-diverse region near your ladder.
  - Raider: chase the rival's thin, read-exposed leads.
  - Hostage-builder: overlap the rival's single-unit leads so that rot offers favour you.

## What a player must remember

| Fact | Appears | Used | Cost if forgotten |
|---|---|---|---|
| Own depths, cells, term and grain of every notch | Once, in your lay line | Every rot offer naming that unit; every reading of its groups; endgame placement. Typically 10–50 terms later (5k–28k tokens) | You no longer know your own cell totals. Placing depth blindly wastes about a third of it. |
| Rival notch cells, grains and terms | Once, in their lay line | Same uses as above | A reading or rot cannot be mapped to cells. |
| Reading sums | Once | Bound rival depths in the read group, forever. Readings land on uniformly drawn old terms, often 20+ terms after laying | Rival cell totals revert to the prior (±3–4 per contested cell). |
| Rot history: which units are gone | Once | Every later evaluation: which notches still count, which units can still be offered | Phantom notches, wrong totals. |
| Term and order of every notch | Implicit in lay lines | Rot and readings select by term | Cannot attribute a rot to cells. |

- **Not shown by the position:** everything in the loft (see Rules).
- **Re-observation is capped.** A rival depth is constrained by at most one reading of its group and is otherwise unseen until the final reveal. Own depths, notch locations and rots are never shown again.

## Late-reference mechanism
Two mechanisms refer back to arbitrary old events:

- **Readings.** A reading draws a uniformly random old term and an unread group in it. To use `T12 ash on beam D sums 9` you need T12's ash notches on beam D: which cells, whose they were, and your own depths there. Those facts were logged about 30 terms earlier.
- **Rot offers.** An offer draws two uniformly random live units, and the choice requires each unit's full cell-by-cell composition.

When a notch is laid, every live unit is equally likely to be the next one read or offered. So a note-writer cannot know which raw details to keep. At load 1 about 24 readings and 1 offer per term hit an essentially uniform sample of the roughly 200 live units.

## Sufficient statistic and the 1,000-token note
**Minimal decision-sufficient summary.** For every live unit, the summary needs:
- own notches as cell plus depth;
- rival notches as cells only;
- sums of the unit's groups that have already been read.

A unit averages about 6.7 notches over about 5 cells and 5 groups, roughly half of them read, which costs about 25 tokens. With about 200 live units that is **≈5,000 tokens at load 1**, about 10k at load 2 and about 20k at load 3.

**Why a current-state table is not enough.** The natural current-state table is per-cell own total plus rival posterior, about 450 tokens. It is not sufficient:
- a rot subtracts one unit's slice from about 5 cells;
- a reading constrains rival notches laid at different times across a whole line;
- both need the per-unit decomposition, which a per-cell total has thrown away.

The rival posterior is a product over group-sum constraints, each spanning several cells. A reading arriving later re-interprets notches laid long before.

**Best 1,000-token note** (the summariser sees only the note plus new events): per-cell own totals and rival mean/variance (≈450 tokens), plus full detail for about 20 units that underpin currently contested cells (≈550 tokens). It must drop about 180 units. What that costs:
- **Rot offers:** both offered units are documented only about 1% of the time, so the rot choice is near-blind.
- **Rot drift:** each undocumented rot subtracts unknown amounts from about 5 cells. After about 25 such rots in the second half, per-cell error reaches about ±4 depth, which is the margin of most contested cells.
- **Wasted readings:** about 90% of readings land on undocumented groups and are lost, so the rival's totals stay near the prior.

The expected result is a 65–75% loss rate for the note player against full memory.

**Honest comparison with a printed memory-aid table.** A printed table that lists every live unit with these fields *is* the sufficient statistic. It is an append-and-delete ledger, but at about 5k tokens it is five times the note budget. A per-cell table of about 450 tokens captures little of what decides the late rots.

## Memory value under a uniform opponent model
None of the memory value comes from inferring anything from the rival's choices. It is carried by hard facts:
- your own depths, which are private and appear only in the history;
- the rival's public notch locations and grains;
- the Reckoner's exact sums;
- the logged rot outcomes.

Rival depths are dealt by chance, so the uniform-policy prior over them *is* the correct prior; readings then condition it exactly. No concealment choice exists: depths are hidden by rule, so there is no honest strategy that makes this evidence irrelevant.

## Seat balance
- The first player alternates every term, and T is even.
- The term's first player makes the rot choice and lays first; the second player lays last in the term.
- In the final term P2 chooses the last rot and P1 lays last.
- Komi 0.5 to P2 breaks cell ties. If self-play deviates from 40–60%, tune it within {0.5, 1.5, 2.5}.
- Ladders start half a loft apart, so neither player is closer to any region.

## Why simple play loses
- **Greedy** (maximise the estimated cells led after this lay):
  - It piles depth onto cells it can flip right now, using whatever single unit it happens to lay. That creates hostage leads which the rival strips at the next favourable offer.
  - It ignores ladder landing, so it later lacks reach.
  - Its 1s land wherever the stick points.
- **Random** scatters depth with no alignment, and its rot choices are coin flips.
- **First-legal** always starts at beam A, post ladder−1, which stacks notches on a few cells and drifts predictably.

Deep search weighs hostage exposure, future reach and exploitation of readings. Small edges per lay compound over 448 lays.

## Closest existing games and how this differs
**Published games.**
- *El Grande* (area majority with a hidden Castillo). Tallyrot shares cell majority with hidden strength. But strength comes from chance-dealt depths laid in fixed geometric sticks, and it is revealed only by line-aggregate readings of time-slices. There is no hidden bidding tower.
- *Kakuro / Nonograms / discrete-tomography puzzles* use line sums. Here the grid is written live by two adversaries, sliced by term and grain, and partially deleted.

**Benchmark games.**
- **Umbra Vintage:** surveys a *fixed* hidden grid. Tallyrot's grid is written by both players over time, and readings are time-sliced per (term, grain, line). Deleting whole time-slices is the central choice.
- **Turning Point:** face-down bids on grounds. Tallyrot has no bids; values are dealt by chance, not chosen.
- **Tell Season, Belated Salon:** layered epochs. Those score a single named epoch or a Seal claim. Tallyrot deletes slices and reads them as line aggregates.
- **Leat Assize, Millrace Writs:** gauge or sum reports on flows. Tallyrot has no flows and no noise slips.
- **Firn Line, Gaffer's Frontier:** different cores — edge claiming and tile majority.
- Not a forced-reveal game: no player ever chooses to reveal anything.

## Determinization sampler
**Full view.** Each notch belongs to exactly one group (term, grain, line of the grain's family), so groups are disjoint and the posterior factorises.

1. For each read, unrotted group, compute the rival's residual sum s = S − (your depths in the group), with k rival notches in the group.
2. Sample the k depths exactly and sequentially from a precomputed composition table N[k][s] (depths 1–4).
3. Sample unread groups i.i.d. uniform.
4. Sample the rival's unlaid sticks this term, and all future chance, from the prior.

Cost: about 900 live rival notches, giving about 1–2 ms in Python.

**Subset view** (present only, last 8k tokens, or a note):
1. Sample forgotten lays per player with a forward-filter/backward-sample pass over ladder post (P states, uniform start choice). The pass is anchored on retained lays and the current ladders, at O(lays × 24) per sample after a cached filter.
2. Sample forgotten deals, own depths, and forgotten rots from their priors. For rots, both candidates are uniform and the choice is uniform.
3. Apply retained readings by the same group DP. If a retained reading is infeasible under the sampled locations, resample that term's forgotten lays up to 5 times, then drop the constraint.

Cost: ≤15 ms per sample at load 1.

## Size estimate
- **Decisions:** 105, 501, 1,005 and 2,013 at loads 0–3.
- **Branching:** 24 for a lay, 2 for a rot choice.
- **Action ids:** 26 in total (start beam × post offset −1/0/+1, plus two rot picks).
- **Events per decision:** about 4 lines (1 lay + 3 readings; 1 rot line per term).
- **Chance nodes:**
  - one node per notch (grain × depth = 24 outcomes) and one per stick direction;
  - readings use decade → term → grain → line nodes, each with ≤30 outcomes;
  - about 150 chance nodes per term.
- **Random playout at load 1:** about 8.5k chance steps plus 501 decisions, with array bookkeeping of groups — roughly 20–30 ms.

## Risks
1. **Density dilutes individual facts.** At load 1 there are about 12 notches per player per cell, so strong players might steer by coarse regional totals and the note player loses less than projected. Fixes, if tests fail:
   - widen depths to 0–5;
   - use 4-notch sticks;
   - offer three units per rot.
2. **Chance swing.** Two-option rots and the final reveal of unread groups (about 7% of groups) add luck, which may compress the 1000-vs-10-simulation gap. Fix: three offers, or rot selection weighted toward units that are still live in contested cells.
3. **Budget edges.** Real token counts and playout time sit near their limits. Reading frequency (2–3 per lay) is the tuning knob for both.

## Mechanics tags
Discrete tomography; two-writer hidden grid; time-sliced line readouts; late-reference deletion (rot offers); area majority; spatial tempo (ladder reach); chance-dealt hidden values; exact factorised posterior.
