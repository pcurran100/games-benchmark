# Firn Line

(Players are Player 0 and Player 1. Player 0 moves first in round 1, Player 1 in round 2.)

## Board
- A 5x5 grid of stations (r,c), r,c = 0..4, row 0 at the top. Adjacent stations are joined by 40 edges.
- **Mirror:** station (r,c) mirrors to (4-r,4-c). Each edge and its mirror edge form a **pair** (20 pairs).
- The 4 **corner pairs** (the 8 edges touching a corner station) are always Firm, and everyone knows it.
- The other 16 pairs are numbered 1-16. Each is secretly **Hollow** (5 pairs) or **Firm** (11 pairs). Both edges of a pair share the grade. Grades never change during the game.

## Setup
5 of the 16 pairs are chosen at random to be Hollow. Each player then privately learns the grades of 3 random pairs (a **survey**). The surveys are independent and may overlap.

## Two rounds
- **Round 1:** Player 0 camp (0,0), Player 1 camp (4,4). Beacons: (2,2)=5; (0,4)=4, (4,0)=4; (1,3)=3, (3,1)=3; (1,2)=2, (3,2)=2. Player 0 moves first.
- **Round 2:** the board is cleared (ropes, collapses and flags removed; grades unchanged). Player 0 camp (0,4), Player 1 camp (4,0). Beacons: (2,2)=6; (0,0)=4, (4,4)=4; (1,1)=3, (3,3)=3; (2,1)=2, (2,3)=2. Player 1 moves first. Before it starts, each player privately learns the grades of 2 more random pairs that were not revealed in round 1 and that the player does not already know (fewer if fewer exist). How many each player gets is announced.
- In each round each player has 14 rope and 2 probes, except that the player who moves second that round has 3 probes.

## A turn
Players alternate. On your turn choose one:
- **Rope** (costs 1 rope). This takes two decisions: first pick a start station, then a direction (up, right, down, left). The start station must be your camp, any beacon, or an endpoint of one of your ropes. The edge must be intact and unclaimed, and must not touch the opponent's camp. Its grade is revealed to both players:
  - *Firm:* you claim the edge (it becomes your rope).
  - *Hollow:* the edge and its mirror both collapse and are unusable for the rest of the round.
- **Probe** (costs 1 probe). Two decisions: choose Probe, then name a pair (1-16) whose two edges are both intact and unclaimed. You privately learn its grade. The opponent sees which pair you named, not the result.
- **Pass.** Always allowed (forced if nothing else is legal).

## Flags
After you claim an edge, every unflagged beacon of this round that is now connected to your camp through your own ropes gets your flag. Flags last until the round ends. Stations are shared, but only your own ropes connect for you.

## Round end and scoring
A round ends as soon as all 7 beacons are flagged, or after two consecutive passes. Your round score is the total value of your flagged beacons (round totals are 23 and 24). After round 2 the higher combined score wins. On a tie, the player with more unused rope over both rounds wins. If that is also tied, the game is a draw.

## Information
- Public: every completed action (including which pair was probed), revealed grades, ropes, collapses, flags, rope and probe counts.
- Private: your surveys and your probe results.
- The board display shows only the current round. Round-1 reveals, scores and unused rope, your survey and probe results, and the opponent's probe targets are not displayed later; you must remember them from the game log.
