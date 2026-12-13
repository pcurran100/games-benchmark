# Gaffer's Frontier

## Pitch (2 sentences)
Two rival glassblowers push their workshops across a frontier, placing molten glass face-down while it is still hot. Once glass cools it shows its colour, and touching glass of one colour fuses into a shared vessel. Each vessel goes to whoever put the most value into it, so every placement is a gamble on what the opponent's still-hot glass really is.

## Components
- 5x5 grid. Row 1 is A's home row and row 5 is B's home row.
- Each player has a private bag of 12 glass tiles: 3 colours (Amber, Cobalt, Verdant) x values 1-4. Both bags have the same, publicly known contents.
- Heat counters.

## Rules
**Setup.** Each player shuffles their own bag and draws 4 tiles into a hidden hand.

**Turn order.** There are exactly 20 placements, in a fixed Thue-Morse order:
A B B A  B A A B  B A A B  A B B A  B A A B.
Each player places 10 tiles.

**A placement (two decisions).**
1. *Choose a tile* from your hand (12 possible action ids, one per colour/value type).
2. *Choose a cell and a mode* (25 cells x 2 modes = 50 action ids):
   - **Blow (hot):** place the tile face-down with heat 2. Legal on an empty cell in your home row, or on an empty cell orthogonally adjacent to one of your own tiles (hot or cooled).
   - **Cast (cold):** place the tile face-up. Its colour and value are public immediately. Legal on an empty cell in your home row, or on an empty cell orthogonally adjacent to *any* tile, whoever owns it.
Then draw 1 tile if your bag is not empty.

**Cooling.** After each placement by a player, every hot tile belonging to the *other* player loses 1 heat. A tile at heat 0 is turned face-up. So each blown tile stays hidden through exactly two opponent placements. Ownership is always public: tiles are rimmed in their owner's colour.

**Fusing.** At scoring, every maximal orthogonally connected group of same-colour tiles of size 2 or more is a *vessel*. A vessel can mix both players' tiles. Single tiles score nothing.

**Scoring and end.** After the 20th placement, all hot tiles are revealed. For each vessel:
- Add up each player's tile values inside it. The higher total wins the vessel. If the totals are equal, nobody wins it.
- The winner scores 1 point per tile in the vessel.
- The winner scores +2 more if the vessel contains a cell in the *opponent's* home row (the frontier bonus).

Highest score wins. Tie-breaks, in order: more vessels won, then the higher single-vessel score. If still tied, the game is a draw.

**Information.** You always see the board, the ownership of every tile, the face of every cooled or cast tile, the heat of every hot tile, the opponent's hand size and the opponent's bag count. You do not see the opponent's hand, their bag order or the faces of their hot tiles.

**Termination.** The game always ends after exactly 20 placements, which is 40 decisions. The grid has 25 cells and each player can always place: home rows start empty, and the legality rules guarantee a free cell (see the size estimate).

## Hidden information and chance
- **Hidden from the opponent:** your hand of 4 tiles, the order of your bag, and the face of each of your hot tiles (up to 2 or 3 at a time).
- **Chance** decides only the order in which each player draws their own known 12-tile set. Over the game every tile is drawn, and 10 of each player's 12 are placed.
- **Why chance mostly affects knowledge:** both players get the same materials. Chance only changes when a tile arrives, and a 4-tile hand smooths that out.
- **Gradual reveals:** hidden tiles appear one at a time all through the game. At the end, only the tiles blown in the last two or three placements are still face-down. That is at most a few tiles, and the opponent could see them coming from bag subtraction and timing.
- **Deduction keeps tightening:** everything you have not seen of the opponent's set is a shrinking, known multiset. By the late game, their hand and hot tiles are almost fully deducible.

## Why it is strategically deep
- **Hidden vs. far-reaching.** Blowing hides your colour but only lets you build out from your own frontier. Casting lets you jump next to enemy glass, for example to join, cut or steal a vessel, but it shows your hand. Choosing between them is a real information-value trade.
- **Joining enemy vessels.** A same-colour tile next to an opponent's vessel can flip the majority. A different colour seals the vessel's growth. When the opponent blows a hot tile beside your Amber group, you have to decide right now whether it is Amber (and reinforce) or a blocker (and stop investing). You infer it from what is left of their set and from their earlier choices.
- **Fixed colour budgets.** Each player has only 10 value points per colour. Overspending to win one vessel starves the next one. Spending your high tiles early also tells the opponent that only low tiles of that colour remain.
- **Greedy play is exploitable.** Growing the biggest vessel you currently lead, as a greedy player would, invites a late same-colour steal or a merge with a vessel the opponent controls. Strong players hold back the 4s as late stealers, create two threats at once, and use cells to seal off space. Points on the board change hands until the very end, so tempo and set-ups matter more than the current score.
- **No loops.** Tiles are never moved or removed, so the board only fills up.
- **Seat balance.** The Thue-Morse order shares out the first-move and last-move advantages. Equal vessel totals score for nobody, so neither seat gains from ties.
- **No dominant strategy.** Each pure plan has a counter:
  - always casting gives away your hand;
  - always blowing gives up contested space;
  - hoarding one colour can be cut off with blockers.

## Closest existing game and how this differs
Closest: tile-laying majority games such as *Samurai* and *Tigris & Euphrates*, plus hidden-unit games like *Stratego*.
- **vs. the majority games:** there, regions and their scoring sites are fixed and the tiles are public. Here the scoring regions (vessels) are created by colour adjacency, can include both players' tiles, and grow, merge or get sealed as play goes on.
- **vs. Stratego:** there are no moving pieces and no combat. Hidden tiles reveal on a fixed cooling clock, not through challenges.
- **What is new:** the hot/cast choice, which trades information against legal reach, and the timed self-reveal. Neither has a counterpart in either family.
- **Not an auction or blotto:** nothing is bid, and no simultaneous allocation is resolved.

## Determinization sampler
From player P's view, the opponent's unseen tiles are U = their 12-tile set minus their face-up tiles. U is a known multiset, and its size equals the opponent's hot tiles + hand + bag.
1. Shuffle U uniformly.
2. Give the first k tiles to the opponent's k hot tiles, the next h tiles to their hand (h is public) and the rest to their bag in random order.

There are no hard constraints, because tiles carry no placement restrictions by colour, so every sample is consistent. An optional refinement weights samples by a simple policy likelihood of the observed blow/cast choices, using importance or rejection sampling. P's own bag order is resampled the same way.

## Size estimate
- **Decisions:** 20 placements x 2 decisions = 40 decisions per game.
- **Branching:**
  - Tile choice: up to 4 legal options (fewer if the hand holds duplicate types).
  - Cell/mode: about 5-30 legal options early and fewer as the grid fills. Late in the game there are at most 2 x the number of empty cells, roughly 10-20.
  - Effective branching per placement: about 40-100.
- **Distinct action ids:** 12 (tile type) + 50 (cell x mode) = 62.
- **State:** 25 cells x (owner, colour, value, heat), plus the hands and bags. Small, and fast to simulate.
- **Legality guarantee:** if a player has no empty home-row cell and no empty cell next to their own tiles, Cast is still legal next to any tile. If no empty cell at all is adjacent to any tile, every remaining empty cell becomes legal for Cast. This cannot block a player, because 5 cells always remain free at the end.

## Mechanics tags
hidden-placement, delayed-reveal, emergent-majority, colour-connection, tile-laying, deduction, information-vs-reach tradeoff, territory-frontier, Thue-Morse turn order
