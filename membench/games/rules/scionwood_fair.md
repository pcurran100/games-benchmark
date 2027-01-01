# Scionwood Fair

Two orchardists, P1 (Player 0) and P2 (Player 1), plant and graft face-down scions in a shared orchard. Bees carry pollen along the rows; the only public trace of each flight is each grower's fruit total. Fairs judge one random past season.

## Orchard and scions
- The orchard has {R} rows (A, B, ...) of {P} plots (1-{P}).
- There are six scion varieties. Each is a pair of pollen marks from 1-4: Amber 12, Briar 13, Codlin 14, Damson 23, Elder 24, Fennel 34.
- **Compatibility** c(X, Y) = 2 - (number of shared marks): identical varieties 0; complementary pairs (Amber-Fennel, Briar-Elder, Codlin-Damson) 2; all other pairs 1.
- Every tile draw is uniform over the six varieties (with replacement). Each player holds 3 private tiles and refills to 3 after playing one.
- A tree shows its owner and whether it is a sapling or mature; its scion is face-down (only its owner knows it).

## A season
There are {N} seasons. The planting row of season t is row ((t-1) mod {R}) + 1.
1. **Orchard.** The season leader (P1 in odd seasons, P2 in even) acts first, then the other player. Each either **Rests** or picks a hand tile and a plot in the planting row:
   - an empty plot: **Plant** (the tile becomes your sapling; it is mature from season t+{M} on);
   - your own mature tree: **Graft** (the old tile is shown to both players and discarded; the new tile goes face-down; the tree stays mature).
   If no plot is available you rest automatically.
2. **Bees** (from season {M1}). In every row, in order, chance picks one of {NF} equally likely flights: 3, 4 or 5 consecutive plots, flown east (increasing plot numbers) or west. A mature tree in the flight receives fruit if the previous plot in the flight direction (its **upstream** neighbour) is also in the flight and holds a mature tree. It receives c(upstream scion, own scion); that upstream tree is its **pollinator** for the season. The log states each owner's total fruit in the flight. Fruit itself scores nothing.

## Fairs
After seasons {FAIRS}, a Fair is held:
- Chance draws a season s (uniform over {M1} to the current season) and a mark m (1-4).
- **Yield** Y(X) of a tree X is the fruit X received in season s, doubled if its season-s pollinator carried mark m. Scions count as they were in season s (later grafts do not change the past).
- Players alternate Fair actions, the Fair leader first (P2 at odd-numbered Fairs, P1 at even). Each player takes at most 2 actions; choosing Stop ends your actions. An action is a row, then a plot:
  - **Crop** your own mature tree X: its tile is shown, you score 1 + Y(X), and X is removed.
  - **Levy** an opponent's mature tree X not levied yet at this Fair: its tile is shown, then turned face-down again. If X's season-s pollinator was your tree and Y(X) > 0, you score Y(X) and X cannot be cropped at this Fair. Otherwise you lose 2.

## End
The game ends after the Fair that follows season {N}. The higher score wins; P1 has komi 0.5 (no draws).

## What you can see
The position shows the orchard (each tree's owner and sapling/mature status), your own tiles on the board and in hand, both scores, the season and the planting row, and during a Fair the season s, the mark m, the trees levied and the actions left. It never shows past flights or fruit totals, planting or graft seasons, former occupants of plots, tiles that were shown and then hidden or discarded, or your own trees' former scions. Those appear once, in the game log.
