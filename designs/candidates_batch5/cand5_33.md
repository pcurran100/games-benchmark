# Provine

## Pitch (2 sentences)
Two winegrowing families share one terraced hillside for three generations. They build walls that the rival can climb on, plant hidden cuttings, and propagate old vines by layering, while weighing slow plans (high terraces, deep cellars, single-variety estates) against grapes sold at harvest prices set by both families' combined yields.

## Components
- Hillside of 15 plots: slopes 1–5, each with tiers L (low), M (mid) and H (high). Plots are named like "3M".
- Wall markers in two colours, and vine markers (face-down, coloured by owner).
- Cutting deck of 32 cards: 8 each of Amber, Briar, Cinder and Dusk.
- Score track, a cellar-capacity track for each player, and barrel counters.

## Rules
**Setup.** L plots are open ground. M and H plots must be walled before anyone plants on them. Shuffle the deck and deal each player 3 private cuttings. North starts at 0 points and South at 2. North moves first.

**Structure.** The game has three generations. In each generation the players alternate turns until each has taken 7, and then a Harvest happens. Generations 2 and 3 are started by the player with the lower score. On a tie, the player who moved second in the previous generation starts.

**Actions.** On your turn, choose one:
- **Wall:** wall an unwalled M or H plot. An H plot needs the M plot on its slope to be walled already, by either player. You own the wall.
- **Plant:** place a cutting from your hand face-down on a plot that is L or walled by you. The plot must be empty or hold your own vine; an old vine is removed and revealed. Then draw a cutting.
- **Layer:** choose one of your vines that has been harvested at least once. Pick an empty, plantable plot adjacent to it (same slope and next tier, or same tier and next slope). Place a new face-down vine of the parent's variety there, taken from the supply rather than the deck. It counts as already harvested once. The parent→child link is public.
- **Dig:** your cellar capacity rises by 2 (maximum 8).
- **Hire out:** score 1 point, then do one of:
  - (a) discard all cuttings of one variety from your hand face-up and draw that many;
  - (b) secretly look at one opponent vine.

If the deck is empty, shuffle the face-up discards to make a new deck. If there are no discards, skip the draw.

**Harvest.** Each vine yields grapes to its owner:
- 1 grape at its first harvest;
- its tier value at its second harvest (L 1, M 2, H 4);
- tier value +1 at every later harvest.

Announce the combined total of each variety. A variety's **price** is 1 + the number of varieties with a strictly larger total. Each player then cellars grapes as barrels, cheapest variety first, while three conditions hold: capacity remains, and the barrel value is greater than the price. Barrel value is 6 at Harvest 1 and 4 at Harvest 2; nothing is cellared at Harvest 3. All other grapes are sold at their price for points. Barrels stay until the end and score their value.

**End.** After Harvest 3, reveal all vines. On each slope, the player with more vines there scores 3. If all of that player's vines on the slope share one variety and there are at least 2 of them (a *clos*), they score 3 more. The highest score wins. Ties go to the player with more barrels, then to South.

**Observations.** These are public: all actions and targets, walls, vine positions, lineage links, harvest totals per variety, sales, barrels, scores and hand sizes. These are private: your hand, your own vines' varieties, and anything you saw while visiting.

## Hidden information and chance
- Each player hides two things: a hand of three cuttings, and the variety of every vine they own. A vine stays hidden until the end of the game unless it is visited or uprooted.
- Information leaks in four ways:
  - Harvest announcements: you know your own yields, so you learn the opponent's exact yield per variety, though not which vine produced it.
  - Lineage links: layered vines share their parent's variety.
  - Face-up discards and deck counting.
  - Visits, which are paid for with a turn.
- Chance appears only in deck draws (a chance node with ≤4 outcomes, weighted by the deck's composition). It decides which varieties you hold. Varieties are symmetric and prices are relative, so chance shapes what you know and can do rather than who wins. Redrawing lets you fix an unwanted hand.

## Why it is strategically deep
- Every vine is a long investment. A vine planted in generation 1 on a high terrace yields 1, then 4, then 5 grapes. The same vine planted in generation 3 yields 1.
- Walls are shared ladders. Walling an M plot gives the rival a cheap route to the H plot above it, so climbing becomes a tempo fight over who commits first.
- Layering turns old vines into a spreading lineage that starts already mature. Early planting therefore pays twice, and lineage geometry decides which terraces you can reach cheaply.
- Prices depend on combined yields, so your variety choice and the rival's hidden choices interact. Concentrating one variety earns clos bonuses but crashes that variety's price.
- Cellars insure cheap grapes against crashes, but only pay off if you have early grapes to fill them.
- Each of these plans needs several turns that score nothing. All of them compete for 21 turns and 15 plots, and each can be disrupted by the rival.

## Competing plans and room for creativity
**Viable plans:**
1. **Climb:** wall M and H on one or two slopes and plant or layer into H. This gives large late yields and slope presence.
2. **Cellar:** plant many low vines early, Dig two or three times, and bank Harvest 1 and 2 grapes at 6 or 4 each. This plan is immune to price wars.
3. **Estate:** build one-variety lineages across two or three slopes by layering, aiming at majorities and clos (up to 6 points per slope).
4. **Market:** diversify into whatever the rival lacks and sell at prices of 3–4. This is flexible and short-term, and Hire-out redraws support it.

The plans combine. A climber's high vines also win slope majorities, and an estate's layered vines fill a cellar.

**Typical open positions:**
- **Generation 1, turn 3.** Three moves are roughly equal:
  - plant 4L, which is cheap and ready for the cellar;
  - wall 2H on top of the rival's 2M, taking a free climb;
  - Dig before Harvest 1.

  Planting into 1L, already crowded, is clearly bad.
- **Generation 2.** Two moves are about equal and serve different plans: layer 3L→3M, or layer 3L→4L to contest slope 4 for clos.
- **Generation 3.** Two moves are about equal: a final layer into H (4 grapes, cheap Briar), or Hire out to visit and decide whether contesting slope 2 is worth 3 or 6 points.

**Where strong players deviate:**
- They deliberately wall an M plot that gifts the rival a climb, because the rival's turns are worth more elsewhere and the wall enables their own layer two turns later.
- They plant the crowded variety on purpose to complete a clos.
- They skip low ground in generation 1 to Dig first when the rival's announced yields point to a coming Amber glut.

## What a strategy book would say
1. **"Take low ground in generation 1. Only those vines get three harvests."**
   - *Wrong when* the rival has just walled an M plot. Claiming the free H wall first denies a 10-grape terrace, and low ground stays available one more turn.
2. **"Never wall a mid terrace you won't plant this generation; it is a gift."**
   - *Wrong in* late generation 2. An H vine the rival could plant there would yield only 1+4, they lack the turns to do it, and your own layering needs that M plot.
3. **"Diversify varieties to stay the minority."**
   - *Wrong when* a clos is within reach on two slopes (+6 points). It is also wrong when your cellar will absorb your cheap grapes while the price crash hurts the rival's main variety, which their Harvest 1 yield revealed.
4. **"Layer rather than plant from generation 2 on."**
   - *Wrong when* layering extends a crowded variety into a price crash, or when a fresh cutting breaks the rival's majority on a slope where their lineage is linked.
5. **"Dig only if you expect at least 2 grapes priced below the barrel value."**
   - *Wrong when* the rival is visibly committing to the market plan. Their diversification pushes all prices toward 3–4, and cellar slots become dead turns.
6. **"Hire out is the weakest action; use it only to dump a bad hand."**
   - *Wrong in* the last turns of generation 3, when a visit decides which of two contested slopes is a clos. The 1 point plus the right information beats a 1-grape plant.
7. **"Contest any slope where the rival leads by one vine."**
   - *Wrong when* deduction from lineages and harvest totals shows their vines there are mixed. The slope is then worth only 3, and a high-terrace layer elsewhere is worth more.

## Seat balance
- North moves first in generation 1. South starts with 2 points; this compensation can be tuned to 1–3 in self-play.
- Generations 2 and 3 are started by the trailing player, which keeps first-move advantage on low ground and walls from compounding.
- The target is 40–60% for each seat.
- The tie-break favours South only after a barrel tie, so it rarely decides games.

## Why simple play loses
- **Greedy one-move lookahead:** Hire out is the only immediate scoring action, so a greedy player hires out every turn. That yields about 21 points against a typical 60–90.
- **Random play:** it scatters walls that gift climbs, digs cellars it never fills, and plants generation-3 vines on high terraces.
- **First legal move:** it walls forever.
- **Shallow heuristics:** a player that values only the next harvest ignores layering, cellars and clos. It plays reasonably for one generation and is overtaken in generations 2 and 3.

## Closest existing games and how this differs
- **Viticulture:** shares the vine and aging theme. Provine has no worker placement and no orders. Its core is a shared spatial hillside where walls are ladders for both players, a layering propagation network, hidden vine varieties, and prices set by rank among combined yields.
- **El Grande and other area-majority games:** Provine's majority is only an end bonus layered on a growth economy. The variety condition for a clos is hidden.
- **Benchmark games:**
  - Gaffer's Frontier scores majority of hidden colour groups on tile placement. Provine has no tile groups; its value comes from age and terrace height.
  - Canker & Comb is about hidden orchard states evolving by rules. Provine has no evolving hidden state.
  - Seedline is about allele deduction. Provine's lineages copy a variety exactly and form public trees.
  - Ferryman's Assay uses trade price impact. Provine's price is a one-shot rank at harvest, with no trading.
  - Crevasse & Splay is about hidden levees and floods.

  None uses shared climbable walls, maturation by age, or propagation by layering.

## Determinization sampler
Hidden from the sampling player:
- the opponent's hand;
- the varieties of opponent vines that have not been revealed;
- the order of the deck.

1. **Group the vines.** Group the opponent's unrevealed vines into lineages; vines connected by layer links share a variety. The yield of every vine at every harvest is public, because tier and age are public.
2. **Enumerate harvested groups.** Do a depth-first search assigning varieties to groups that have been harvested. Process one harvest at a time and prune whenever the opponent's per-variety yield for that harvest is exceeded or cannot be reached. There are typically ≤10 groups and the pruning is heavy, giving a few hundred leaves at most.
3. **Weight the assignments.** Weight each assignment by the multivariate-hypergeometric count of drawing those cuttings from the unseen pool. The unseen pool is 32 cards minus my hand, my planted cuttings, the face-up discards and revealed vines. Layered vines come from the supply, not the deck.
4. **Sample the rest.** Sample one assignment. Then deal the unharvested young vines and the opponent's hand uniformly without replacement from the remaining pool, and shuffle the rest into the deck.

The sampler is exact.

## Size estimate
- **Turns:** 42, a fixed bound.
- **Decisions per turn:** 1 to 3.
  - Plant: type, plot, variety.
  - Layer: type, source, target.
  - Hire: type, option, variety or plot.
- **Decisions per game:** about 95–115, with a hard maximum of 126.
- **Branching factor:** 5 action types; up to 15 plots; up to 3 varieties. The average is about 6.
- **Distinct action ids:** 27 (5 action types, 15 plots, 4 varieties, Redraw/Visit, Done).
- **Playout cost:** about 1 ms in Python, since there are 15 plots and harvests are simple arithmetic.
- **Record length:** about 110 event lines of roughly 12 tokens each, so about 1,400 tokens. Example line: "H1: Amber 4, Briar 2, Cinder 5, Dusk 1; prices A2 B3 C1 D4".

## Risks
- **Cellar dominance.** Six points per Harvest-1 barrel may be too strong. Tune the barrel values (6/4) and the capacity cap.
- **Layering into H may be overpowered.** A single layer into an H plot yields 9 grapes. Options: require the child to start unharvested on H, or charge a turn penalty.
- **Rank pricing could feel like guessing** if hidden varieties dominate. The harvest-total leaks should keep it inferential, but verify that hidden information helps without deciding games.
- **Opening rush.** Contention over low ground could make the first moves forced. Check the share of open positions in generation 1.
- **Visits may be underused.** Hiring out is their only carrier.
- **Ties.** Slope-majority ties and close scores are frequent. Monitor how often tie-breaks decide games.

## Mechanics tags
delayed-payoff investment; shared infrastructure (climbable walls); propagation network (layering); hidden placement; deduction from aggregate yields; rank-based market pricing; area majority with hidden set condition; cellar aging; hand management; deck counting; catch-up turn order.
