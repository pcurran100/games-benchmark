# Lamplight Ledger

(In this implementation the players are numbered Player 0, who moves first, and Player 1.)

## Components
- 15 cargo tiles: 3 colours (Amber, Blue, Crimson) × values {-2, 1, 2, 3, 4}.
- 3 charter cards, one per colour.
- A ring of 7 slots around a lighthouse, and one beam pointer.
- Two ledgers, each with 4 numbered positions (0-3).

## Rules
**Setup.** Shuffle the tiles. Deal each player 4 tiles face-down into ledger positions 0-3. Each player looks only at their own ledger. Place the other 7 tiles face-down in ring slots 0-6. Shuffle the charters, deal one secretly to each player, and set the third aside unseen. The beam starts pointing between slot 6 and slot 0, so a step of 1 lights slot 0. Player 0 moves first.

**Turn structure.** Players alternate turns until each has taken exactly 10 turns (20 turns in total). A turn has two decisions:
1. **Sweep:** move the beam 1, 2 or 3 slots clockwise. The tile in the lit slot is *illuminated*. If it is face-down, only the active player looks at it.
2. **Log:** choose one of these:
   - **Hold course:** do nothing. The tile stays as it is, so a face-down tile stays face-down.
   - **Swap i** (i = 0-3): take the lit tile into ledger position i, where it is hidden from the opponent. The tile that was in position i goes into the lit slot **face-up**.

**Actions.** The Sweep has 3 legal actions. The Log has 5 legal actions: Hold, or Swap 0-3. The ring always holds 7 tiles and each ledger always holds 4.

**Information.** Both players see:
- every face-up ring tile
- the beam position
- the full action history: every step, every Hold, and every Swap with its ledger position.

Each player also privately knows:
- their own charter and ledger
- every face-down tile they have illuminated. A face-down tile never moves until someone swaps it out, so this knowledge stays valid.

Players therefore also know the exact contents of any opponent ledger position that received a tile they had seen, either a face-up tile or one they had privately illuminated.

**Scoring and end.** After turn 20, reveal everything. For each colour, add up each player's ledger values in that colour. The player with the strictly higher sum **wins the colour**. A tie, including 0-0, means nobody wins it. Winning a colour scores 1 point, or **2 points if it matches your own charter**. The player with more points wins. If points are tied, the higher total ledger value wins. If that is also tied, the game is a draw.
