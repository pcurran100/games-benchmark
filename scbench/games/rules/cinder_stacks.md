# Cinder Stacks

Two players: Player 0 (moves first) and Player 1.

## Board
A 5x5 grid of archive rooms: columns A-E (left to right), rows 1-5 (top to bottom). The centre room C3 starts burnt. The 8 rooms around C3 (B2 C2 D2 B3 D3 B4 C4 D4, diagonals included) are the **Inner ring**, worth 2 points each. The 16 border rooms are the **Outer ring**, worth 1 point each.

## Setup
Each player is secretly dealt 2 Inner and 2 Outer rooms (no room is dealt twice): their **catalog**, worth 6 points in total. The other 16 rooms belong to nobody. Player 0 has 5 salvage tokens; Player 1 has 6 (compensation for moving second).

## Frontier
A room is on the frontier if it is neither burnt nor salvaged and is orthogonally adjacent (up/down/left/right) to a burnt room. Fire spreads only orthogonally, so the diagonal Inner rooms (B2, D2, B4, D4) are not on the frontier at the start.

## Turns
Players alternate. On your turn you take exactly one action on a frontier room X:
- **Ignite X:** X burns. If X is in a catalog, its owner immediately announces "Lost X" (everyone learns it was theirs). Otherwise nothing is announced.
- **Salvage X:** only if you have a token left. Spend 1 token; X is salvaged forever: it can never burn and fire cannot spread through it. Nothing is revealed about who owns it.

Ignite is always available, so turns are never skipped.

## Information
Everything on the board is public: burnt rooms, salvaged rooms and who salvaged them, token counts, and every "Lost" announcement. You see only your own catalog. A burnt room with no announcement belongs to nobody.

## End
The game ends as soon as the frontier is empty at the start of a turn (every reachable room is burnt or salvaged). Each turn removes one room from play, so there are at most 24 turns. Rooms walled off by salvages and never reached are not burnt.

## Scoring
All catalogs are revealed. Each player scores the points of their catalog rooms that are not burnt (salvaged by anyone, or never reached). Rooms the opponent salvaged still count for their owner. Higher score wins. On a tie, the player with more unused salvage tokens wins. If still tied, the player with less **smoke** wins. If still tied, Player 0 wins. There are no draws.

**Smoke:** for each of your unburnt catalog rooms, count the burnt rooms orthogonally adjacent to it, not counting C3. Your smoke is the total. (A burnt room next to two of your rooms counts twice.)

## Strategy notes
- Igniting a room puts its neighbours on the frontier, and your opponent moves next: igniting next to your own room invites them to burn it.
- **Forks:** you can protect only one room per turn, so an ignition that exposes two of the opponent's rooms at once usually wins one of them.
- Equal points are common, so smoke often decides: ignite next to rooms you think the opponent is protecting, and keep the fire away from your own.
- A salvage may be real protection, a wall that cuts the fire off from a region, or a bluff/tempo move. Tokens are few (5 or 6 for 4 rooms), so wasted tokens hurt; a player without tokens must ignite every turn, possibly opening a path to their own rooms.
