# Tidepress

Two players: Player 0 (moves first) and Player 1.

## Components
- 24 type tiles: values 1-12, two copies of each. A placed tile shows its owner publicly; its value stays hidden until revealed.
- A bed of 23 slots (1-23), a press, and a tide (Rising / Falling).

## Setup
Shuffle the tiles. Deal 10 to each player as a private hand. The remaining 4 are set aside face-down, unseen by both players, and never used. The tide starts Rising and no line is open.

## Turn order
There are exactly 20 turns, in snake order: Player 0, Player 1, Player 1, Player 0, Player 0, Player 1, Player 1, Player 0, ... (turn t belongs to Player 0 if t mod 4 is 0 or 1, otherwise to Player 1). Each player takes 10 turns; Player 0 takes the first and the last turn.

## A turn (turn t)
1. **Set:** the active player places one tile from their hand face-down into an empty slot among t, t+1, t+2, t+3 (the "pool"). Slot t+3 is always empty, so a move always exists.
2. **Roll:** the press reveals slot t (see Printing). A tile set into slot t is therefore revealed immediately.

After turn 20, the press reveals slots 21, 22 and 23 in order (no placements), then the open line is printed.

## Printing (when a slot is revealed)
- If no line is open, a revealed tile starts a new line of length 1.
- Otherwise the tile **follows the tide** if it is strictly higher than the line's previous tile (tide Rising) or strictly lower (tide Falling). A following tile joins the line (length +1) and becomes its new last tile.
- A tile that does not follow (lower when Rising, higher when Falling, or equal) **breaks** the line: the owner of the line's last tile (the **crest**) scores points equal to the line's length, the tide flips, and the breaking tile starts a new line of length 1.
- An empty slot also breaks an open line: the crest scores the length and the tide flips, but no line is open until the next tile is revealed. An empty slot with no open line does nothing.
- At the end, the open line is printed and its crest scores its length.

Every placed tile ends up in exactly one line, so the two scores always total 20.

## Information
Both players see every slot's owner, every revealed value, the tide, the open line, the scores and hand sizes. Each player knows their own hand and the values of their own face-down tiles. The 4 set-aside tiles are never revealed.

## End and winner
The player with more points wins. If tied, the player who scored the single longest line wins. If that is also tied, the game is a draw.
