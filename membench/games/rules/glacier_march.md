# Glacier March

Two players (Player 0 and Player 1) rope their way across the same glacier in {ROUNDS} rounds. The board is cleared after every round, but the ice underneath stays: what you learn early still matters later.

## The glacier
- A {N}x{N} grid of stations (r,c), r,c = 0..{M}, row 0 at the top. Neighbouring stations are joined by {EDGES} edges.
- Each edge has a **mirror** edge: station (r,c) mirrors to ({M}-r,{M}-c). An edge and its mirror form a **pair** and always share one grade.
- Edges touching a corner or the middle station of a side are always **Firm**. The other {PAIRS} pairs are numbered and are secretly **Hollow** ({HOLLOW} pairs) or **Firm** ({FIRM} pairs).
- **Quakes:** a quake names two pairs, and their ice changes places: each pair now has the grade the other had. The announcement is public; the grades are not revealed. {QUAKES} Nothing else ever changes a grade.

## Surveys (private)
Before round 1 each player learns the grades of {S0} random pairs, and before every later round (after the quakes) {S1} more. They are drawn from all pairs, so a survey may repeat something you know.

## A round
- The camps are a random corner or side middle for Player 0 and its mirror station for Player 1. Beacons: the centre ({MID},{MID}) is worth 5, and three mirrored pairs of random stations are worth 4, 3 and 2 each. Everything is announced.
- Each player has {ROPE} rope and {PROBES} probes per round. Player 0 moves first in odd rounds, Player 1 in even rounds.
- On your turn do one of these:
  - **Rope** a free edge that leads from your network (your camp and every station you have reached) to a station outside it. It may not touch the opponent's camp. This costs 1 rope and shows the edge's grade to both players. *Firm:* the edge is yours and you reach the new station. *Hollow:* the edge and its mirror collapse and are unusable for the rest of the round; your rope and turn are lost.
  - **Probe** a numbered edge you could rope now (costs 1 probe). Only you learn its grade. The opponent sees which edge you probed.
  - **Pass.**
- The first player to reach a beacon flags it and scores its value. An edge can be used by only one player; stations can be reached by both.
- The round ends when all beacons are flagged, after two consecutive passes, or when neither player can rope. A player without rope (or without an edge to rope) is skipped.

## Winning
The higher total over all rounds wins. Ties are broken by more unused rope over all rounds; otherwise the game is a draw.

## What you can see
The position shows only the current round's board, the scores and the rope and probes left. It does not show grades revealed in earlier rounds, your surveys, your probe results or past quakes. Those appear once, in the game log.
