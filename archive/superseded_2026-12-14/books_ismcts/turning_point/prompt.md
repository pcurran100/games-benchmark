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
12 games of the strongest agent against itself. Seat-0 wins 3, draws 0, seat-1 wins 9. Mean decisions per game: 24.0.

## Most frequent moves by phase (move description: count)
- opening: Gust +1 (if the other Gust is Pass: amplitude 3 -> turns at E3; possible amplitude range 2-3): 12, Gust -1 (if the other Gust is Pass: amplitude 1 -> turns at E1; possible amplitude range 0-2): 10, Gust +1 (if the other Gust is Pass: amplitude 2 -> turns at W2; possible amplitude range 1-3): 9, Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1): 9, Land Flock 0 face-down on C (ground value 1): 7, Land Flock 1 face-down on W1 (ground value 2): 4, Land Flock 1 face-down on E3 (ground value 5): 4, Land Flock 1 face-down on C (ground value 1): 3, Land Flock 2 face-down on C (ground value 1): 3, Land Flock 0 face-down on W3 (ground value 5): 3, Land Flock 0 face-down on E2 (ground value 3): 2, Pass (if the other Gust is Pass: amplitude 2 -> turns at E2; possible amplitude range 1-3): 2
- middlegame: Land Flock 3 face-down on C (ground value 1): 11, Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0): 11, Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0): 10, Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1): 7, Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1): 7, Land Flock 4 face-down on C (ground value 1): 7, Land Flock 5 face-down on C (ground value 1): 6, Land Flock 1 face-down on C (ground value 1): 4, Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1): 3, Land Flock 2 face-down on C (ground value 1): 3, Gust +1 (if the other Gust is Pass: amplitude 1 -> turns at W1; possible amplitude range 0-2): 3, Land Flock 0 face-down on E2 (ground value 3): 2
- endgame: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0): 31, Land Flock 5 face-down on C (ground value 1): 12, Land Flock 4 face-down on C (ground value 1): 10, Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0): 9, Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1): 8, Land Flock 2 face-down on C (ground value 1): 7, Land Flock 3 face-down on C (ground value 1): 6, Land Flock 4 face-down on W3 (ground value 5): 3, Land Flock 5 face-down on W3 (ground value 5): 3, Land Flock 1 face-down on C (ground value 1): 2, Land Flock 2 face-down on W3 (ground value 5): 2, Land Flock 3 face-down on E2 (ground value 3): 1

## Critical moments (largest value swings), with the mover's view
### game 9011, ply 20, player 1: swing +1.81 (vs_opponent_view)
Situation:
You are Player 1. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [0] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [2] sum 2, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 1 face-down
  E2(value 3): yours [1] sum 1, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [4]. Your Gusts: 0x(+1), 0x(-1).
Opponent: 1 Flocks in hand; values not yet revealed [1, 5] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: E2 (wins there count double at the end).
Public scores: you 4, opponent 2. Your Nest bonus so far: 3.
Last turn: C scored by you (you 5 vs opponent 4).
Chosen: Land Flock 4 face-down on W3 (ground value 5) (root value 1.0). Top alternatives: Land Flock 4 face-down on W3 (ground value 5) (v=1.0, n=250); Land Flock 4 face-down on W2 (ground value 3) (v=1.0, n=250); Land Flock 4 face-down on C (ground value 1) (v=1.0, n=250); Land Flock 4 face-down on W1 (ground value 2) (v=1.0, n=249)

### game 9011, ply 16, player 0: swing +1.73 (vs_opponent_view)
Situation:
You are Player 0. Swing 5 of 6, heading East (destination grounds C, E1, E2, E3); start player: you; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 1 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 1 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [1] sum 1, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 1 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [4, 5]. Your Gusts: 1x(+1), 0x(-1).
Opponent: 2 Flocks in hand; values not yet revealed [0, 1, 2, 4, 5] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 2, opponent 3. Your Nest bonus so far: 2.
Last turn: C scored by you (you 3 vs opponent 0).
Chosen: Land Flock 4 face-down on C (ground value 1) (root value 0.782). Top alternatives: Land Flock 4 face-down on C (ground value 1) (v=0.914, n=421); Land Flock 5 face-down on C (ground value 1) (v=0.907, n=388); Land Flock 4 face-down on E3 (ground value 5) (v=0.444, n=54); Land Flock 4 face-down on E1 (ground value 2) (v=0.364, n=44)

### game 9011, ply 21, player 0: swing +1.68 (vs_opponent_view)
Situation:
You are Player 0. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: opponent; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 2 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 1 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [1] sum 1, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 1 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [5]. Your Gusts: 0x(+1), 0x(-1).
Opponent: 0 Flocks in hand; values not yet revealed [0, 1, 2, 4] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 2, opponent 4. Your Nest bonus so far: 2.
Last turn: C scored by opponent (you 4 vs opponent 5).
Chosen: Land Flock 5 face-down on C (ground value 1) (root value 0.678). Top alternatives: Land Flock 5 face-down on C (ground value 1) (v=0.719, n=975); Land Flock 5 face-down on W3 (ground value 5) (v=-1.0, n=8); Land Flock 5 face-down on W2 (ground value 3) (v=-1.0, n=8); Land Flock 5 face-down on W1 (ground value 2) (v=-1.0, n=8)

### game 9011, ply 18, player 0: swing +1.61 (vs_opponent_view)
Situation:
You are Player 0. Swing 5 of 6, heading East (destination grounds C, E1, E2, E3); start player: you; step: Gust.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 1 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 1 face-down
  C(value 1): yours [4] sum 4, opponent 1 face-down
  E1(value 2): yours [1] sum 1, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 1 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [5]. Your Gusts: 1x(+1), 0x(-1).
Opponent: 1 Flocks in hand; values not yet revealed [0, 1, 2, 4, 5] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 2, opponent 3. Your Nest bonus so far: 2.
Last turn: C scored by you (you 3 vs opponent 0).
Chosen: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (root value 0.808). Top alternatives: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (v=0.832, n=630); Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.767, n=369)

### game 9011, ply 15, player 0: swing +1.59 (vs_opponent_view)
Situation:
You are Player 0. Swing 4 of 6, heading West (destination grounds W3, W2, W1, C); start player: opponent; step: Gust.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 1 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 1 face-down
  C(value 1): yours [3] sum 3, opponent 0 face-down
  E1(value 2): yours [1] sum 1, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 1 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [4, 5]. Your Gusts: 1x(+1), 0x(-1).
Opponent: 2 Flocks in hand; values not yet revealed [0, 1, 2, 4, 5] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 1, opponent 3. Your Nest bonus so far: 1.
Last turn: C scored by you (you 2 vs opponent 0).
The start player has already chosen a Gust secretly (unknown to you).
Chosen: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (root value 0.648). Top alternatives: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.65, n=515); Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (v=0.645, n=484)

### game 9011, ply 17, player 1: swing +1.59 (vs_opponent_view)
Situation:
You are Player 1. Swing 5 of 6, heading East (destination grounds C, E1, E2, E3); start player: opponent; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [0] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [2] sum 2, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 1 face-down
  E2(value 3): yours [1] sum 1, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [4, 5]. Your Gusts: 0x(+1), 0x(-1).
Opponent: 1 Flocks in hand; values not yet revealed [1, 4, 5] (spread over their hand and face-down Flocks). Opponent Gusts: 1x(+1), 0x(-1).
Your secret Nest: E2 (wins there count double at the end).
Public scores: you 3, opponent 2. Your Nest bonus so far: 3.
Last turn: C scored by opponent (you 0 vs opponent 3).
Chosen: Land Flock 5 face-down on C (ground value 1) (root value 0.804). Top alternatives: Land Flock 5 face-down on C (ground value 1) (v=0.959, n=296); Land Flock 4 face-down on C (ground value 1) (v=0.816, n=141); Land Flock 4 face-down on E2 (ground value 3) (v=0.798, n=129); Land Flock 5 face-down on E2 (ground value 3) (v=0.717, n=99)

### game 9006, ply 20, player 1: swing +1.58 (vs_opponent_view)
Situation:
You are Player 1. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 1 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [2] sum 2, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 1 face-down
  E3(value 5): yours [1] sum 1, opponent 0 face-down
Your hand: Flocks [5]. Your Gusts: 1x(+1), 0x(-1).
Opponent: 1 Flocks in hand; values not yet revealed [0, 3, 5] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: W1 (wins there count double at the end).
Public scores: you 1, opponent 1. Your Nest bonus so far: 0.
Last turn: C scored by you (you 3 vs opponent 2).
Chosen: Land Flock 5 face-down on C (ground value 1) (root value 0.868). Top alternatives: Land Flock 5 face-down on C (ground value 1) (v=0.926, n=946); Land Flock 5 face-down on W2 (ground value 3) (v=0.0, n=24); Land Flock 5 face-down on W1 (ground value 2) (v=-0.091, n=22); Land Flock 5 face-down on W3 (ground value 5) (v=-1.0, n=7)

### game 9003, ply 20, player 1: swing +1.56 (vs_opponent_view)
Situation:
You are Player 1. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 1 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [3] sum 3, opponent 0 face-down
Your hand: Flocks [2]. Your Gusts: 0x(+1), 0x(-1).
Opponent: 1 Flocks in hand; values not yet revealed [0, 2] (spread over their hand and face-down Flocks). Opponent Gusts: 1x(+1), 0x(-1).
Your secret Nest: E3 (wins there count double at the end).
Public scores: you 2, opponent 2. Your Nest bonus so far: 0.
Last turn: C scored by you (you 4 vs opponent 1).
Chosen: Land Flock 2 face-down on C (ground value 1) (root value 0.564). Top alternatives: Land Flock 2 face-down on C (ground value 1) (v=0.657, n=804); Land Flock 2 face-down on W1 (ground value 2) (v=0.262, n=84); Land Flock 2 face-down on W2 (ground value 3) (v=0.188, n=69); Land Flock 2 face-down on W3 (ground value 5) (v=0.0, n=42)

### game 9003, ply 21, player 0: swing +1.56 (vs_opponent_view)
Situation:
You are Player 0. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: opponent; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [0] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 1 face-down
Your hand: Flocks [2]. Your Gusts: 1x(+1), 0x(-1).
Opponent: 0 Flocks in hand; values not yet revealed [2, 3] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 2, opponent 2. Your Nest bonus so far: 2.
Last turn: C scored by opponent (you 1 vs opponent 4).
Chosen: Land Flock 2 face-down on W3 (ground value 5) (root value 1.0). Top alternatives: Land Flock 2 face-down on W3 (ground value 5) (v=1.0, n=250); Land Flock 2 face-down on W2 (ground value 3) (v=1.0, n=250); Land Flock 2 face-down on C (ground value 1) (v=1.0, n=250); Land Flock 2 face-down on W1 (ground value 2) (v=1.0, n=249)

### game 9003, ply 23, player 0: swing +1.56 (vs_opponent_view)
Situation:
You are Player 0. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: opponent; step: Gust.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [2] sum 2, opponent 0 face-down
  W2(value 3): yours [0] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 1 face-down
Your hand: Flocks []. Your Gusts: 1x(+1), 0x(-1).
Opponent: 0 Flocks in hand; values not yet revealed [2, 3] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 2, opponent 2. Your Nest bonus so far: 2.
Last turn: C scored by opponent (you 1 vs opponent 4).
The start player has already chosen a Gust secretly (unknown to you).
Chosen: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (root value 1.0). Top alternatives: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (v=1.0, n=500); Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=1.0, n=499)

### game 9011, ply 10, player 0: swing +1.52 (vs_opponent_view)
Situation:
You are Player 0. Swing 3 of 6, heading East (destination grounds C, E1, E2, E3); start player: you; step: Gust.
Amplitude A = 1; pendulum at W1. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 1 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [0,2] sum 2, opponent 0 face-down
  E1(value 2): yours [1] sum 1, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 1 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [3, 4, 5]. Your Gusts: 2x(+1), 0x(-1).
Opponent: 3 Flocks in hand; values not yet revealed [0, 1, 2, 4, 5] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 2x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 0, opponent 3. Your Nest bonus so far: 0.
Last turn: W1 scored by nobody (you 0 vs opponent 0).
Chosen: Gust +1 (if the other Gust is Pass: amplitude 1 -> turns at E1; possible amplitude range 0-2) (root value 0.538). Top alternatives: Gust +1 (if the other Gust is Pass: amplitude 1 -> turns at E1; possible amplitude range 0-2) (v=0.567, n=638); Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (v=0.485, n=361)

### game 9011, ply 12, player 1: swing +1.52 (vs_opponent_view)
Situation:
You are Player 1. Swing 4 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [0] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 1 face-down
  E2(value 3): yours [1] sum 1, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [2, 4, 5]. Your Gusts: 0x(+1), 1x(-1).
Opponent: 3 Flocks in hand; values not yet revealed [1, 3, 4, 5] (spread over their hand and face-down Flocks). Opponent Gusts: 1x(+1), 0x(-1).
Your secret Nest: E2 (wins there count double at the end).
Public scores: you 3, opponent 1. Your Nest bonus so far: 3.
Last turn: C scored by opponent (you 0 vs opponent 2).
Chosen: Land Flock 2 face-down on W1 (ground value 2) (root value 0.984). Top alternatives: Land Flock 2 face-down on W1 (ground value 2) (v=1.0, n=88); Land Flock 2 face-down on C (ground value 1) (v=1.0, n=88); Land Flock 4 face-down on W2 (ground value 3) (v=1.0, n=88); Land Flock 4 face-down on C (ground value 1) (v=1.0, n=88)

### game 9011, ply 11, player 1: swing +1.50 (vs_opponent_view)
Situation:
You are Player 1. Swing 3 of 6, heading East (destination grounds C, E1, E2, E3); start player: opponent; step: Gust.
Amplitude A = 1; pendulum at W1. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [0] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 2 face-down
  E1(value 2): yours [] sum 0, opponent 1 face-down
  E2(value 3): yours [1] sum 1, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [2, 4, 5]. Your Gusts: 0x(+1), 2x(-1).
Opponent: 3 Flocks in hand; values not yet revealed [0, 1, 2, 3, 4, 5] (spread over their hand and face-down Flocks). Opponent Gusts: 1x(+1), 0x(-1).
Your secret Nest: E2 (wins there count double at the end).
Public scores: you 3, opponent 0. Your Nest bonus so far: 3.
Last turn: W1 scored by nobody (you 0 vs opponent 0).
The start player has already chosen a Gust secretly (unknown to you).
Chosen: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (root value 0.962). Top alternatives: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.984, n=607); Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (v=0.929, n=392)

### game 9002, ply 20, player 1: swing +1.46 (vs_opponent_view)
Situation:
You are Player 1. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 1 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [1] sum 1, opponent 0 face-down
Your hand: Flocks [4]. Your Gusts: 0x(+1), 1x(-1).
Opponent: 1 Flocks in hand; values not yet revealed [2, 4] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 2, opponent 4. Your Nest bonus so far: 2.
Last turn: C scored by you (you 5 vs opponent 3).
Chosen: Land Flock 4 face-down on C (ground value 1) (root value 0.612). Top alternatives: Land Flock 4 face-down on C (ground value 1) (v=0.669, n=948); Land Flock 4 face-down on W1 (ground value 2) (v=-0.304, n=23); Land Flock 4 face-down on W3 (ground value 5) (v=-0.571, n=14); Land Flock 4 face-down on W2 (ground value 3) (v=-0.571, n=14)

### game 9002, ply 22, player 1: swing +1.45 (vs_opponent_view)
Situation:
You are Player 1. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Gust.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 1 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [4] sum 4, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [1] sum 1, opponent 0 face-down
Your hand: Flocks []. Your Gusts: 0x(+1), 1x(-1).
Opponent: 0 Flocks in hand; values not yet revealed [2, 4] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 2, opponent 4. Your Nest bonus so far: 2.
Last turn: C scored by you (you 5 vs opponent 3).
Chosen: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (root value 0.698). Top alternatives: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.704, n=513); Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.691, n=486)

### game 9011, ply 13, player 0: swing +1.42 (vs_opponent_view)
Situation:
You are Player 0. Swing 4 of 6, heading West (destination grounds W3, W2, W1, C); start player: opponent; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 1 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 1 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [1] sum 1, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 1 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [3, 4, 5]. Your Gusts: 1x(+1), 0x(-1).
Opponent: 2 Flocks in hand; values not yet revealed [0, 1, 2, 4, 5] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 1x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 1, opponent 3. Your Nest bonus so far: 1.
Last turn: C scored by you (you 2 vs opponent 0).
Chosen: Land Flock 3 face-down on C (ground value 1) (root value 0.439). Top alternatives: Land Flock 3 face-down on C (ground value 1) (v=0.668, n=235); Land Flock 4 face-down on C (ground value 1) (v=0.469, n=98); Land Flock 3 face-down on W2 (ground value 3) (v=0.458, n=96); Land Flock 3 face-down on W3 (ground value 5) (v=0.387, n=75)

### game 9011, ply 4, player 1: swing +1.39 (vs_opponent_view)
Situation:
You are Player 1. Swing 2 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 2; pendulum at E2. Without any Gusts this swing turns at W1 (A -> 1).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [0, 1, 2, 4, 5]. Your Gusts: 1x(+1), 2x(-1).
Opponent: 5 Flocks in hand; values not yet revealed [0, 1, 2, 3, 4, 5] (spread over their hand and face-down Flocks). Opponent Gusts: 2x(+1), 1x(-1).
Your secret Nest: E2 (wins there count double at the end).
Public scores: you 3, opponent 0. Your Nest bonus so far: 3.
Last turn: E2 scored by you (you 3 vs opponent 0).
Chosen: Land Flock 0 face-down on W3 (ground value 5) (root value 0.906). Top alternatives: Land Flock 0 face-down on W3 (ground value 5) (v=0.969, n=64); Land Flock 0 face-down on C (ground value 1) (v=0.966, n=59); Land Flock 2 face-down on W1 (ground value 2) (v=0.966, n=59); Land Flock 4 face-down on W2 (ground value 3) (v=0.966, n=59)

### game 9011, ply 14, player 1: swing +1.38 (vs_opponent_view)
Situation:
You are Player 1. Swing 4 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Gust.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [0] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 0 face-down
  W1(value 2): yours [2] sum 2, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 1 face-down
  E2(value 3): yours [1] sum 1, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 0 face-down
Your hand: Flocks [4, 5]. Your Gusts: 0x(+1), 1x(-1).
Opponent: 2 Flocks in hand; values not yet revealed [1, 3, 4, 5] (spread over their hand and face-down Flocks). Opponent Gusts: 1x(+1), 0x(-1).
Your secret Nest: E2 (wins there count double at the end).
Public scores: you 3, opponent 1. Your Nest bonus so far: 3.
Last turn: C scored by opponent (you 0 vs opponent 2).
Chosen: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (root value 0.944). Top alternatives: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.957, n=557); Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.928, n=442)

### game 9002, ply 21, player 0: swing +1.36 (vs_opponent_view)
Situation:
You are Player 0. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: opponent; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [4] sum 4, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 1 face-down
Your hand: Flocks [2]. Your Gusts: 0x(+1), 0x(-1).
Opponent: 0 Flocks in hand; values not yet revealed [1, 4] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 1x(-1).
Your secret Nest: W2 (wins there count double at the end).
Public scores: you 4, opponent 2. Your Nest bonus so far: 0.
Last turn: C scored by opponent (you 3 vs opponent 5).
Chosen: Land Flock 2 face-down on C (ground value 1) (root value 0.748). Top alternatives: Land Flock 2 face-down on C (ground value 1) (v=0.83, n=471); Land Flock 2 face-down on W2 (ground value 3) (v=0.717, n=226); Land Flock 2 face-down on W3 (ground value 5) (v=0.693, n=202); Land Flock 2 face-down on W1 (ground value 2) (v=0.54, n=100)

### game 9003, ply 16, player 0: swing +1.34 (vs_opponent_view)
Situation:
You are Player 0. Swing 5 of 6, heading East (destination grounds C, E1, E2, E3); start player: you; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [0] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 1 face-down
Your hand: Flocks [1, 2]. Your Gusts: 2x(+1), 0x(-1).
Opponent: 2 Flocks in hand; values not yet revealed [2, 3, 4] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 2, opponent 1. Your Nest bonus so far: 2.
Last turn: C scored by you (you 3 vs opponent 1).
Chosen: Land Flock 1 face-down on C (ground value 1) (root value 1.0). Top alternatives: Land Flock 1 face-down on C (ground value 1) (v=1.0, n=125); Land Flock 1 face-down on E2 (ground value 3) (v=1.0, n=125); Land Flock 1 face-down on E3 (ground value 5) (v=1.0, n=125); Land Flock 2 face-down on C (ground value 1) (v=1.0, n=125)

### game 9003, ply 17, player 1: swing +1.29 (vs_opponent_view)
Situation:
You are Player 1. Swing 5 of 6, heading East (destination grounds C, E1, E2, E3); start player: opponent; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 1 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [3] sum 3, opponent 0 face-down
Your hand: Flocks [2, 4]. Your Gusts: 0x(+1), 0x(-1).
Opponent: 1 Flocks in hand; values not yet revealed [0, 1, 2] (spread over their hand and face-down Flocks). Opponent Gusts: 2x(+1), 0x(-1).
Your secret Nest: E3 (wins there count double at the end).
Public scores: you 1, opponent 2. Your Nest bonus so far: 0.
Last turn: C scored by opponent (you 1 vs opponent 3).
Chosen: Land Flock 4 face-down on C (ground value 1) (root value 0.293). Top alternatives: Land Flock 4 face-down on C (ground value 1) (v=0.449, n=726); Land Flock 2 face-down on C (ground value 1) (v=0.203, n=158); Land Flock 2 face-down on E1 (ground value 2) (v=-0.333, n=30); Land Flock 2 face-down on E2 (ground value 3) (v=-0.478, n=23)

### game 9003, ply 18, player 0: swing +1.29 (vs_opponent_view)
Situation:
You are Player 0. Swing 5 of 6, heading East (destination grounds C, E1, E2, E3); start player: you; step: Gust.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [0] sum 0, opponent 0 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [1] sum 1, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [] sum 0, opponent 1 face-down
Your hand: Flocks [2]. Your Gusts: 2x(+1), 0x(-1).
Opponent: 1 Flocks in hand; values not yet revealed [2, 3, 4] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 2, opponent 1. Your Nest bonus so far: 2.
Last turn: C scored by you (you 3 vs opponent 1).
Chosen: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (root value 1.0). Top alternatives: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (v=1.0, n=500); Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=1.0, n=499)

### game 9002, ply 19, player 1: swing +1.29 (vs_opponent_view)
Situation:
You are Player 1. Swing 5 of 6, heading East (destination grounds C, E1, E2, E3); start player: opponent; step: Gust.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 1 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [5] sum 5, opponent 1 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [1] sum 1, opponent 0 face-down
Your hand: Flocks [4]. Your Gusts: 0x(+1), 1x(-1).
Opponent: 1 Flocks in hand; values not yet revealed [2, 3, 4] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: C (wins there count double at the end).
Public scores: you 1, opponent 4. Your Nest bonus so far: 1.
Last turn: C scored by opponent (you 2 vs opponent 5).
The start player has already chosen a Gust secretly (unknown to you).
Chosen: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (root value 0.441). Top alternatives: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.482, n=908); Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.033, n=91)

### game 9003, ply 12, player 1: swing +1.24 (vs_opponent_view)
Situation:
You are Player 1. Swing 4 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Land.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 1 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [] sum 0, opponent 0 face-down
  E1(value 2): yours [] sum 0, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 0 face-down
  E3(value 5): yours [3] sum 3, opponent 0 face-down
Your hand: Flocks [1, 2, 4]. Your Gusts: 0x(+1), 1x(-1).
Opponent: 3 Flocks in hand; values not yet revealed [0, 1, 2, 3] (spread over their hand and face-down Flocks). Opponent Gusts: 2x(+1), 0x(-1).
Your secret Nest: E3 (wins there count double at the end).
Public scores: you 1, opponent 1. Your Nest bonus so far: 0.
Last turn: C scored by you (you 5 vs opponent 4).
Chosen: Land Flock 1 face-down on C (ground value 1) (root value 0.443). Top alternatives: Land Flock 1 face-down on C (ground value 1) (v=0.676, n=284); Land Flock 2 face-down on C (ground value 1) (v=0.532, n=141); Land Flock 1 face-down on W1 (ground value 2) (v=0.487, n=117); Land Flock 1 face-down on W2 (ground value 3) (v=0.462, n=104)

### game 9006, ply 22, player 1: swing +1.20 (vs_opponent_view)
Situation:
You are Player 1. Swing 6 of 6, heading West (destination grounds W3, W2, W1, C); start player: you; step: Gust.
Amplitude A = 0; pendulum at C. Without any Gusts this swing turns at C (A -> 0).
Board:
  W3(value 5): yours [] sum 0, opponent 0 face-down
  W2(value 3): yours [] sum 0, opponent 1 face-down
  W1(value 2): yours [] sum 0, opponent 0 face-down
  C(value 1): yours [5] sum 5, opponent 1 face-down
  E1(value 2): yours [2] sum 2, opponent 0 face-down
  E2(value 3): yours [] sum 0, opponent 1 face-down
  E3(value 5): yours [1] sum 1, opponent 0 face-down
Your hand: Flocks []. Your Gusts: 1x(+1), 0x(-1).
Opponent: 0 Flocks in hand; values not yet revealed [0, 3, 5] (spread over their hand and face-down Flocks). Opponent Gusts: 0x(+1), 0x(-1).
Your secret Nest: W1 (wins there count double at the end).
Public scores: you 1, opponent 1. Your Nest bonus so far: 0.
Last turn: C scored by you (you 3 vs opponent 2).
Chosen: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (root value 0.89). Top alternatives: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1) (v=0.901, n=547); Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0) (v=0.876, n=452)

## Example complete games (move list with values)
### game 9000 result [-1.0, 1.0]
 0 P0: Land Flock 0 face-down on E2 (ground value 3)  (v=-0.057)
 1 P1: Land Flock 2 face-down on E1 (ground value 2)  (v=-0.056)
 2 P0: Gust +1 (if the other Gust is Pass: amplitude 3 -> turns at E3; possible amplitude range 2-3)  (v=0.351)
 3 P1: Pass (if the other Gust is Pass: amplitude 2 -> turns at E2; possible amplitude range 1-3)  (v=0.151)
 4 P1: Land Flock 1 face-down on W2 (ground value 3)  (v=0.329)
 5 P0: Land Flock 1 face-down on W1 (ground value 2)  (v=0.269)
 6 P1: Gust +1 (if the other Gust is Pass: amplitude 3 -> turns at W3; possible amplitude range 2-3)  (v=0.678)
 7 P0: Gust -1 (if the other Gust is Pass: amplitude 1 -> turns at W1; possible amplitude range 0-2)  (v=0.219)
 8 P0: Land Flock 5 face-down on C (ground value 1)  (v=-0.626)
 9 P1: Land Flock 0 face-down on E2 (ground value 3)  (v=0.922)
10 P0: Pass (if the other Gust is Pass: amplitude 1 -> turns at E1; possible amplitude range 0-2)  (v=-0.572)
11 P1: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=0.798)
12 P1: Land Flock 5 face-down on C (ground value 1)  (v=0.866)
13 P0: Land Flock 3 face-down on C (ground value 1)  (v=-0.808)
14 P1: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=0.946)
15 P0: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=-0.532)
16 P0: Land Flock 2 face-down on C (ground value 1)  (v=-1.0)
17 P1: Land Flock 3 face-down on E2 (ground value 3)  (v=0.914)
18 P0: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=-1.0)
19 P1: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=0.748)
20 P1: Land Flock 4 face-down on C (ground value 1)  (v=0.794)
21 P0: Land Flock 4 face-down on W3 (ground value 5)  (v=-1.0)
22 P1: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=1.0)
23 P0: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=-1.0)
Final position:
history=[2, 4, 5, 18, 43, 42, 8, 9, 43, 44, 38, 5, 42, 44, 38, 24, 42, 43, 17, 26, 42, 44, 31, 28, 42, 42]
P0 view:
Game over. Final scores (with Nest bonus): you 2, opponent 5. Your Nest W1, opponent Nest E1.
P1 view:
Game over. Final scores (with Nest bonus): you 5, opponent 2. Your Nest E1, opponent Nest W1.

### game 9001 result [-1.0, 1.0]
 0 P0: Land Flock 2 face-down on E2 (ground value 3)  (v=-0.13)
 1 P1: Land Flock 2 face-down on E3 (ground value 5)  (v=-0.169)
 2 P0: Gust -1 (if the other Gust is Pass: amplitude 1 -> turns at E1; possible amplitude range 0-2)  (v=0.164)
 3 P1: Gust +1 (if the other Gust is Pass: amplitude 3 -> turns at E3; possible amplitude range 2-3)  (v=0.221)
 4 P1: Land Flock 1 face-down on W1 (ground value 2)  (v=-0.822)
 5 P0: Land Flock 5 face-down on C (ground value 1)  (v=0.722)
 6 P1: Gust +1 (if the other Gust is Pass: amplitude 2 -> turns at W2; possible amplitude range 1-3)  (v=-0.62)
 7 P0: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=0.65)
 8 P0: Land Flock 0 face-down on C (ground value 1)  (v=0.323)
 9 P1: Land Flock 0 face-down on E1 (ground value 2)  (v=-0.015)
10 P0: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=0.518)
11 P1: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=0.089)
12 P1: Land Flock 3 face-down on C (ground value 1)  (v=0.375)
13 P0: Land Flock 4 face-down on C (ground value 1)  (v=0.315)
14 P1: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=0.281)
15 P0: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=0.485)
16 P0: Land Flock 1 face-down on C (ground value 1)  (v=0.814)
17 P1: Land Flock 5 face-down on C (ground value 1)  (v=-0.033)
18 P0: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=0.796)
19 P1: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=0.109)
20 P1: Land Flock 4 face-down on C (ground value 1)  (v=0.303)
21 P0: Land Flock 3 face-down on C (ground value 1)  (v=0.654)
22 P1: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=None)
23 P0: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=None)
Final position:
history=[0, 2, 19, 20, 44, 43, 9, 38, 43, 44, 3, 4, 42, 42, 24, 31, 44, 43, 10, 38, 43, 44, 31, 24, 42, 42]
P0 view:
Game over. Final scores (with Nest bonus): you 5, opponent 6. Your Nest W3, opponent Nest W1.
P1 view:
Game over. Final scores (with Nest bonus): you 6, opponent 5. Your Nest W1, opponent Nest W3.

### game 9002 result [-1.0, 1.0]
 0 P0: Land Flock 1 face-down on E2 (ground value 3)  (v=-0.074)
 1 P1: Land Flock 1 face-down on E3 (ground value 5)  (v=0.191)
 2 P0: Gust -1 (if the other Gust is Pass: amplitude 1 -> turns at E1; possible amplitude range 0-2)  (v=0.219)
 3 P1: Gust +1 (if the other Gust is Pass: amplitude 3 -> turns at E3; possible amplitude range 2-3)  (v=0.339)
 4 P1: Land Flock 0 face-down on C (ground value 1)  (v=-0.493)
 5 P0: Land Flock 4 face-down on W2 (ground value 3)  (v=0.746)
 6 P1: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=-0.291)
 7 P0: Gust +1 (if the other Gust is Pass: amplitude 2 -> turns at W2; possible amplitude range 1-3)  (v=0.728)
 8 P0: Land Flock 0 face-down on C (ground value 1)  (v=0.628)
 9 P1: Land Flock 3 face-down on C (ground value 1)  (v=-0.377)
10 P0: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=0.826)
11 P1: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=-0.395)
12 P1: Land Flock 2 face-down on C (ground value 1)  (v=0.177)
13 P0: Land Flock 5 face-down on C (ground value 1)  (v=0.514)
14 P1: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=0.077)
15 P0: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=0.716)
16 P0: Land Flock 3 face-down on C (ground value 1)  (v=0.836)
17 P1: Land Flock 5 face-down on C (ground value 1)  (v=0.323)
18 P0: Gust +1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-1)  (v=0.848)
19 P1: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=0.441)
20 P1: Land Flock 4 face-down on C (ground value 1)  (v=0.612)
21 P0: Land Flock 2 face-down on C (ground value 1)  (v=0.748)
22 P1: Gust -1 (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=0.698)
23 P0: Pass (if the other Gust is Pass: amplitude 0 -> turns at C; possible amplitude range 0-0)  (v=None)
Final position:
history=[1, 3, 12, 13, 44, 43, 3, 29, 44, 43, 3, 24, 44, 42, 17, 38, 43, 42, 24, 38, 43, 42, 31, 17, 44, 42]
P0 view:
Game over. Final scores (with Nest bonus): you 4, opponent 6. Your Nest W2, opponent Nest C.
P1 view:
Game over. Final scores (with Nest bonus): you 6, opponent 4. Your Nest C, opponent Nest W2.

