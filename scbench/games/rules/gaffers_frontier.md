# Gaffer's Frontier

Players: Player 0 (places first) and Player 1. Same-colour tiles that touch fuse into vessels; each vessel goes to whoever put more value into it.

## Components
- 5x5 grid, columns A-E, rows 1-5. Row 1 is Player 0's home row, row 5 is Player 1's home row.
- Each player has a private bag of 12 tiles: 3 colours (Amber, Cobalt, Verdant) x values 1-4, one tile of each. Both sets are identical and publicly known.

## Setup
Each player draws 4 random tiles from their own bag into a hidden hand (Player 0 first).

## Turn order
Exactly 20 placements, in this fixed order of players:
0 1 1 0  1 0 0 1  1 0 0 1  0 1 1 0  1 0 0 1.
Each player places 10 tiles.

## A placement (two decisions)
1. **Pick a tile** from your hand (the opponent does not see which).
2. **Choose a cell and a mode:**
   - **Blow:** place the tile face-down, hot, with heat 2. Legal on an empty cell in your home row, or an empty cell orthogonally adjacent to one of your own tiles (hot or not).
   - **Cast:** place the tile face-up; its colour and value are public at once. Legal on an empty cell in your home row, or an empty cell orthogonally adjacent to any tile (either owner).
   - (If neither is possible, Cast is legal on any empty cell.)
Then, if your bag is not empty, you draw 1 tile (only you see it; the opponent is told you drew).

## Cooling
After each placement, every hot tile of the *other* player loses 1 heat. At heat 0 the tile turns face-up and everyone sees it. So a blown tile stays hidden through exactly two opponent placements. Tile ownership is always public.

## Vessels and scoring
After the 20th placement all remaining hot tiles are revealed. Every maximal orthogonally connected group of 2 or more same-colour tiles is a vessel; it may mix both players' tiles. Single tiles score nothing. For each vessel:
- Sum each player's tile values in it. The higher sum wins the vessel; equal sums mean nobody wins it.
- The winner scores 1 point per tile in the vessel, plus 2 more if the vessel contains a cell in the opponent's home row (frontier bonus).

Higher total score wins. Tie-breaks, in order: more vessels won; then the higher best single-vessel score (the most points from one vessel). If still tied, the game is a draw.

## Information
You always see the board, every tile's owner, the face of every cooled or cast tile, the heat of every hot tile, and the opponent's hand and bag sizes. You do not see the opponent's hand, their draws, or the faces of their hot tiles. The opponent's unseen tiles are their full set minus their face-up tiles.

## End
The game ends after exactly 20 placements (40 decisions). Each player keeps 2 unplaced tiles.
