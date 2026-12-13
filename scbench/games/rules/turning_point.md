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
