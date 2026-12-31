# Muslin Wheel

## Pitch
Two rival dyers share a ring of guild vats. Each vat secretly turns one hue into another, and its recipe changes with the season but repeats every year. A private experiment shows how a wool bolt changes at every vat, but shows a silk bolt only when it comes out of the last vat; rivals see each other's experiments but never the results, so the winner is the dyer who can still reason from what happened many seasons ago.

## Components
- Six hues: Red, Orange, Yellow, Green, Blue, Violet.
- A ring of V named vats and a hook marker. The window is the W vats clockwise from the hook.
- Hidden recipes: one hue permutation for each combination of vat × fabric (wool, silk) × season (Spring, Summer, Autumn, Winter).
- Guild-secret cards (vat, season).
- An order deck. Each order has a fabric, a start hue, a target hue and a value.
- Marks (score), ladle tokens, and an inspection tray.

## Rules
**Setup.** Chance deals every recipe hue by hue. Each recipe is a permutation of the six hues. A year has four seasons, and the game lasts Y years. Each player privately receives two guild-secret cards. Each card shows one vat's wool and silk recipes for one season, as dealt. Each player gets L ladles. Seat 2 receives 0.5 marks (komi). The hook starts at vat 1. Three orders are dealt face up. An order shows:
- a fabric,
- a start hue,
- a target hue different from the start hue,
- a value (wool 1–3, silk 3–5).

**Turns.** Players alternate turns. Seat 1 opens the first season, and the opening player alternates each season. On your turn, choose exactly one action:

1. **Steep(h)** (6 options). Pay 1 mark. A wool bolt and a silk bolt, both of hue h, pass through the window vats in clockwise order, using the current season's recipes.
   - You privately see the wool bolt's hue after each vat.
   - You privately see the silk bolt's hue only after the last vat. Silk is steeped inside a sealed muslin bag.
   - The public sees h, the window and the turn.
2. **Deliver(k)** (one option per order on the table). You claim that a bolt of order k's fabric and start hue, passed through the window now, comes out in the order's target hue. The order goes into the inspection tray, sealed, with the window and turn recorded. Chance deals a replacement order face up.
3. **Blend** (only if you have a ladle; costs one ladle). Two further decisions: choose a target vat X in the window, then a source vat Y (Y ≠ X) in the window. For the current season only, both of X's recipes become "X then Y", meaning new X(h) = Y(old X(h)). Blends are public and permanent. Each later year's copy of this season uses the blended recipe.
4. **Pass.**

After every action, the hook moves one vat clockwise.

**Season end.** A season ends after 4V turns. V is odd, so each player has every window exactly twice. Then:
- Every sealed delivery is checked against the recipes as they were at its delivery turn. A correct delivery scores +value; a wrong one scores −2. Each result is announced publicly, together with the order, the window and the delivery turn.
- Unclaimed orders are discarded, and three new orders are dealt.

**Observations.** Every action, deal of a public card, inspection and blend appears as one log line in both players' logs, with a year/season/turn stamp. Steep results appear only in the steeper's log, one line per wool vat plus one silk line. The private guild-secret deal appears only in its owner's log.

**Position shown.** The position shows:
- year, season and turn;
- the ring order of the vats, the hook and the window;
- the three orders on the table;
- marks and remaining ladles;
- the number of sealed deliveries in the tray for each player;
- your own guild-secret cards.

**End.** The game ends after 4Y seasons. The player with more marks wins. The half-mark komi prevents draws.

## Load parameter

| load | V | W | Y (years) | L | Turns (4V·4Y) | Decisions (≈1.03/turn) |
|---|---|---|---|---|---|---|
| 0 | 7 | 4 | 1 | 1 | 112 | ~115 |
| 1 | 9 | 7 | 3 | 3 | 432 | ~445 |
| 2 | 11 | 7 | 5 | 5 | 880 | ~905 |
| 3 | 13 | 8 | 9 | 9 | 1,872 | ~1,930 |

Higher loads add more vats, more recurring years on the same hidden world, more blends, and longer gaps between recurrences. The hidden world grows from 432 to 624 recipe cells, and the number of years that reuse it grows from 3 to 9.

**Token estimate.** Each stamped line is about 18 tokens. A public steep line naming the window is about 28 tokens, a delivery line plus its replacement order about 50, a pass about 10, a blend about 26, and an inspection line about 28. Assumed action mix: 30% steep, 40% deliver, 25% pass, 5% blend.

Load 1:
- Own steep: 28 + 7·18 + 18 = 172 tokens.
- Own turn: 0.3·172 + 0.4·50 + 0.25·10 + 0.05·26 ≈ 75 tokens.
- Opponent turn: 0.3·28 + 20 + 2.5 + 1.3 ≈ 32 tokens.
- Season end: about 14 inspections × 28 plus order lines ≈ 470 tokens per 36 turns ≈ 13 tokens/turn.
- Average ≈ (75 + 32)/2 + 13 ≈ 67 tokens/turn, or about 65 tokens per decision.
- Total: 432 × 67 ≈ **29–32k tokens**.

Load 2: 880 × 67 ≈ **59–64k tokens**. Load 3 (W = 8, own steep 190 tokens): about 71 tokens/turn × 1,872 ≈ **133k tokens**.

## Hidden information and chance
- **Chance decides:** all 8V recipes, each player's two secrets, and the orders.
- **Each player's private information:** their steep results and their secrets.
- **Public information:** every action, including blends. There are no hidden opponent choices.
- Chance shapes knowledge, not results. A delivery's correctness is fully determined by recipes a player can learn. Order luck averages out over 100+ order deals per game.
- Steeps are the only optional reveal. There is no forced reveal.

## Why it is strategically deep
- **Tempo vs knowledge.** A steep costs a mark and a turn that could have been a delivery. Year-1 knowledge pays off in every later year, so heavy early investment competes with immediate scoring.
- **Choosing what to test.** You choose only the start hue h. Which cell of each later vat you observe depends on the upstream recipes. Strong players use known upstream cells to aim at unknown downstream ones, and choose h so the silk result splits their current hypotheses.
- **Racing and risk.** Each order is fillable only at windows whose composite recipe maps it correctly. Should you deliver now at 70% confidence, or let the opponent's next window take the order?
- **Blends as plans.** A blend can turn your next window into a match for a high-value order. It can also wreck a recipe the opponent relies on, while you keep exact knowledge if you knew both vats. Blending is useful only when you know both vats.
- **Reading the opponent.**
  - Once you learn the vats involved in an opponent's past steeps, you can compute exactly what they saw. This tells you which future windows they can exploit.
  - A confident delivery through a window they never steeped suggests they hold a guild secret there.
  - A pass while a fillable order sat at a window they had studied is negative evidence about that window.
  - A deliberately wrong delivery is a costly bluff. It plants a false composite until the season's inspection exposes it.

## What a player must remember

| Fact | Appears | Used | Cost of forgetting |
|---|---|---|---|
| Wool cells from your steeps (vat, season, epoch) | Year 1 | The same season in every later year: 3 seasons (~108–156 turns, 7–14k tokens) to 8 years later | Re-steeping (1 mark + a turn each) or −2 per wrong delivery |
| Silk final hues: one constraint over the composite of W vats | Any steep | Decodable only after other cells of those vats become known (secrets, wool, inspections), often years later | Silk orders are the most valuable; without these constraints, silk delivery is blind |
| Inspection results, including the opponent's (window, start, target, turn, accepted/rejected) | Season end | Later years' copies of that season; combined with partial knowledge | Lost joint constraints; rejections are the only negative evidence |
| Blends (season, target, source, turn) and their order relative to steeps | Once | Every later instance of that season; facts recorded before a blend must be passed through the blend | Applying stale recipes produces wrong deliveries |
| Opponent steeps (h, window, turn) | Each opponent steep | Recomputed once those vats are known; predicts races and blend targets | Mistimed races and wasted blends |
| Opponent passes and deliveries in their situation | Throughout | Soft evidence about their secrets and beliefs | Weaker reads; copying a bluff |

**The position does NOT show:** any steep result (yours or the opponent's), past steeps, past orders or deliveries, inspection outcomes (apart from aggregate marks), blend history, or which recipes are blended. Your guild-secret cards show the recipes as dealt, which may be stale after blends.

## Why it is hard to summarise
**Best possible note (≤1,500 tokens).** The best note would hold:
- every fully or partly deduced wool recipe, about 8 tokens per recipe, roughly 500–800 tokens;
- the silk recipes already solved;
- a few dozen unresolved silk or inspection constraints;
- a one-line profile of the opponent's knowledge.

**What it loses:**
1. **Silk constraints.** Each spans 7–8 vats at a specific epoch. At load 1 a player gathers about 70 of their own plus about 60 from inspections, roughly 20 tokens each. When one appears, its relevance is unknown: it becomes decisive only when four or five of its vats get pinned, perhaps two years later. The note writer must guess which ones to keep, or try to keep a posterior that does not factorise.
2. **Blend composition with partial knowledge.** Partial knowledge needs symbolic links such as "Ash-Spring(Y) = Brine-Spring(Green)", and these grow with every blend.
3. **The opponent model.** It needs about 150 steeps with their epochs. It is irreducible because their value is computable only after the vats involved are learned.
4. **Order effects.** A fact may come before or after a blend, and a delivery may come before or after its inspection.

**Memory-aid table.** If we printed a table of remembered facts in the position (known wool and silk cells by season), it would capture item (a) almost completely. Honestly, wool knowledge is note-friendly, and at load 1 a careful note may keep about 70% of the full-history edge. The note's loss comes from silk, blends and the opponent, and it grows with load as the number of constraints and years exceeds the budget.

**Recency player (last 8k tokens).** This player never sees the previous instance of the current season, so they start every season nearly blind and must pay marks again.

## Seat balance
- The opening player alternates each season, and the number of seasons is even.
- V is odd, so each player gets every window exactly twice per season.
- After a delivery, the replacement order is first visible to the *other* player. This works the same way for both seats.
- Inspection timing is the same for both seats.
- The last turn of the game falls to seat 1; the half-mark komi offsets it and breaks ties. If self-play shows seat 1 winning more than 55%, raise the komi to 1.5. That would be one wool order's swing.

## Why simple play loses
- **Greedy one-move lookahead.** It never pays a mark to steep. A blind delivery has negative expected value (silk: ⅙·4 − ⅚·2 = −1), so it mostly passes and scores only from its secrets.
- **Random play.** It pays roughly 0.3 marks per turn on aimless steeps and loses about 1.3 marks per blind delivery.
- **First legal move.** It plays Steep(Red) every turn: −1 per turn and never scores.
- **Deep search wins because it:** directs steeps to split hypotheses, times deliveries before the opponent's window comes round, and uses blends to create matching windows.

## Closest existing games and how this differs
- **Alchemists.** Its hidden table is ingredient pairs → result, and players publish theories.
  - Muslin Wheel's rule is a composition of permutations along a moving window.
  - Silk results are composite-only.
  - The rule repeats seasonally and is changed by public blends.
  - Scoring comes from racing for orders with delayed inspection, not from publishing theories.
- **Eleusis / Zendo / Turing Machine.** These are about inducing a single rule, with feedback the players share.
  - Here the feedback is private and asymmetric.
  - Each player can see the opponent's experiments but not their results.
  - Inference is two-sided, and the rule is reshaped mid-game.
- **Mastermind.** There is no single code and no peg feedback; observations come from a chain or a composite over a hidden structure that changes.

## Determinization sampler
**Hidden variables:** the 8V initial recipes and the opponent's two secrets. Every action is public, so only chance outcomes need sampling.

**Constraints.** Replay the public blends to express each current recipe as a word (a product) over the initial permutations, separately for each (fabric, season) slice. Then:
- own wool lines become cell constraints;
- own silk lines and accepted inspections become composite equalities;
- rejected inspections become composite inequalities;
- own secrets become fixed initial recipes.

**Procedure.** The eight slices are independent.
1. Initialise each slice by sampling vat by vat with forward checking.
2. Run Gibbs sampling. For each initial permutation, test all 720 candidates (vectorised table) against every constraint that mentions it, with the other permutations held fixed, and sample uniformly from the survivors.
3. Slices with only cell constraints are exact after one sweep. Silk slices get 3–5 sweeps, with a persistent chain carried between moves.
4. Opponent secrets are drawn uniformly. They are knowledge, not constraints on the world.

**Cost:** about 20–40 ms for a fresh sample (NumPy), and about 5 ms for a warm update.

**Forgetful sampler compatibility.** Forgotten lines simply remove constraints. Chance is dealt in a fixed order, so every sampled world maps directly to a replayable sequence of chance outcomes.

## Size estimate
- **Decisions:** about 115 / 445 / 905 / 1,930 at loads 0–3.
- **Branching:** at most 11 at the main decision; ≤8 and ≤7 for the two blend sub-decisions.
- **Action ids:** about 25 player-action ids. Chance outcomes (hues, vats, seasons, values, fabrics) reuse ids. Every chance node has at most 13 outcomes.
- **Events per decision:** about 3.5 log lines on average.
- **Playout cost:** a load-1 random playout is about 445 decisions plus about 500 chance nodes, each an O(W) table lookup, so roughly 15–25 ms in Python.

## Risks
1. **Silk inference may be too hard for search players.** Play could then collapse to wool, which is note-friendly. Mitigations: silk is worth more, and secrets reveal silk directly. If needed, show silk's hue at the midpoint of the window.
2. **Steep rates may fall in later years.** The log would get shorter than estimated, and fewer facts would be decisive late. If measured lengths fall short, add a season or lengthen W.
3. **Gibbs mixing may degrade.** Many blends and inequalities could slow or bias silk slices. Fallback: importance-weighted restarts.

## Mechanics tags
hidden-rule discovery; permutation composition; private experiments with public inputs; moving window; seasonal recurrence; public deterministic rule mutation; delayed inspection; order racing; opponent-knowledge modelling; komi
