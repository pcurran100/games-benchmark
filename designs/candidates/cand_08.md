# Mirror Locks

## Pitch (2 sentences)
Two rival lockkeepers share a seven-chamber canal. The pumps are coupled in mirror pairs, and each keeper has secret shipping charters for some of the four shared barges. You raise and drain water so a barge can pass a gate, and in doing so you open the same gate for your opponent, whose charters you can only work out from the water they move.

## Components
- A canal of 7 chambers in a row, numbered 0-6 (west to east). Each chamber has a water level from 0 to 4.
- 4 barges, A, B, C and D.
- 8 charter cards, one for each barge and direction: A-West, A-East, B-West, ..., D-East.
- A turn counter.

## Rules
**Setup.** Chamber levels start at [2,3,1,2,3,1,2]. All four barges start in chamber 3. Shuffle the 8 charters and deal 2 face-down to each player. The other 4 stay hidden from both players. P1 moves first.

**Turn structure.** Players alternate single actions for 12 turns each, 24 actions in total. Then the game is scored.

**Actions** (choose exactly one per turn):
1. **Pump i** (i in {0,1,2,4,5,6}). Raise chamber i by 1 and lower its mirror chamber 6-i by 1. Legal only if level(i) < 4 and level(6-i) > 0. The centre chamber 3 has no pump.
2. **Sluice g** (g = 0..5, the gate between chambers g and g+1). The higher chamber drops by 1 and the lower chamber rises by 1. Legal only if the two levels differ by 2 or more.
3. **Pass X West / Pass X East** (X = A..D). Move barge X one chamber in that direction. Legal only if that neighbouring chamber exists and has exactly the same water level as the barge's current chamber. Any number of barges may share a chamber.
4. **Moor** (pass). Legal at any time.

Total water never changes. Every action is public.

**Information.** Each player sees the canal, the barges, every action taken, and their own 2 charters. They never see the opponent's charters or the 4 undealt cards. Charters are not revealed until scoring.

**Scoring and end.** After action 24, reveal the charters. Let p be a barge's final chamber, and let V = [0,1,2,4,6,8,10] (indexed by chamber, 0 to 6).
- An **East** charter on barge X scores V[p(X)].
- A **West** charter on barge X scores V[6 - p(X)].

Each player adds up their two charters. The higher total wins. If the totals are tied, the player whose single best charter scored more wins. If that is also tied, the game is a draw.

A player can hold both charters of the same barge. That pair scores V[p] + V[6-p], so it rewards driving that barge to either end of the canal (10 points) rather than leaving it in the middle (8 points).

## Hidden information and chance
- **Hidden:** each player's 2 charters are hidden from the opponent. The 4 undealt charters are hidden from both players.
- **Chance:** the only random event is the opening deal. The board, the start position and every action are deterministic and public.
- **Why chance mostly affects knowledge, not who wins:**
  - From one player's view, the opponent holds one of 15 possible 2-card hands drawn from the 6 cards they cannot see.
  - The deal sets what each player wants. Who wins depends on who controls water tempo better: who creates the equal-level gates, who denies them, and who reads the opponent's goals and acts first.
  - Every barge and gate is shared, so no deal is a fixed advantage. A charter only scores if you can push its barge, and the opponent can freeze that barge by breaking level equality around it.
  - The deal is roughly fair. Barges start in the centre, where every charter is worth 4 points, and V is symmetric, so every hand has the same starting value.

## Why it is strategically deep
- **Shared infrastructure.** A pump or sluice that makes your barge's gate passable also makes it passable for the opponent, who may move that barge, or another barge in the same chamber, the other way. Good play means timing: create an equality only when you can use it before the opponent can, or when the opponent probably doesn't want that barge.
- **Mirror coupling.** Every pump changes two chambers at opposite ends of the canal. Raising the west side to line up your barge drains the east side, and that may open or close gates the opponent cares about. Players must plan with both halves of the board in mind.
- **Inference versus concealment.** Moving barge A east tells the opponent you probably hold A-East, unless you are bluffing, or you hold both A charters and want A at an extreme. Water moves leak information more subtly. Strong players spend tempo on ambiguous actions, such as setting up gates that serve several barges or moving a barge they don't care about to sow doubt.
- **Tug-of-war and alliances.** If both players want barge A to go east, pushing it is neutral between them, and each would rather the other spend tempo on it. If they want opposite directions, A becomes a contested front. Since you don't know which case you are in, you must test it.
- **No dominant strategy.**
  - Pushing your own barges greedily reveals your hand, and it opens gates that the opponent exploits.
  - Pure denial, using sluices to break equalities, burns your limited 12 actions.
  - Mooring keeps your secrets but gives up tempo.
  - The value curve is convex (moving from chamber 5 to 6 gains 2 points, moving from 3 to 4 gains 2 points, near the start moves gain only 1-2), so committing to one barge competes with spreading effort.
- **Endgame anticipation.** Barges must finish on the right side by action 24. The last few turns are a precise parity and tempo fight over who gets the final passable gate.

## Closest existing game and how this differs
The closest is **Heimlich & Co. (Top Secret Spies)**: shared pawns, each player has a secret allegiance to one of them, and players move pawns along a track while hiding who they back. Mirror Locks differs in these ways:
1. **No dice.** Movement is never rolled. A barge moves only through a gate whose two chambers have equal water. That equality is a shared positional resource that both players build and destroy with pumps and sluices, which are coupled in mirror pairs.
2. **Two-directional objectives.** Each player holds two directional charters, which may agree or conflict with the opponent's. Scoring follows a convex curve, and the zero-sum result comes from comparing totals, not from running a scoring track.
3. **Actions are spent on the environment, not the pieces.** Most turns change water, not barges, so how much you reveal and how much tempo you spend are separate choices. Heimlich has no counterpart for this.

Mirror Locks is not a sliding-block or Nim-like puzzle either: total water is conserved and shared, the objectives are hidden, and the game is won by inference, not by a combinatorial winning position.

## Determinization sampler
Player P knows their own 2 charters and the full public history. To sample:
1. Take the 6 charters P cannot see.
2. Choose 2 of them uniformly at random as the opponent's hand. There are 15 possible hands, so it is practical to enumerate all of them. The remaining 4 cards are undealt.

Every such hand is consistent with the history, because all actions are public and legality never depends on charters. No rejection step is needed.

For stronger play, weight each of the 15 hands by a simple likelihood model of the opponent's past actions. For example, P(action | hand) can be a softmax over a one-ply heuristic: how far the action moves barges toward that hand's goals, plus how much it improves gate equality for those barges. Then sample from that weighting.

## Size estimate
- **Decisions:** exactly 24 player decisions per game (12 per player), plus 4 chance nodes for the deal.
- **Branching factor:**
  - Pumps: 0-6 legal, typically 4-6.
  - Sluices: 0-6 legal, typically 1-3.
  - Barge passes: 0-8 legal, typically 1-4.
  - Moor: always 1.
  - Typical total: 8-14 legal actions, maximum 21.
- **State:** 7 levels (5 values each), 4 barge positions (7 values each), the 8-card deal, and the turn counter. That is under 10^9 public board states, and in practice far fewer are reachable.
- **Distinct action ids:**
  - Player actions: 21 (Pump 0, 1, 2, 4, 5, 6 = 6; Sluice 0-5 = 6; Pass A-D West/East = 8; Moor = 1).
  - Chance outcomes: 8 (which charter card is dealt next).
  - Total: 29.

## Mechanics tags
hidden-objectives, shared-pieces, coupled-resources, tempo, deduction, bluffing-by-action, positional-parity, mirror-symmetry
