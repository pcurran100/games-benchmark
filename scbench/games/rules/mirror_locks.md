# Mirror Locks

Two players: Player 0 (moves first) and Player 1.

## Components
- A canal of 7 chambers in a row, numbered 0-6 (west to east). Each chamber has a water level from 0 to 4.
- 4 barges, A, B, C and D.
- 8 charter cards, one for each barge and direction: A-West, A-East, B-West, ..., D-East.

## Rules
**Setup.** Chamber levels start at [2,3,1,2,3,1,2]. All four barges start in chamber 3. The 8 charters are shuffled and each player is dealt 2 secret charters (Player 0 first). The other 4 stay hidden from both players for the whole game.

**Turn structure.** Players alternate single actions, Player 0 first, for 12 actions each (24 in total). Then the game is scored.

**Actions** (choose exactly one per turn):
1. **Pump i** (i in {0,1,2,4,5,6}). Raise chamber i by 1 and lower its mirror chamber 6-i by 1. Legal only if level(i) < 4 and level(6-i) > 0. The centre chamber 3 has no pump.
2. **Sluice g** (g = 0..5, the gate between chambers g and g+1). The higher of the two chambers drops by 1 and the lower rises by 1. Legal only if the two levels differ by 2 or more.
3. **Pass X West / Pass X East** (X = A..D). Move barge X one chamber in that direction. Legal only if that neighbouring chamber exists and has exactly the same water level as the barge's current chamber. Any number of barges may share a chamber. Either player may move any barge.
4. **Moor** (pass). Always legal.

Total water never changes. Every action is public.

**Information.** Each player sees the canal, the barges, every action taken, and their own 2 charters. They never see the opponent's charters or the 4 undealt cards until the game ends.

**Scoring and end.** After action 24, the charters are revealed. Let p be a barge's final chamber, and let V = [0,1,2,4,6,8,10] (indexed by chamber, 0 to 6).
- An **East** charter on barge X scores V[p(X)].
- A **West** charter on barge X scores V[6 - p(X)].

Each player adds up their two charters. The higher total wins. If the totals are tied, the player whose single best charter scored more wins. If that is also tied, the game is a draw.

At the start every charter is worth 4 (barges in chamber 3). A player can hold both charters of the same barge. That pair scores V[p] + V[6-p], so it rewards driving that barge to either end of the canal (10 points) rather than leaving it in the middle (8 points).

Note: opening a gate for your barge opens it for your opponent too, and every pump changes chambers at both ends of the canal. Your barge moves reveal hints about your charters.
