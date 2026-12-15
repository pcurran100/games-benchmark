# Brimful

(Players are Player 0 and Player 1. A game has **two halves with the roles swapped**: Player 0 is the Keeper in half 1 and the Grower in half 2. Scores add up over both halves. The Grower moves first in each half, so Player 1 takes the game's first turn.)

## Components
- 4 plots in a row: A, B, C, D (A-B, B-C, C-D are adjacent).
- Water deck: 30 cards, ten each of value 1, 2, 3.
- Crop deck: 14 crops, two each of Thirst 3, 4, 5, 6, 7, 8, 9.
- 5 Ditch tokens (Grower), 3 Survey tokens (Keeper). Discards go face-down to the Dry Bed.

## Each half
**Setup.** Both decks are shuffled fresh; tokens are reset; all plots are empty. The Keeper draws 3 water cards and the Grower 3 crops into hidden hands. Players alternate turns, Grower first.

**Grower turn: exactly one action.**
- *Plant:* put a crop from hand face-down on a plot with no crop (it may already hold water, but not more water than the crop's Thirst), then draw a crop if the deck has any.
- *Harvest:* choose a plot whose water total equals its crop's Thirst. The crop is revealed and the Grower scores its Thirst.
- *Ditch* (spend a token): move the top water card of a plot onto an adjacent plot.
- *Compost:* reveal a crop from hand, discard it, draw a crop if any.
- *Pass.*

**Keeper turn: exactly one action.**
- *Release:* put a water card from hand face-up on top of any plot's stack, then draw a water card if the deck has any.
- *Survey* (spend a token): secretly look at the Thirst of one planted crop (any planted crop).

**Flood.** When a plot's water total exceeds its crop's Thirst (after a Release or a Ditch), the crop floods: it is revealed and the Keeper scores its Thirst.

**Clearing.** After a Harvest or Flood, the crop and all water on that plot go to the Dry Bed; the plot is empty with 0 water. If a plot with no crop holds more than 9 water, its water goes to the Dry Bed.

**End of a half.** When the Keeper releases the last water card (deck and hand empty), the Grower takes one final turn (no draw), then the half ends. Every crop still planted withers: it is revealed and the Keeper scores 2 for each. A half has at most 33 Keeper turns and 34 Grower turns.

## Information
Public when it happens: every released card (value and plot), every Ditch, every plant location and the water on that plot at that moment, every revealed crop (harvest, flood, compost, wither), the target of each Survey, deck sizes, hand sizes, tokens and scores. The current water stacks stay visible. The Dry Bed is never shown again. Only the Grower knows his hand and the Thirst of his planted crops. The Keeper sees a surveyed Thirst once, privately. Only the Keeper knows his water hand.

Your status display shows only the current plots, your own hand, deck/hand sizes, tokens and scores. Planting levels, the order of past releases, Survey results, revealed crops and everything from half 1 are only in your history: remember them. Useful deductions: a crop's Thirst is at least the most water it ever held; a level at which the Grower did not harvest probably is not its Thirst; counting revealed crops and released water tells you what can remain.

## Winning
After half 2 the higher total score wins. If tied, the player with more scoring crops over both halves wins (harvests as Grower; floods plus withers as Keeper). If still tied, the game is a draw.
