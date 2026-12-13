# Rungs & Wires

## Pitch (2 sentences)
Two pickers share a row of seven fruit trees whose ripeness is secret. Each knows a few trees' ripeness from a private survey and can buy more by telegraph. Every fruit picked announces its tree's ripeness to both players, and every rung climbed is a time cost on a shared clock, so the game is a race between using what you know and giving it away.

## Components
- 7 trees in a row, positions 1-7. Each tree holds one fruit at each height 1, 2, 3 and 4.
- 8 face-down ripeness tiles valued 0,1,1,2,2,3,3,4. One goes on each tree and the eighth is discarded unseen.
- 2 ladders, one per player. A ladder is either at the shed (position 4, height 0) or on one tree at a height of 1-4.
- A time track running from 0 to 24 with one marker per player, plus score counters.

## Rules
**Setup.** Shuffle the tiles and place one face-down on each tree. The eighth tile is discarded face-down. Each player privately looks at the tiles of 3 trees. The two survey sets are random and disjoint, so exactly one tree is unsurveyed. Both ladders start at the shed and both time markers start at 0. A coin picks the start player (S). The other player (N) receives 2 points of komi.

**Turn order (time track).** The player whose time marker is lower acts next. If the markers are equal, the player who did not take the most recent action acts. A player whose marker has reached 24 is finished. The game ends when both players are finished.

**Actions** (cost in time units; an action is legal only if the cost fits within 24):
- **Move(t)**, cost max(1, |current position - t|): put your ladder on tree t, which must differ from the tree it is on now, at height 1. Both players' ladders may stand on the same tree.
- **Climb**, cost 1: raise your height by 1 (maximum 4).
- **Descend**, cost 1: lower your height by 1 (minimum 1).
- **Pick**, cost 1: take the fruit at your current height on your tree, if that fruit is still there. You score ripeness × height. If the tree's tile is face-down, flip it face-up for both players.
- **Telegraph(t)**, cost 2: privately look at the tile of tree t. The tile must be face-down and not yet known to you. Your opponent sees that you telegraphed but not which tree.
- **Wait**, cost 1: do nothing.

Each fruit can be picked only once, by whichever player picks it first. Ladders never block each other.

**Information.** Everything is public except three things: the face-down tiles, each player's survey set, and the targets of each player's telegraphs. All moves, heights, picks, points and face-up tiles are public.

**Scoring and end.** Every action costs at least 1 time unit, so each player takes at most 24 actions and the game has at most 48 decisions. When both players are finished, the higher score wins. Komi counts toward N's score, and the discarded tile is never used. Equal scores are a draw. Scores are public throughout, so nothing is revealed at the end.

## Hidden information and chance
- **Hidden from both:** the tiles on unrevealed, unsurveyed trees, and the discarded tile.
- **Hidden from the opponent:** your own survey of 3 trees and every tile you have learned by telegraph.

Chance decides only the tile layout and who surveys which trees. After setup there is no randomness. Knowledge then grows through play: every first pick on a tree reveals its ripeness publicly, and telegraphs buy private knowledge with tempo.

Knowing where the 4-tree is does not win by itself. To collect its 40 points you must either:
- climb bottom-up, which is cheap but announces its value on the first pick, or
- climb straight to the top, which keeps the value hidden for longer but costs extra Descends and signals strong interest anyway.

In both cases the opponent can contest the tree, because fruit goes to whoever picks it first.

The deal can be lopsided. Even then, the player holding low surveys still learns something useful. Knowing your own three trees are poor narrows where the high tiles must be, given the fixed tile set. Telegraphs and watching the opponent's moves narrow it further. The outcome therefore depends on many tempo and information decisions rather than on the deal.

## Why it is strategically deep
- **Pick now or climb past.** Picking a low fruit gives you points now, but it costs a tempo and tells your opponent the tree's ripeness. Climbing past the low fruit keeps the secret but wastes the fruit below or forces Descends later. A greedy picker reveals every good tree straight away and gets raced to its high fruit. A greedy player who maximises points one move ahead is exploitable for exactly this reason.
- **Inferring from moves.** If an opponent moves to an unrevealed tree and climbs without picking, they probably know it is ripe. It could also be a bluff that burns their time, or a feint to draw you away. You weigh this against the tile set and the public count of their telegraphs.
- **What your moves reveal.** Each of your own moves signals something. Sometimes the right play is to harvest a known 2-tree first, as cover, while the opponent wastes time near your real target.
- **Tempo and position.** Moves cost distance, and the time track decides who acts next. That turns every choice into a trade-off: walking far to contest a tree, buying information with a Telegraph, or Waiting a single unit to gain the next action. Contested trees become races in which each Pick hands the opponent a tempo.
- **Denial.** Taking the 4-fruit on a tree your opponent revealed can be worth more than harvesting your own medium tree.

There is no dominant strategy. Each option above can be exploited by an opponent who correctly reads it.

## Closest existing game and how this differs
The closest are **Thebes** and **Patchwork/Tokaido**:
- Thebes has a time track, knowledge bought with time, and digging.
- Patchwork and Tokaido use the rule that the player furthest behind on the time track acts next.

Rungs & Wires differs in four ways:
1. In Thebes, rewards are random bag draws. Here, rewards are fixed hidden values that each player partly knows, and play gradually reveals them.
2. Players race in the same physical space (the same tree and the same heights), with height as an investment axis. Climbing order trades points for secrecy.
3. Information leaks through actions (move, climb, pick), so the core skill is inference and concealment, not luck.
4. Patchwork has no hidden information or racing.

The game has no betting, bluff-calling, sealed bids, tricks or allocation-versus-allocation duel.

## Determinization sampler
For the acting player, take everything they have observed:
- the face-up tiles,
- their own 3 surveyed tiles and any telegraphed tiles,
- the opponent's public telegraph count k,
- the full public action history.

Then:
1. Collect the remaining tile multiset by removing every tile the player knows. Shuffle it uniformly across the trees the player does not know, plus the discard slot.
2. Sample the opponent's survey set uniformly as 3 of the 4 trees outside the player's own survey. This respects the disjointness rule.
3. For each of the opponent's k telegraphs, sample a target uniformly among trees that were face-down at that time and not already known to the opponent in the sample.

No observation logically constrains the hidden values beyond the reveals, so no rejection step is needed. Optionally, samples can be weighted by how plausible the opponent's moves are under them (for example, climbing without picking on a sampled 0-tree is unlikely). Rejection sampling can use that likelihood.

## Size estimate
- **Decisions:** at most 48 (24 time units per player, every action costing at least 1). Typically 30-42, because Moves cost 1-6.
- **Branching factor:** 6-17. That is up to 6 Moves, Climb, Descend, Pick, Wait, and up to 7 Telegraph targets.
- **Distinct action ids:** 18. These are Move(1-7), Telegraph(1-7), Climb, Descend, Pick and Wait.
- **State:** tile layout (8!/2 symmetries), two ladder positions and heights, 28 fruit bits, two times, two scores, and two knowledge sets. This is small enough for Monte-Carlo search.

## Mechanics tags
time-track, hidden-valuation, deduction, information-leakage, tempo, racing, information-purchase, spatial-movement
