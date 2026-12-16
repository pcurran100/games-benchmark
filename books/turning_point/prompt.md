<!-- system: You are a world-class games strategist and writer. You write concise, general strategy guides for newly invented games. -->
Write a STRATEGY BOOK for the game below: the conventional wisdom a strong player would pass on to a capable newcomer.

Sources: the one-page rules, and a digest of self-play games by a strong search agent (move frequencies by phase, the largest value swings with the position from the mover's view, and complete example games with the agent's value estimates). Distil general lessons from them; do not narrate specific games.

Requirements
- Keep it GENERAL: principles that hold against any competent opponent. Do not include anything specific to particular opponents or to the search agent's quirks.
- Sections, in order (markdown headings exactly):
  ## Core principles        (5-8 bullet points, each with a one-line why)
  ## Openings               (typical good first moves / plans and why)
  ## Key situations         (5-8 recurring situations: how to recognise them, what to do)
  ## Reading the opponent   (what the opponent's actions reveal about their hidden info, and what yours reveal)
  ## Common mistakes        (5-8 mistakes and the correction)
  ## Endgame                (how play changes near the end)
- Concrete and actionable: refer to the game's own terms (moves, phases, pieces) so a player can tell whether a given move follows the advice.
- 600-1000 words. No preamble.

# RULES
# Turning Point

Players: Player 0 (moves first) and Player 1.

## Components
- 7 grounds W3, W2, W1, C, E1, E2, E3 (signed -3..+3). Ground values: C = 1, W1/E1 = 2, W2/E2 = 3, W3/E3 = 5.
- A pendulum and an amplitude A (0-3).
- Each player: 6 Flocks with values 0,1,2,3,4,5 and 4 Gust cards: +1, +1, -1, -1.
- 7 Nest cards, one per ground.

## Setup
Pendulum at W3, A = 3, scores 0. Each player is dealt a secret Nest (two different grounds, uniformly random).

## Play
Exactly 6 swings. Swings 1, 3, 5 head East (destination grounds C, E1, E2, E3) and Player 0 starts them; swings 2, 4, 6 head West (W3, W2, W1, C) and Player 1 starts them. Each swing:

1. **Land.** The start player, then the other player, places one Flock from hand face-down on a destination ground. Flocks stay until their ground is scored.
2. **Gust.** The start player secretly chooses Pass or one unused Gust card (+1 or -1); then the other player chooses without seeing it. Both choices are then revealed; used cards are discarded. New A = clamp(A - 1 + sum of the two gusts, 0, 3).
3. **Turn.** The pendulum turns at T = A grounds out on the swing's side (East +, West -; A = 0 means C). All Flocks on T are revealed. The player with the higher total wins T and scores its value; a tie (including no Flocks) scores nothing. All Flocks on T are discarded.

Each player places all 6 Flocks over the game (one per swing). The game has exactly 24 decisions.

## Nest bonus
Nests are never revealed during play and scores shown during play do not include them. At the end, each player adds the value of every ground they won that was their own Nest (so wins on your Nest count double).

## Information
Public: which ground each Flock is on and its owner, revealed Flock values, revealed Gusts (so each player's remaining Gusts), A, the pendulum and public scores. Private: your Nest, your hand, and the values of your face-down Flocks.

## End
After swing 6, final score = public score + Nest bonus. Higher final score wins. If equal, the player who won the most recently won ground wins; if no ground was ever won, it is a draw.

## Actions
- Land: "Land Flock v on ground g" (v in your hand, g on the destination side).
- Gust: Pass, Gust +1, Gust -1 (only if you still have that card).


# SELF-PLAY DIGEST
# Annotated self-play digest: turning_point
12 games of the strongest agent against itself. Seat-0 wins 8, draws 0, seat-1 wins 4. Mean decisions per game: 24.0.

## Most frequent moves by phase (move description: count)
- opening: Land Flock 5 face-down on E2 (ground value 3): 11, Gust +1 (if the other Gust is Pass: amplitude 3 -> turns at E3; possible amplitude range 2-3): 10, Gust -1 (if the other Gust is Pass: amplitude 1 -> turns at E1; possible amplitude range 0-2): 10, Gust +1 (if the other Gust is Pass: amplitude 2 -> turns at W2; possible amplitude range 1-3): 7, Pass (if the other Gust is Pass: amplitude 1 -> turns at W1; possible amplitude range 0-2): 5, Land Flock 2 face-down on W1 (ground value 2): 4, Pass (if the other Gust is Pass: amplitude 2 -> turns at E2; possible amplitude range 1-3): 4, Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1): 4, Land Flock 5 face-down on C (ground value 1): 4, Land Flock 1 face-down on E3 (ground value 5): 4, Land Flock 0 face-down on W3 (ground value 5): 2, Land Flock 0 face-down on E2 (ground value 3): 2
- middlegame: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0): 15, Land Flock 4 face-down on C (ground value 1): 10, Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1): 9, Land Flock 1 face-down on C (ground value 1): 7, Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1): 6, Land Flock 0 face-down on C (ground value 1): 5, Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1): 5, Pass (if the other Gust is Pass: amplitude 1 -> turns at E1; possible amplitude range 0-2): 4, Land Flock 5 face-down on C (ground value 1): 4, Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0): 4, Land Flock 3 face-down on C (ground value 1): 4, Land Flock 0 face-down on E1 (ground value 2): 3
- endgame: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0): 31, Land Flock 3 face-down on C (ground value 1): 17, Land Flock 2 face-down on C (ground value 1): 13, Land Flock 4 face-down on C (ground value 1): 8, Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0): 8, Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1): 7, Land Flock 1 face-down on C (ground value 1): 6, Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1): 2, Land Flock 5 face-down on C (ground value 1): 2, Land Flock 0 face-down on C (ground value 1): 1, Land Flock 0 face-down on E1 (ground value 2): 1

## Critical moments (largest value swings), with the mover's view
### game 9003, ply 20, player 1: swing +1.28 (vs_opponent_view)
Situation:
You are Player 1. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 1 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 1 face-down
  E3(value 5): yours [0] sum 0, opponent 0 face-down
Your hand: Flocks [2]. Your Gusts: 2x(+1), 1x(-1).
Opponent: 1 Flocks in hand. Opponent Gusts: 1x(+1), 0x(-1).
Your secret Nest: E3 (wins there count double at the end).
Public scores: you 3, opponent 1.
Chosen: Land Flock 2 face-down on C (ground value 1) (root value 0.635). Top alternatives: Land Flock 2 face-down on C (ground value 1) (v=0.664, n=892); Land Flock 2 face-down on W2 (ground value 3) (v=0.494, n=56); Land Flock 2 face-down on W1 (ground value 2) (v=0.284, n=26); Land Flock 2 face-down on W3 (ground value 5) (v=0.274, n=25)

### game 9003, ply 21, player 0: swing +1.26 (vs_opponent_view)
Situation:
You are Player 0. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: opponent; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [1] sum 1, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [5] sum 5, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 1 face-down
Your hand: Flocks [3]. Your Gusts: 1x(+1), 0x(-1).
Opponent: 0 Flocks in hand. Opponent Gusts: 2x(+1), 1x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 1, opponent 3.
Chosen: Land Flock 3 face-down on C (ground value 1) (root value 0.628). Top alternatives: Land Flock 3 face-down on C (ground value 1) (v=0.656, n=979); Land Flock 3 face-down on W2 (ground value 3) (v=-0.701, n=7); Land Flock 3 face-down on W1 (ground value 2) (v=-0.746, n=7); Land Flock 3 face-down on W3 (ground value 5) (v=-0.812, n=6)

### game 9003, ply 23, player 0: swing +1.25 (vs_opponent_view)
Situation:
You are Player 0. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: opponent; step: Gust.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [1] sum 1, opponent 0 face-down
  C(value 1): yours [3] sum 3, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [5] sum 5, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 1 face-down
Your hand: Flocks []. Your Gusts: 1x(+1), 0x(-1).
Opponent: 0 Flocks in hand. Opponent Gusts: 2x(+1), 1x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 1, opponent 3.
The start player has already chosen a Gust secretly (unknown to you).
Chosen: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (root value 0.656). Top alternatives: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (v=0.656, n=500); Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.656, n=499)

### game 9003, ply 22, player 1: swing +1.22 (vs_opponent_view)
Situation:
You are Player 1. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Gust.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 1 face-down
  C(value 1): yours [2] sum 2, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 1 face-down
  E3(value 5): yours [0] sum 0, opponent 0 face-down
Your hand: Flocks []. Your Gusts: 2x(+1), 1x(-1).
Opponent: 0 Flocks in hand. Opponent Gusts: 1x(+1), 0x(-1).
Your secret Nest: E3 (wins there count double at the end).
Public scores: you 3, opponent 1.
Chosen: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (root value 0.592). Top alternatives: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.611, n=799); Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.583, n=182); Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (v=-0.158, n=18)

### game 9005, ply 4, player 1: swing -1.07 (self)
Situation:
You are Player 1. Swing 2 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 2; pendulum at E2. Without any Gusts this swing turns at W1 (A -> 1).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [1] sum 1, opponent 0 face-down
Your hand: Flocks [0, 2, 3, 4, 5]. Your Gusts: 1x(+1), 2x(-1).
Opponent: 5 Flocks in hand. Opponent Gusts: 2x(+1), 1x(-1).
Your secret Nest: E3 (wins there count double at the end).
Public scores: you 0, opponent 3.
Chosen: Land Flock 5 face-down on W1 (ground value 2) (root value -0.702). Top alternatives: Land Flock 5 face-down on W1 (ground value 2) (v=-0.677, n=430); Land Flock 3 face-down on W1 (ground value 2) (v=-0.664, n=278); Land Flock 2 face-down on W1 (ground value 2) (v=-0.727, n=68); Land Flock 0 face-down on W1 (ground value 2) (v=-0.687, n=44)

### game 9009, ply 4, player 1: swing -1.02 (self)
Situation:
You are Player 1. Swing 2 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 2; pendulum at E2. Without any Gusts this swing turns at W1 (A -> 1).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [1] sum 1, opponent 0 face-down
Your hand: Flocks [0, 2, 3, 4, 5]. Your Gusts: 1x(+1), 2x(-1).
Opponent: 5 Flocks in hand. Opponent Gusts: 2x(+1), 1x(-1).
Your secret Nest: W2 (wins there count double at the end).
Public scores: you 0, opponent 3.
Chosen: Land Flock 0 face-down on C (ground value 1) (root value -0.739). Top alternatives: Land Flock 0 face-down on C (ground value 1) (v=-0.694, n=658); Land Flock 0 face-down on W1 (ground value 2) (v=-0.716, n=76); Land Flock 5 face-down on C (ground value 1) (v=-0.77, n=44); Land Flock 5 face-down on W1 (ground value 2) (v=-0.821, n=36)

### game 9011, ply 20, player 1: swing +1.00 (vs_opponent_view)
Situation:
You are Player 1. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [0] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 1 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [1] sum 1, opponent 0 face-down
  E2(value 3): yours [5] sum 5, opponent 2 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [4]. Your Gusts: 0x(+1), 0x(-1).
Opponent: 1 Flocks in hand. Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: E2 (wins there count double at the end).
Public scores: you 1, opponent 1.
Chosen: Land Flock 4 face-down on C (ground value 1) (root value 0.289). Top alternatives: Land Flock 4 face-down on C (ground value 1) (v=0.318, n=955); Land Flock 4 face-down on W1 (ground value 2) (v=-0.186, n=19); Land Flock 4 face-down on W3 (ground value 5) (v=-0.312, n=15); Land Flock 4 face-down on W2 (ground value 3) (v=-0.697, n=10)

### game 9006, ply 4, player 1: swing -0.99 (self)
Situation:
You are Player 1. Swing 2 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 2; pendulum at E2. Without any Gusts this swing turns at W1 (A -> 1).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [1] sum 1, opponent 0 face-down
Your hand: Flocks [0, 2, 3, 4, 5]. Your Gusts: 1x(+1), 2x(-1).
Opponent: 5 Flocks in hand. Opponent Gusts: 2x(+1), 1x(-1).
Your secret Nest: W1 (wins there count double at the end).
Public scores: you 0, opponent 3.
Chosen: Land Flock 4 face-down on W1 (ground value 2) (root value -0.746). Top alternatives: Land Flock 4 face-down on W1 (ground value 2) (v=-0.702, n=536); Land Flock 5 face-down on W1 (ground value 2) (v=-0.737, n=264); Land Flock 3 face-down on W1 (ground value 2) (v=-0.824, n=36); Land Flock 5 face-down on C (ground value 1) (v=-0.761, n=26)

### game 9007, ply 14, player 1: swing +0.98 (vs_opponent_view)
Situation:
You are Player 1. Swing 4 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Gust.
Amplitude A = 1; pendulum at E1. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 1 face-down
  C(value 1): yours [1,4] sum 5, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 1 face-down
  E3(value 5): yours [0] sum 0, opponent 0 face-down
Your hand: Flocks [2, 3]. Your Gusts: 1x(+1), 1x(-1).
Opponent: 2 Flocks in hand. Opponent Gusts: 1x(+1), 1x(-1).
Your secret Nest: E3 (wins there count double at the end).
Public scores: you 0, opponent 0.
Chosen: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (root value 0.47). Top alternatives: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.501, n=895); Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (v=0.228, n=61); Gust +1 (if the other Gust is Pass: amplitude 1 -> turns at W1; possible amplitude range 0-2) (v=0.155, n=43)

### game 9008, ply 9, player 1: swing +0.94 (self)
Situation:
You are Player 1. Swing 3 of 6, heading East (destination grounds C, E1, E2, E3); start player: opponent; step: Land.
Amplitude A = 1; pendulum at W1. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 1 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [1] sum 1, opponent 0 face-down
Your hand: Flocks [0, 3, 4, 5]. Your Gusts: 1x(+1), 1x(-1).
Opponent: 3 Flocks in hand. Opponent Gusts: 1x(+1), 1x(-1).
Your secret Nest: W1 (wins there count double at the end).
Public scores: you 2, opponent 3.
Chosen: Land Flock 5 face-down on C (ground value 1) (root value 0.522). Top alternatives: Land Flock 5 face-down on C (ground value 1) (v=0.569, n=683); Land Flock 0 face-down on E1 (ground value 2) (v=0.531, n=88); Land Flock 0 face-down on E3 (ground value 5) (v=0.516, n=46); Land Flock 0 face-down on C (ground value 1) (v=0.496, n=44)

### game 9008, ply 14, player 1: swing +0.89 (vs_opponent_view)
Situation:
You are Player 1. Swing 4 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Gust.
Amplitude A = 1; pendulum at E1. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [0] sum 0, opponent 1 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [5] sum 5, opponent 2 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [1] sum 1, opponent 0 face-down
Your hand: Flocks [3, 4]. Your Gusts: 1x(+1), 1x(-1).
Opponent: 2 Flocks in hand. Opponent Gusts: 0x(+1), 1x(-1).
Your secret Nest: W1 (wins there count double at the end).
Public scores: you 2, opponent 3.
Chosen: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (root value 0.631). Top alternatives: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (v=0.649, n=484); Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.636, n=410); Gust +1 (if the other Gust is Pass: amplitude 1 -> turns at W1; possible amplitude range 0-2) (v=0.53, n=105)

### game 9010, ply 4, player 1: swing -0.89 (self)
Situation:
You are Player 1. Swing 2 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 2; pendulum at E2. Without any Gusts this swing turns at W1 (A -> 1).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [4] sum 4, opponent 0 face-down
Your hand: Flocks [0, 1, 2, 3, 5]. Your Gusts: 1x(+1), 2x(-1).
Opponent: 5 Flocks in hand. Opponent Gusts: 2x(+1), 1x(-1).
Your secret Nest: W1 (wins there count double at the end).
Public scores: you 0, opponent 3.
Chosen: Land Flock 1 face-down on W1 (ground value 2) (root value -0.655). Top alternatives: Land Flock 1 face-down on W1 (ground value 2) (v=-0.604, n=434); Land Flock 5 face-down on W1 (ground value 2) (v=-0.646, n=396); Land Flock 2 face-down on W1 (ground value 2) (v=-0.681, n=62); Land Flock 3 face-down on W1 (ground value 2) (v=-0.825, n=20)

### game 9011, ply 16, player 0: swing +0.89 (vs_opponent_view)
Situation:
You are Player 0. Swing 5 of 6, heading East (destination grounds C, E1, E2, E3); start player: you; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 1 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [2] sum 2, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 1 face-down
  E2(value 3): yours [0,5] sum 5, opponent 1 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [1, 4]. Your Gusts: 0x(+1), 0x(-1).
Opponent: 2 Flocks in hand. Opponent Gusts: 0x(+1), 1x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 1, opponent 0.
Chosen: Land Flock 1 face-down on C (ground value 1) (root value 0.708). Top alternatives: Land Flock 1 face-down on C (ground value 1) (v=0.743, n=622); Land Flock 1 face-down on E1 (ground value 2) (v=0.709, n=119); Land Flock 4 face-down on C (ground value 1) (v=0.654, n=82); Land Flock 1 face-down on E2 (ground value 3) (v=0.685, n=78)

### game 9007, ply 16, player 0: swing +0.86 (vs_opponent_view)
Situation:
You are Player 0. Swing 5 of 6, heading East (destination grounds C, E1, E2, E3); start player: you; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [2] sum 2, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [0] sum 0, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 1 face-down
Your hand: Flocks [3, 4]. Your Gusts: 1x(+1), 1x(-1).
Opponent: 2 Flocks in hand. Opponent Gusts: 1x(+1), 0x(-1).
Your secret Nest: W1 (wins there count double at the end).
Public scores: you 0, opponent 1.
Chosen: Land Flock 3 face-down on C (ground value 1) (root value 0.393). Top alternatives: Land Flock 3 face-down on C (ground value 1) (v=0.421, n=514); Land Flock 4 face-down on C (ground value 1) (v=0.421, n=448); Land Flock 3 face-down on E1 (ground value 2) (v=-0.246, n=8); Land Flock 3 face-down on E2 (ground value 3) (v=-0.205, n=7)

### game 9005, ply 12, player 1: swing -0.86 (self)
Situation:
You are Player 1. Swing 4 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 1; pendulum at E1. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [5] sum 5, opponent 1 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [4] sum 4, opponent 1 face-down
  E3(value 5): yours [1] sum 1, opponent 0 face-down
Your hand: Flocks [0, 2, 3]. Your Gusts: 0x(+1), 2x(-1).
Opponent: 3 Flocks in hand. Opponent Gusts: 1x(+1), 0x(-1).
Your secret Nest: E3 (wins there count double at the end).
Public scores: you 0, opponent 3.
Chosen: Land Flock 0 face-down on C (ground value 1) (root value -0.93). Top alternatives: Land Flock 0 face-down on C (ground value 1) (v=-0.895, n=288); Land Flock 0 face-down on W2 (ground value 3) (v=-0.908, n=141); Land Flock 2 face-down on C (ground value 1) (v=-0.942, n=99); Land Flock 3 face-down on C (ground value 1) (v=-0.947, n=91)

### game 9008, ply 15, player 0: swing +0.85 (vs_opponent_view)
Situation:
You are Player 0. Swing 4 of 6, heading West (destination grounds W3, W2, W1, C); start player: opponent; step: Gust.
Amplitude A = 1; pendulum at E1. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [1] sum 1, opponent 1 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [0,4] sum 4, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 1 face-down
Your hand: Flocks [2, 3]. Your Gusts: 0x(+1), 1x(-1).
Opponent: 2 Flocks in hand. Opponent Gusts: 1x(+1), 1x(-1).
Your secret Nest: E1 (wins there count double at the end).
Public scores: you 3, opponent 2.
The start player has already chosen a Gust secretly (unknown to you).
Chosen: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (root value 0.221). Top alternatives: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (v=0.238, n=804); Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.149, n=195)

### game 9003, ply 17, player 1: swing +0.85 (vs_opponent_view)
Situation:
You are Player 1. Swing 5 of 6, heading East (destination grounds C, E1, E2, E3); start player: opponent; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 1 face-down
  C(value 1): yours [] sum 0, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 1 face-down
  E3(value 5): yours [0] sum 0, opponent 0 face-down
Your hand: Flocks [2, 3]. Your Gusts: 2x(+1), 1x(-1).
Opponent: 1 Flocks in hand. Opponent Gusts: 1x(+1), 0x(-1).
Your secret Nest: E3 (wins there count double at the end).
Public scores: you 2, opponent 1.
Chosen: Land Flock 3 face-down on C (ground value 1) (root value 0.187). Top alternatives: Land Flock 3 face-down on C (ground value 1) (v=0.225, n=848); Land Flock 2 face-down on C (ground value 1) (v=0.131, n=62); Land Flock 2 face-down on E2 (ground value 3) (v=-0.008, n=23); Land Flock 2 face-down on E3 (ground value 5) (v=-0.097, n=17)

### game 9008, ply 20, player 1: swing +0.84 (vs_opponent_view)
Situation:
You are Player 1. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [0] sum 0, opponent 1 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [1] sum 1, opponent 0 face-down
Your hand: Flocks [3]. Your Gusts: 1x(+1), 0x(-1).
Opponent: 1 Flocks in hand. Opponent Gusts: 0x(+1), 1x(-1).
Your secret Nest: W1 (wins there count double at the end).
Public scores: you 4, opponent 3.
Chosen: Land Flock 3 face-down on C (ground value 1) (root value 0.895). Top alternatives: Land Flock 3 face-down on C (ground value 1) (v=0.925, n=899); Land Flock 3 face-down on W2 (ground value 3) (v=0.717, n=47); Land Flock 3 face-down on W1 (ground value 2) (v=0.658, n=38); Land Flock 3 face-down on W3 (ground value 5) (v=0.235, n=15)

### game 9008, ply 4, player 1: swing -0.83 (self)
Situation:
You are Player 1. Swing 2 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 2; pendulum at E2. Without any Gusts this swing turns at W1 (A -> 1).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [1] sum 1, opponent 0 face-down
Your hand: Flocks [0, 2, 3, 4, 5]. Your Gusts: 1x(+1), 2x(-1).
Opponent: 5 Flocks in hand. Opponent Gusts: 2x(+1), 1x(-1).
Your secret Nest: W1 (wins there count double at the end).
Public scores: you 0, opponent 3.
Chosen: Land Flock 2 face-down on W1 (ground value 2) (root value -0.572). Top alternatives: Land Flock 2 face-down on W1 (ground value 2) (v=-0.57, n=356); Land Flock 4 face-down on W1 (ground value 2) (v=-0.575, n=263); Land Flock 5 face-down on W1 (ground value 2) (v=-0.432, n=174); Land Flock 3 face-down on W1 (ground value 2) (v=-0.588, n=141)

### game 9003, ply 18, player 0: swing +0.83 (vs_opponent_view)
Situation:
You are Player 0. Swing 5 of 6, heading East (destination grounds C, E1, E2, E3); start player: you; step: Gust.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [1] sum 1, opponent 0 face-down
  C(value 1): yours [2] sum 2, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [5] sum 5, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 1 face-down
Your hand: Flocks [3]. Your Gusts: 1x(+1), 0x(-1).
Opponent: 1 Flocks in hand. Opponent Gusts: 2x(+1), 1x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 1, opponent 2.
Chosen: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (root value 0.644). Top alternatives: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.661, n=791); Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (v=0.577, n=208)

### game 9002, ply 4, player 1: swing +0.82 (vs_opponent_view)
Situation:
You are Player 1. Swing 2 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 2; pendulum at E2. Without any Gusts this swing turns at W1 (A -> 1).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [0, 1, 2, 4, 5]. Your Gusts: 2x(+1), 1x(-1).
Opponent: 5 Flocks in hand. Opponent Gusts: 1x(+1), 2x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 3, opponent 0.
Chosen: Land Flock 5 face-down on C (ground value 1) (root value 0.743). Top alternatives: Land Flock 5 face-down on C (ground value 1) (v=0.792, n=557); Land Flock 4 face-down on C (ground value 1) (v=0.777, n=114); Land Flock 1 face-down on W1 (ground value 2) (v=0.722, n=82); Land Flock 4 face-down on W1 (ground value 2) (v=0.712, n=67)

### game 9007, ply 15, player 0: swing +0.81 (vs_opponent_view)
Situation:
You are Player 0. Swing 4 of 6, heading West (destination grounds W3, W2, W1, C); start player: opponent; step: Gust.
Amplitude A = 1; pendulum at E1. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [2] sum 2, opponent 0 face-down
  C(value 1): yours [1] sum 1, opponent 2 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [0] sum 0, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 1 face-down
Your hand: Flocks [3, 4]. Your Gusts: 1x(+1), 1x(-1).
Opponent: 2 Flocks in hand. Opponent Gusts: 1x(+1), 0x(-1).
Your secret Nest: W1 (wins there count double at the end).
Public scores: you 0, opponent 0.
The start player has already chosen a Gust secretly (unknown to you).
Chosen: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (root value 0.342). Top alternatives: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (v=0.349, n=971); Gust +1 (if the other Gust is Pass: amplitude 1 -> turns at W1; possible amplitude range 0-2) (v=0.105, n=16); Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.07, n=12)

### game 9008, ply 17, player 1: swing +0.81 (vs_opponent_view)
Situation:
You are Player 1. Swing 5 of 6, heading East (destination grounds C, E1, E2, E3); start player: opponent; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [0] sum 0, opponent 1 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [1] sum 1, opponent 0 face-down
Your hand: Flocks [3, 4]. Your Gusts: 1x(+1), 1x(-1).
Opponent: 1 Flocks in hand. Opponent Gusts: 0x(+1), 1x(-1).
Your secret Nest: W1 (wins there count double at the end).
Public scores: you 3, opponent 3.
Chosen: Land Flock 4 face-down on C (ground value 1) (root value 0.782). Top alternatives: Land Flock 4 face-down on C (ground value 1) (v=0.82, n=793); Land Flock 3 face-down on C (ground value 1) (v=0.738, n=150); Land Flock 3 face-down on E1 (ground value 2) (v=0.542, n=18); Land Flock 4 face-down on E1 (ground value 2) (v=0.441, n=10)

### game 9007, ply 13, player 0: swing +0.80 (vs_opponent_view)
Situation:
You are Player 0. Swing 4 of 6, heading West (destination grounds W3, W2, W1, C); start player: opponent; step: Land.
Amplitude A = 1; pendulum at E1. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [1] sum 1, opponent 2 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [0] sum 0, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 1 face-down
Your hand: Flocks [2, 3, 4]. Your Gusts: 1x(+1), 1x(-1).
Opponent: 2 Flocks in hand. Opponent Gusts: 1x(+1), 1x(-1).
Your secret Nest: W1 (wins there count double at the end).
Public scores: you 0, opponent 0.
Chosen: Land Flock 2 face-down on W1 (ground value 2) (root value 0.512). Top alternatives: Land Flock 2 face-down on W1 (ground value 2) (v=0.555, n=841); Land Flock 4 face-down on W1 (ground value 2) (v=0.488, n=56); Land Flock 3 face-down on W1 (ground value 2) (v=0.422, n=33); Land Flock 4 face-down on C (ground value 1) (v=0.24, n=13)

### game 9008, ply 13, player 0: swing +0.80 (vs_opponent_view)
Situation:
You are Player 0. Swing 4 of 6, heading West (destination grounds W3, W2, W1, C); start player: opponent; step: Land.
Amplitude A = 1; pendulum at E1. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [1] sum 1, opponent 1 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [0] sum 0, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 1 face-down
Your hand: Flocks [2, 3, 4]. Your Gusts: 0x(+1), 1x(-1).
Opponent: 2 Flocks in hand. Opponent Gusts: 1x(+1), 1x(-1).
Your secret Nest: E1 (wins there count double at the end).
Public scores: you 3, opponent 2.
Chosen: Land Flock 4 face-down on C (ground value 1) (root value 0.258). Top alternatives: Land Flock 4 face-down on C (ground value 1) (v=0.297, n=565); Land Flock 3 face-down on C (ground value 1) (v=0.289, n=221); Land Flock 2 face-down on C (ground value 1) (v=0.238, n=57); Land Flock 3 face-down on W3 (ground value 5) (v=0.193, n=39)

## Example complete games (move list with values)
### game 9000 result [1.0, -1.0]
 0 P0: Land Flock 5 face-down on E2 (ground value 3)  (v=0.024)
 1 P1: Land Flock 1 face-down on E1 (ground value 2)  (v=0.185)
 2 P0: Gust +1 (if the other Gust is Pass: amplitude 3 -> turns at E3; possible amplitude range 2-3)  (v=0.18)
 3 P1: Gust -1 (if the other Gust is Pass: amplitude 1 -> turns at E1; possible amplitude range 0-2)  (v=0.26)
 4 P1: Land Flock 0 face-down on W3 (ground value 5)  (v=-0.26)
 5 P0: Land Flock 2 face-down on W1 (ground value 2)  (v=0.754)
 6 P1: Gust +1 (if the other Gust is Pass: amplitude 2 -> turns at W2; possible amplitude range 1-3)  (v=-0.211)
 7 P0: Pass (if the other Gust is Pass: amplitude 1 -> turns at W1; possible amplitude range 0-2)  (v=0.761)
 8 P0: Land Flock 0 face-down on E1 (ground value 2)  (v=0.745)
 9 P1: Land Flock 4 face-down on E1 (ground value 2)  (v=-0.3)
10 P0: Pass (if the other Gust is Pass: amplitude 1 -> turns at E1; possible amplitude range 0-2)  (v=0.833)
11 P1: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=-0.345)
12 P1: Land Flock 5 face-down on C (ground value 1)  (v=-0.645)
13 P0: Land Flock 1 face-down on C (ground value 1)  (v=0.822)
14 P1: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=-0.591)
15 P0: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=0.86)
16 P0: Land Flock 4 face-down on C (ground value 1)  (v=0.871)
17 P1: Land Flock 3 face-down on C (ground value 1)  (v=-0.821)
18 P0: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=0.881)
19 P1: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=-0.79)
20 P1: Land Flock 2 face-down on C (ground value 1)  (v=-0.941)
21 P0: Land Flock 3 face-down on C (ground value 1)  (v=0.845)
22 P1: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=None)
23 P0: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=0.918)
Final position:
history=[2, 4, 40, 11, 43, 44, 0, 16, 43, 42, 4, 32, 42, 44, 38, 10, 42, 43, 31, 24, 42, 43, 17, 24, 42, 42]
P0 view:
Game over. Final scores (with Nest bonus): you 5, opponent 1. Your Nest W1, opponent Nest E1.
P1 view:
Game over. Final scores (with Nest bonus): you 1, opponent 5. Your Nest E1, opponent Nest W1.

### game 9001 result [-1.0, 1.0]
 0 P0: Land Flock 5 face-down on E2 (ground value 3)  (v=-0.069)
 1 P1: Land Flock 5 face-down on E2 (ground value 3)  (v=-0.07)
 2 P0: Pass (if the other Gust is Pass: amplitude 2 -> turns at E2; possible amplitude range 1-3)  (v=0.139)
 3 P1: Pass (if the other Gust is Pass: amplitude 2 -> turns at E2; possible amplitude range 1-3)  (v=-0.027)
 4 P1: Land Flock 0 face-down on W1 (ground value 2)  (v=-0.011)
 5 P0: Land Flock 2 face-down on W2 (ground value 3)  (v=-0.084)
 6 P1: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=0.223)
 7 P0: Pass (if the other Gust is Pass: amplitude 1 -> turns at W1; possible amplitude range 0-2)  (v=-0.084)
 8 P0: Land Flock 0 face-down on C (ground value 1)  (v=-0.016)
 9 P1: Land Flock 1 face-down on C (ground value 1)  (v=0.227)
10 P0: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=0.007)
11 P1: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=0.168)
12 P1: Land Flock 4 face-down on C (ground value 1)  (v=0.599)
13 P0: Land Flock 4 face-down on C (ground value 1)  (v=-0.293)
14 P1: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=0.555)
15 P0: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=-0.219)
16 P0: Land Flock 1 face-down on C (ground value 1)  (v=-0.302)
17 P1: Land Flock 3 face-down on C (ground value 1)  (v=0.566)
18 P0: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=-0.376)
19 P1: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=0.622)
20 P1: Land Flock 2 face-down on C (ground value 1)  (v=0.685)
21 P0: Land Flock 3 face-down on C (ground value 1)  (v=-0.739)
22 P1: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=0.664)
23 P0: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=-0.713)
Final position:
history=[0, 2, 40, 40, 42, 42, 2, 15, 44, 42, 3, 10, 43, 42, 31, 31, 43, 44, 10, 24, 43, 42, 17, 24, 43, 42]
P0 view:
Game over. Final scores (with Nest bonus): you 1, opponent 2. Your Nest W3, opponent Nest W1.
P1 view:
Game over. Final scores (with Nest bonus): you 2, opponent 1. Your Nest W1, opponent Nest W3.

### game 9002 result [-1.0, 1.0]
 0 P0: Land Flock 0 face-down on E2 (ground value 3)  (v=0.105)
 1 P1: Land Flock 3 face-down on E2 (ground value 3)  (v=0.327)
 2 P0: Gust +1 (if the other Gust is Pass: amplitude 3 -> turns at E3; possible amplitude range 2-3)  (v=0.075)
 3 P1: Gust -1 (if the other Gust is Pass: amplitude 1 -> turns at E1; possible amplitude range 0-2)  (v=0.277)
 4 P1: Land Flock 5 face-down on C (ground value 1)  (v=0.743)
 5 P0: Land Flock 5 face-down on W2 (ground value 3)  (v=-0.72)
 6 P1: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=0.91)
 7 P0: Pass (if the other Gust is Pass: amplitude 1 -> turns at W1; possible amplitude range 0-2)  (v=-0.44)
 8 P0: Land Flock 1 face-down on C (ground value 1)  (v=-0.895)
 9 P1: Land Flock 4 face-down on C (ground value 1)  (v=0.941)
10 P0: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=-0.948)
11 P1: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=0.953)
12 P1: Land Flock 1 face-down on C (ground value 1)  (v=0.999)
13 P0: Land Flock 3 face-down on C (ground value 1)  (v=-0.971)
14 P1: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=1.0)
15 P0: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=-0.965)
16 P0: Land Flock 2 face-down on C (ground value 1)  (v=-0.955)
17 P1: Land Flock 0 face-down on C (ground value 1)  (v=1.0)
18 P0: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=-0.962)
19 P1: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=1.0)
20 P1: Land Flock 2 face-down on C (ground value 1)  (v=0.996)
21 P0: Land Flock 4 face-down on C (ground value 1)  (v=-0.908)
22 P1: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=1.0)
23 P0: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=-0.879)
Final position:
history=[1, 3, 5, 26, 43, 44, 38, 36, 44, 42, 10, 31, 42, 42, 10, 24, 42, 42, 17, 3, 42, 43, 17, 31, 42, 44]
P0 view:
Game over. Final scores (with Nest bonus): you 3, opponent 7. Your Nest W2, opponent Nest C.
P1 view:
Game over. Final scores (with Nest bonus): you 7, opponent 3. Your Nest C, opponent Nest W2.

