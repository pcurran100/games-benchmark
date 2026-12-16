<!-- system: You are a world-class games strategist and writer. You write concise, general strategy guides for newly invented games. -->
Write a STRATEGY BOOK for the game below: the conventional wisdom a strong player would pass on to a capable newcomer.

Sources: the one-page rules, and a digest of self-play games by a strong search agent (move frequencies by phase, the largest value swings with the position from the mover's view, and complete example games with the agent's value estimates). Distil general lessons from them; do not narrate specific games.

Requirements
- Keep it GENERAL: principles that hold against any competent opponent. Do not include anything specific to particular opponents or to the search agent's quirks.
- Sections, in order (markdown headings exactly):
  ## Core principles        (5-8 bullet points, each with a one-line why)
  ## Openings               (typical good first moves / plans and why)
  ## Key situations         (5-8 recurring situations: how to recognise them, what to do)
  ## Reading the opponent   (what the opponent's actions reveal about their hidden info, and what yours reveal)
  ## Common mistakes        (5-8 mistakes and the correction)
  ## Endgame                (how play changes near the end)
- Concrete and actionable: refer to the game's own terms (moves, phases, pieces) so a player can tell whether a given move follows the advice.
- 600-1000 words. No preamble.

# RULES
# Meridian Ledger

(Players are Player 0, who moves first, and Player 1.)

Two rival observatories buy sky cards from a sliding Horizon whose prices fall as cards drift west. Each card is secretly filed as a **Workshop** instrument (raises your hidden income) or a **Catalogue** entry (scores). Coins and filings are hidden; payments are public, so the opponent's spending is your evidence about their income.

## Components
- 24 sky cards: 3 constellations (Swan, Hound, Crown) x the same 8 cards, written Points/Lens: 0/3, 1/3, 1/2, 2/2, 2/1, 3/1, 4/1, 5/0.
- The Horizon: a west-to-east row of at most 5 cards. A card's cost is its slot number (1 = west, 5 = east).
- A face-down deck, coins, and two screens.

## Setup
Shuffle the cards. Deal 3 face down to each player; the order of the remaining 18 cards is the deck. Player 0 starts with 3 coins, Player 1 with 4. Player 0, then Player 1, makes one secret setup decision: discard one dealt card (it leaves the game unseen) and file each of the other two as Catalogue or Workshop. Then the top 2 deck cards open the Horizon (slots 1 and 2). 16 cards remain in the deck.

## Nights
There are exactly 8 nights. Each night:
1. **Rise.** The top 2 deck cards are added at the east end, one at a time. Whenever the Horizon holds 6 cards, the westmost card sets (is removed from the game). When a card leaves the Horizon, cards east of it shift one slot west.
2. **Income.** Each player secretly gains 1 coin plus the total Lens of their Workshop cards.
3. **Actions.** Four turns, alternating. Player 0 leads odd nights (turns: P0, P1, P0, P1); Player 1 leads even nights. On a turn you take one action you can pay for:
   - **Observe:** pay a Horizon card's cost, take it, and secretly file it as Catalogue or Workshop (one decision: slot plus filing).
   - **Scan** (only if the deck is not empty): pay 1 and secretly look at the top 3 deck cards (all of them if fewer remain). Then, as a second decision, either leave them, or move the card at position 1, 2 or 3 to the bottom of the deck (moving the card that is already at the bottom is not offered).
   - **Calibrate:** pay 2 and secretly move one of your Workshop cards to your Catalogue. Cards never move from Catalogue to Workshop.
   - **Rest:** gain 1 coin.

The deck is empty after night 8's rise, so Scan is not possible on night 8.

## Information
Public: every card entering or setting from the Horizon, every action taken, every payment, the identity of each Observed card and who took it, and which deck position (if any) a Scan moved to the bottom. Hidden from the opponent: dealt cards, the discard and both setup filings, the filing of every Observed card, which card each Calibrate moved, what a Scan showed, and coin totals. Your screen shows your own coins, Workshop and Catalogue. The board shows only the Horizon, the deck size and how many cards each player holds. Earlier events (what the opponent took, paid and did, what set, what you Scanned) are only in your history log, so remember them.

## Scoring and end
The game ends after night 8's fourth turn; everything is revealed. Each player scores:
- the sum of the Points on their Catalogue cards;
- +3 for each constellation in which they have strictly more Catalogue cards than the opponent;
- 1 point per 3 leftover coins, rounded down.

Higher score wins. If tied, the player with more leftover coins wins; if still tied, the game is a draw.



# SELF-PLAY DIGEST
# Annotated self-play digest: meridian_ledger
12 games of the strongest agent against itself. Seat-0 wins 4, draws 0, seat-1 wins 8. Mean decisions per game: 35.1.

## Most frequent moves by phase (move description: count)
- opening: Rest: gain 1 coin: 16, Scan: pay 1, look at the top 3 deck cards: 11, Observe slot 1 (Swan 3/1) for 1 coin, file as Catalogue: 5, Observe slot 1 (Hound 1/2) for 1 coin, file as Workshop: 5, Observe slot 2 (Swan 0/3) for 2 coins, file as Workshop: 4, Observe slot 1 (Swan 2/1) for 1 coin, file as Catalogue: 4, Observe slot 1 (Hound 5/0) for 1 coin, file as Catalogue: 4, Observe slot 1 (Hound 2/1) for 1 coin, file as Catalogue: 3, Leave the scanned cards in place: 3, Observe slot 2 (Hound 1/3) for 2 coins, file as Workshop: 3, Observe slot 2 (Hound 4/1) for 2 coins, file as Catalogue: 3, Observe slot 2 (Crown 1/3) for 2 coins, file as Workshop: 3
- middlegame: Rest: gain 1 coin: 64, Observe slot 1 (Hound 3/1) for 1 coin, file as Catalogue: 4, Observe slot 1 (Crown 0/3) for 1 coin, file as Workshop: 4, Observe slot 2 (Swan 5/0) for 2 coins, file as Catalogue: 4, Observe slot 1 (Crown 1/2) for 1 coin, file as Catalogue: 4, Observe slot 1 (Crown 2/1) for 1 coin, file as Catalogue: 3, Observe slot 1 (Swan 1/3) for 1 coin, file as Workshop: 3, Observe slot 1 (Crown 5/0) for 1 coin, file as Catalogue: 3, Observe slot 1 (Swan 3/1) for 1 coin, file as Catalogue: 3, Observe slot 2 (Hound 5/0) for 2 coins, file as Catalogue: 2, Observe slot 2 (Crown 4/1) for 2 coins, file as Catalogue: 2, Observe slot 1 (Crown 1/3) for 1 coin, file as Workshop: 2
- endgame: Rest: gain 1 coin: 22, Calibrate: pay 2, move Crown 1/3 from Workshop to Catalogue: 8, Calibrate: pay 2, move Crown 2/2 from Workshop to Catalogue: 5, Calibrate: pay 2, move Swan 1/3 from Workshop to Catalogue: 5, Observe slot 1 (Crown 2/1) for 1 coin, file as Catalogue: 5, Calibrate: pay 2, move Hound 1/2 from Workshop to Catalogue: 4, Calibrate: pay 2, move Hound 2/2 from Workshop to Catalogue: 4, Calibrate: pay 2, move Hound 1/3 from Workshop to Catalogue: 4, Observe slot 1 (Swan 1/2) for 1 coin, file as Catalogue: 4, Observe slot 1 (Swan 2/2) for 1 coin, file as Catalogue: 3, Observe slot 1 (Crown 3/1) for 1 coin, file as Catalogue: 3, Calibrate: pay 2, move Crown 1/2 from Workshop to Catalogue: 3

## Critical moments (largest value swings), with the mover's view
### game 9004, ply 33, player 1: swing +1.62 (vs_opponent_view)
Situation:
Night 8 of 8, turn 1 of 4 (Player 1 leads tonight). You are Player 1.
Horizon (west to east): slot 1 (cost 1): Swan 1/3, slot 2 (cost 2): Swan 5/0
Deck: 0 cards.
Your coins: 58. Your Workshop: Swan 0/3, Swan 1/2 (income 6 per night).
Your Catalogue: Swan 2/1, Hound 3/1, Crown 4/1, Crown 3/1, Swan 4/1, Hound 2/1, Hound 0/3, Hound 1/3 (19 points).
Opponent: 10 cards behind their screen; coins and filings hidden.
Chosen: Observe slot 2 (Swan 5/0) for 2 coins, file as Catalogue (root value 0.843). Top alternatives: Observe slot 2 (Swan 5/0) for 2 coins, file as Catalogue (v=0.86, n=978); Observe slot 2 (Swan 5/0) for 2 coins, file as Workshop (v=0.606, n=11); Observe slot 1 (Swan 1/3) for 1 coin, file as Catalogue (v=-0.675, n=3); Rest: gain 1 coin (v=0.033, n=2)

### game 9001, ply 34, player 0: swing +1.62 (vs_opponent_view)
Situation:
Night 8 of 8, turn 4 of 4 (Player 1 leads tonight). You are Player 0.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 65. Your Workshop: Swan 0/3, Hound 1/2, Swan 1/3 (income 9 per night).
Your Catalogue: Swan 4/1, Crown 4/1, Hound 5/0, Swan 2/1, Crown 3/1, Crown 2/2, Crown 1/3 (21 points).
Opponent: 12 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Hound 1/2 from Workshop to Catalogue (root value 0.732). Top alternatives: Calibrate: pay 2, move Hound 1/2 from Workshop to Catalogue (v=0.752, n=421); Calibrate: pay 2, move Swan 1/3 from Workshop to Catalogue (v=0.747, n=376); Rest: gain 1 coin (v=0.684, n=139); Calibrate: pay 2, move Swan 0/3 from Workshop to Catalogue (v=0.619, n=63)

### game 9008, ply 30, player 1: swing +1.60 (vs_opponent_view)
Situation:
Night 8 of 8, turn 1 of 4 (Player 1 leads tonight). You are Player 1.
Horizon (west to east): slot 1 (cost 1): Crown 4/1, slot 2 (cost 2): Hound 1/2
Deck: 0 cards.
Your coins: 65. Your Workshop: Crown 1/3, Crown 0/3 (income 7 per night).
Your Catalogue: Hound 5/0, Swan 2/1, Crown 3/1, Crown 2/2, Swan 2/2, Swan 3/1, Hound 2/2, Swan 1/3 (20 points).
Opponent: 10 cards behind their screen; coins and filings hidden.
Chosen: Observe slot 1 (Crown 4/1) for 1 coin, file as Catalogue (root value 0.865). Top alternatives: Observe slot 1 (Crown 4/1) for 1 coin, file as Catalogue (v=0.887, n=957); Observe slot 1 (Crown 4/1) for 1 coin, file as Workshop (v=0.668, n=16); Calibrate: pay 2, move Crown 1/3 from Workshop to Catalogue (v=0.436, n=12); Observe slot 2 (Hound 1/2) for 2 coins, file as Catalogue (v=0.096, n=7)

### game 9004, ply 36, player 0: swing +1.57 (vs_opponent_view)
Situation:
Night 8 of 8, turn 4 of 4 (Player 1 leads tonight). You are Player 0.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 47. Your Workshop: Crown 1/3, Crown 0/3 (income 7 per night).
Your Catalogue: Crown 5/0, Swan 3/1, Hound 5/0, Hound 2/2, Hound 4/1, Crown 2/2, Crown 2/1, Swan 2/2, Swan 1/3 (26 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Crown 1/3 from Workshop to Catalogue (root value 0.68). Top alternatives: Calibrate: pay 2, move Crown 1/3 from Workshop to Catalogue (v=0.701, n=866); Calibrate: pay 2, move Crown 0/3 from Workshop to Catalogue (v=0.56, n=121); Rest: gain 1 coin (v=0.405, n=12)

### game 9004, ply 32, player 1: swing +1.56 (vs_opponent_view)
Situation:
Night 7 of 8, turn 4 of 4 (Player 0 leads tonight). You are Player 1.
Horizon (west to east): empty
Deck: 2 cards.
Your coins: 54. Your Workshop: Swan 0/3, Hound 1/3, Swan 1/2 (income 9 per night).
Your Catalogue: Swan 2/1, Hound 3/1, Crown 4/1, Crown 3/1, Swan 4/1, Hound 2/1, Hound 0/3 (18 points).
Opponent: 10 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Hound 1/3 from Workshop to Catalogue (root value 0.79). Top alternatives: Calibrate: pay 2, move Hound 1/3 from Workshop to Catalogue (v=0.833, n=828); Calibrate: pay 2, move Swan 1/2 from Workshop to Catalogue (v=0.665, n=104); Rest: gain 1 coin (v=0.547, n=28); Scan: pay 1, look at the top 3 deck cards (v=0.493, n=20)

### game 9005, ply 33, player 0: swing +1.51 (vs_opponent_view)
Situation:
Night 8 of 8, turn 4 of 4 (Player 1 leads tonight). You are Player 0.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 80. Your Workshop: Hound 0/3, Crown 1/3, Swan 0/3, Crown 2/2 (income 12 per night).
Your Catalogue: Crown 4/1, Crown 3/1, Hound 2/1, Crown 1/2, Hound 5/0, Hound 1/3, Swan 2/2 (18 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Hound 0/3 from Workshop to Catalogue (root value 0.927). Top alternatives: Calibrate: pay 2, move Hound 0/3 from Workshop to Catalogue (v=0.949, n=383); Calibrate: pay 2, move Crown 2/2 from Workshop to Catalogue (v=0.944, n=303); Rest: gain 1 coin (v=0.908, n=141); Calibrate: pay 2, move Crown 1/3 from Workshop to Catalogue (v=0.876, n=95)

### game 9008, ply 33, player 0: swing +1.50 (vs_opponent_view)
Situation:
Night 8 of 8, turn 4 of 4 (Player 1 leads tonight). You are Player 0.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 69. Your Workshop: Hound 1/3, Swan 0/3, Hound 0/3 (income 10 per night).
Your Catalogue: Swan 5/0, Hound 2/1, Swan 4/1, Crown 5/0, Swan 1/2, Crown 1/2, Hound 3/1, Hound 1/2 (22 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Swan 0/3 from Workshop to Catalogue (root value 0.635). Top alternatives: Calibrate: pay 2, move Swan 0/3 from Workshop to Catalogue (v=0.664, n=800); Rest: gain 1 coin (v=0.547, n=89); Calibrate: pay 2, move Hound 1/3 from Workshop to Catalogue (v=0.482, n=57); Calibrate: pay 2, move Hound 0/3 from Workshop to Catalogue (v=0.504, n=53)

### game 9004, ply 35, player 1: swing +1.49 (vs_opponent_view)
Situation:
Night 8 of 8, turn 3 of 4 (Player 1 leads tonight). You are Player 1.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 56. Your Workshop: Swan 0/3, Swan 1/2 (income 6 per night).
Your Catalogue: Swan 2/1, Hound 3/1, Crown 4/1, Crown 3/1, Swan 4/1, Hound 2/1, Hound 0/3, Hound 1/3, Swan 5/0 (24 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Swan 1/2 from Workshop to Catalogue (root value 0.895). Top alternatives: Calibrate: pay 2, move Swan 1/2 from Workshop to Catalogue (v=0.916, n=693); Rest: gain 1 coin (v=0.83, n=156); Calibrate: pay 2, move Swan 0/3 from Workshop to Catalogue (v=0.861, n=150)

### game 9011, ply 34, player 0: swing +1.47 (vs_opponent_view)
Situation:
Night 8 of 8, turn 4 of 4 (Player 1 leads tonight). You are Player 0.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 47. Your Workshop: Crown 0/3, Hound 2/2 (income 6 per night).
Your Catalogue: Crown 4/1, Swan 5/0, Hound 3/1, Hound 4/1, Swan 2/1, Crown 1/2, Hound 5/0, Crown 1/3, Crown 2/1 (27 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Hound 2/2 from Workshop to Catalogue (root value 0.763). Top alternatives: Calibrate: pay 2, move Hound 2/2 from Workshop to Catalogue (v=0.793, n=807); Rest: gain 1 coin (v=0.7, n=144); Calibrate: pay 2, move Crown 0/3 from Workshop to Catalogue (v=0.465, n=48)

### game 9007, ply 34, player 0: swing +1.46 (vs_opponent_view)
Situation:
Night 8 of 8, turn 4 of 4 (Player 1 leads tonight). You are Player 0.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 77. Your Workshop: Hound 0/3, Hound 1/3, Crown 2/2, Crown 1/2, Crown 0/3 (income 14 per night).
Your Catalogue: Crown 2/1, Crown 4/1, Swan 5/0, Swan 1/3, Crown 5/0, Swan 1/2 (18 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Crown 2/2 from Workshop to Catalogue (root value 0.551). Top alternatives: Calibrate: pay 2, move Crown 2/2 from Workshop to Catalogue (v=0.589, n=806); Rest: gain 1 coin (v=0.462, n=67); Calibrate: pay 2, move Crown 1/2 from Workshop to Catalogue (v=0.455, n=59); Calibrate: pay 2, move Hound 1/3 from Workshop to Catalogue (v=0.31, n=28)

### game 9005, ply 32, player 1: swing +1.45 (vs_opponent_view)
Situation:
Night 8 of 8, turn 3 of 4 (Player 1 leads tonight). You are Player 1.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 41. Your Workshop: Crown 0/3, Swan 1/2 (income 6 per night).
Your Catalogue: Hound 3/1, Swan 5/0, Swan 3/1, Crown 2/1, Hound 4/1, Crown 5/0, Swan 1/3, Hound 1/2, Hound 2/2 (26 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Swan 1/2 from Workshop to Catalogue (root value 0.586). Top alternatives: Calibrate: pay 2, move Swan 1/2 from Workshop to Catalogue (v=0.612, n=799); Rest: gain 1 coin (v=0.513, n=155); Calibrate: pay 2, move Crown 0/3 from Workshop to Catalogue (v=0.364, n=45)

### game 9004, ply 34, player 0: swing +1.44 (vs_opponent_view)
Situation:
Night 8 of 8, turn 2 of 4 (Player 1 leads tonight). You are Player 0.
Horizon (west to east): slot 1 (cost 1): Swan 1/3
Deck: 0 cards.
Your coins: 48. Your Workshop: Crown 1/3, Crown 0/3 (income 7 per night).
Your Catalogue: Crown 5/0, Swan 3/1, Hound 5/0, Hound 2/2, Hound 4/1, Crown 2/2, Crown 2/1, Swan 2/2 (25 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
Chosen: Observe slot 1 (Swan 1/3) for 1 coin, file as Catalogue (root value 0.599). Top alternatives: Observe slot 1 (Swan 1/3) for 1 coin, file as Catalogue (v=0.618, n=851); Calibrate: pay 2, move Crown 1/3 from Workshop to Catalogue (v=0.551, n=62); Observe slot 1 (Swan 1/3) for 1 coin, file as Workshop (v=0.477, n=32); Rest: gain 1 coin (v=0.419, n=29)

### game 9008, ply 29, player 1: swing +1.44 (vs_opponent_view)
Situation:
Night 7 of 8, turn 4 of 4 (Player 0 leads tonight). You are Player 1.
Horizon (west to east): empty
Deck: 2 cards.
Your coins: 60. Your Workshop: Crown 1/3, Swan 1/3, Crown 0/3 (income 10 per night).
Your Catalogue: Hound 5/0, Swan 2/1, Crown 3/1, Crown 2/2, Swan 2/2, Swan 3/1, Hound 2/2 (19 points).
Opponent: 10 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Swan 1/3 from Workshop to Catalogue (root value 0.71). Top alternatives: Calibrate: pay 2, move Swan 1/3 from Workshop to Catalogue (v=0.741, n=432); Calibrate: pay 2, move Crown 1/3 from Workshop to Catalogue (v=0.723, n=262); Rest: gain 1 coin (v=0.688, n=204); Scan: pay 1, look at the top 3 deck cards (v=0.592, n=63)

### game 9005, ply 26, player 0: swing +1.42 (vs_opponent_view)
Situation:
Night 7 of 8, turn 1 of 4 (Player 0 leads tonight). You are Player 0.
Horizon (west to east): slot 1 (cost 1): Hound 5/0, slot 2 (cost 2): Swan 1/3
Deck: 2 cards.
Your coins: 72. Your Workshop: Hound 0/3, Crown 1/3, Swan 0/3, Hound 1/3, Crown 2/2 (income 15 per night).
Your Catalogue: Crown 4/1, Crown 3/1, Hound 2/1, Crown 1/2 (10 points).
Opponent: 9 cards behind their screen; coins and filings hidden.
Chosen: Observe slot 1 (Hound 5/0) for 1 coin, file as Catalogue (root value 0.758). Top alternatives: Observe slot 1 (Hound 5/0) for 1 coin, file as Catalogue (v=0.776, n=969); Observe slot 1 (Hound 5/0) for 1 coin, file as Workshop (v=0.599, n=16); Calibrate: pay 2, move Crown 1/3 from Workshop to Catalogue (v=0.079, n=3); Calibrate: pay 2, move Crown 2/2 from Workshop to Catalogue (v=0.123, n=3)

### game 9008, ply 25, player 0: swing +1.39 (vs_opponent_view)
Situation:
Night 6 of 8, turn 4 of 4 (Player 1 leads tonight). You are Player 0.
Horizon (west to east): empty
Deck: 4 cards.
Your coins: 52. Your Workshop: Hound 1/3, Swan 0/3, Crown 1/2, Hound 0/3 (income 12 per night).
Your Catalogue: Swan 5/0, Hound 2/1, Swan 4/1, Crown 5/0, Swan 1/2 (17 points).
Opponent: 9 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Crown 1/2 from Workshop to Catalogue (root value 0.763). Top alternatives: Calibrate: pay 2, move Crown 1/2 from Workshop to Catalogue (v=0.784, n=537); Rest: gain 1 coin (v=0.788, n=266); Calibrate: pay 2, move Hound 1/3 from Workshop to Catalogue (v=0.681, n=84); Scan: pay 1, look at the top 3 deck cards (v=0.709, n=71)

### game 9008, ply 32, player 1: swing +1.39 (vs_opponent_view)
Situation:
Night 8 of 8, turn 3 of 4 (Player 1 leads tonight). You are Player 1.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 64. Your Workshop: Crown 1/3, Crown 0/3 (income 7 per night).
Your Catalogue: Hound 5/0, Swan 2/1, Crown 3/1, Crown 2/2, Swan 2/2, Swan 3/1, Hound 2/2, Swan 1/3, Crown 4/1 (24 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Crown 1/3 from Workshop to Catalogue (root value 0.868). Top alternatives: Calibrate: pay 2, move Crown 1/3 from Workshop to Catalogue (v=0.877, n=452); Rest: gain 1 coin (v=0.873, n=430); Calibrate: pay 2, move Crown 0/3 from Workshop to Catalogue (v=0.813, n=117)

### game 9005, ply 31, player 0: swing +1.38 (vs_opponent_view)
Situation:
Night 8 of 8, turn 2 of 4 (Player 1 leads tonight). You are Player 0.
Horizon (west to east): slot 1 (cost 1): Swan 2/2
Deck: 0 cards.
Your coins: 81. Your Workshop: Hound 0/3, Crown 1/3, Swan 0/3, Crown 2/2 (income 12 per night).
Your Catalogue: Crown 4/1, Crown 3/1, Hound 2/1, Crown 1/2, Hound 5/0, Hound 1/3 (16 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
Chosen: Observe slot 1 (Swan 2/2) for 1 coin, file as Catalogue (root value 0.861). Top alternatives: Observe slot 1 (Swan 2/2) for 1 coin, file as Catalogue (v=0.891, n=624); Calibrate: pay 2, move Hound 0/3 from Workshop to Catalogue (v=0.863, n=99); Observe slot 1 (Swan 2/2) for 1 coin, file as Workshop (v=0.8, n=71); Calibrate: pay 2, move Crown 2/2 from Workshop to Catalogue (v=0.778, n=55)

### game 9008, ply 27, player 1: swing +1.38 (vs_opponent_view)
Situation:
Night 7 of 8, turn 2 of 4 (Player 0 leads tonight). You are Player 1.
Horizon (west to east): slot 1 (cost 1): Hound 2/2
Deck: 2 cards.
Your coins: 61. Your Workshop: Crown 1/3, Swan 1/3, Crown 0/3 (income 10 per night).
Your Catalogue: Hound 5/0, Swan 2/1, Crown 3/1, Crown 2/2, Swan 2/2, Swan 3/1 (17 points).
Opponent: 10 cards behind their screen; coins and filings hidden.
Chosen: Observe slot 1 (Hound 2/2) for 1 coin, file as Catalogue (root value 0.627). Top alternatives: Observe slot 1 (Hound 2/2) for 1 coin, file as Catalogue (v=0.664, n=820); Rest: gain 1 coin (v=0.568, n=56); Calibrate: pay 2, move Swan 1/3 from Workshop to Catalogue (v=0.381, n=43); Observe slot 1 (Hound 2/2) for 1 coin, file as Workshop (v=0.449, n=35)

### game 9008, ply 31, player 0: swing +1.38 (vs_opponent_view)
Situation:
Night 8 of 8, turn 2 of 4 (Player 1 leads tonight). You are Player 0.
Horizon (west to east): slot 1 (cost 1): Hound 1/2
Deck: 0 cards.
Your coins: 70. Your Workshop: Hound 1/3, Swan 0/3, Hound 0/3 (income 10 per night).
Your Catalogue: Swan 5/0, Hound 2/1, Swan 4/1, Crown 5/0, Swan 1/2, Crown 1/2, Hound 3/1 (21 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
Chosen: Observe slot 1 (Hound 1/2) for 1 coin, file as Catalogue (root value 0.517). Top alternatives: Observe slot 1 (Hound 1/2) for 1 coin, file as Catalogue (v=0.552, n=615); Calibrate: pay 2, move Hound 1/3 from Workshop to Catalogue (v=0.527, n=232); Rest: gain 1 coin (v=0.418, n=64); Calibrate: pay 2, move Swan 0/3 from Workshop to Catalogue (v=0.392, n=37)

### game 9008, ply 26, player 0: swing +1.38 (vs_opponent_view)
Situation:
Night 7 of 8, turn 1 of 4 (Player 0 leads tonight). You are Player 0.
Horizon (west to east): slot 1 (cost 1): Hound 3/1, slot 2 (cost 2): Hound 2/2
Deck: 2 cards.
Your coins: 60. Your Workshop: Hound 1/3, Swan 0/3, Hound 0/3 (income 10 per night).
Your Catalogue: Swan 5/0, Hound 2/1, Swan 4/1, Crown 5/0, Swan 1/2, Crown 1/2 (18 points).
Opponent: 9 cards behind their screen; coins and filings hidden.
Chosen: Observe slot 1 (Hound 3/1) for 1 coin, file as Catalogue (root value 0.756). Top alternatives: Observe slot 1 (Hound 3/1) for 1 coin, file as Catalogue (v=0.784, n=820); Observe slot 2 (Hound 2/2) for 2 coins, file as Catalogue (v=0.628, n=59); Calibrate: pay 2, move Hound 1/3 from Workshop to Catalogue (v=0.697, n=37); Calibrate: pay 2, move Hound 0/3 from Workshop to Catalogue (v=0.619, n=22)

### game 9004, ply 31, player 0: swing +1.38 (vs_opponent_view)
Situation:
Night 7 of 8, turn 3 of 4 (Player 0 leads tonight). You are Player 0.
Horizon (west to east): empty
Deck: 2 cards.
Your coins: 43. Your Workshop: Crown 1/3, Swan 2/2, Crown 0/3 (income 9 per night).
Your Catalogue: Crown 5/0, Swan 3/1, Hound 5/0, Hound 2/2, Hound 4/1, Crown 2/2, Crown 2/1 (23 points).
Opponent: 10 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Swan 2/2 from Workshop to Catalogue (root value 0.775). Top alternatives: Calibrate: pay 2, move Swan 2/2 from Workshop to Catalogue (v=0.793, n=799); Rest: gain 1 coin (v=0.728, n=86); Calibrate: pay 2, move Crown 1/3 from Workshop to Catalogue (v=0.735, n=64); Scan: pay 1, look at the top 3 deck cards (v=0.632, n=32)

### game 9011, ply 32, player 0: swing +1.37 (vs_opponent_view)
Situation:
Night 8 of 8, turn 2 of 4 (Player 1 leads tonight). You are Player 0.
Horizon (west to east): slot 1 (cost 1): Crown 2/1
Deck: 0 cards.
Your coins: 48. Your Workshop: Crown 0/3, Hound 2/2 (income 6 per night).
Your Catalogue: Crown 4/1, Swan 5/0, Hound 3/1, Hound 4/1, Swan 2/1, Crown 1/2, Hound 5/0, Crown 1/3 (25 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
Chosen: Observe slot 1 (Crown 2/1) for 1 coin, file as Catalogue (root value 0.65). Top alternatives: Observe slot 1 (Crown 2/1) for 1 coin, file as Catalogue (v=0.682, n=949); Calibrate: pay 2, move Hound 2/2 from Workshop to Catalogue (v=0.166, n=17); Calibrate: pay 2, move Crown 0/3 from Workshop to Catalogue (v=0.264, n=13); Rest: gain 1 coin (v=-0.076, n=12)

### game 9001, ply 33, player 1: swing +1.37 (vs_opponent_view)
Situation:
Night 8 of 8, turn 3 of 4 (Player 1 leads tonight). You are Player 1.
Horizon (west to east): slot 1 (cost 1): Hound 0/3
Deck: 0 cards.
Your coins: 61. Your Workshop: Crown 0/3, Hound 1/3 (income 7 per night).
Your Catalogue: Crown 5/0, Swan 5/0, Hound 2/1, Crown 2/1, Swan 2/2, Hound 2/2, Swan 1/2, Crown 1/2, Swan 3/1 (23 points).
Opponent: 10 cards behind their screen; coins and filings hidden.
Chosen: Observe slot 1 (Hound 0/3) for 1 coin, file as Catalogue (root value 0.884). Top alternatives: Observe slot 1 (Hound 0/3) for 1 coin, file as Catalogue (v=0.909, n=469); Calibrate: pay 2, move Hound 1/3 from Workshop to Catalogue (v=0.891, n=392); Calibrate: pay 2, move Crown 0/3 from Workshop to Catalogue (v=0.811, n=83); Rest: gain 1 coin (v=0.777, n=41)

### game 9003, ply 34, player 0: swing +1.36 (vs_opponent_view)
Situation:
Night 8 of 8, turn 4 of 4 (Player 1 leads tonight). You are Player 0.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 38. Your Workshop: Swan 0/3, Swan 1/3, Hound 0/3 (income 10 per night).
Your Catalogue: Crown 4/1, Hound 5/0, Swan 3/1, Swan 4/1, Crown 5/0, Swan 2/1, Crown 2/2, Swan 1/2, Swan 2/2 (28 points).
Opponent: 10 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Hound 0/3 from Workshop to Catalogue (root value 0.543). Top alternatives: Calibrate: pay 2, move Hound 0/3 from Workshop to Catalogue (v=0.549, n=856); Rest: gain 1 coin (v=0.554, n=122); Calibrate: pay 2, move Swan 0/3 from Workshop to Catalogue (v=0.249, n=12); Calibrate: pay 2, move Swan 1/3 from Workshop to Catalogue (v=0.162, n=9)

### game 9011, ply 33, player 1: swing +1.36 (vs_opponent_view)
Situation:
Night 8 of 8, turn 3 of 4 (Player 1 leads tonight). You are Player 1.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 74. Your Workshop: Swan 1/2, Hound 1/3, Hound 0/3, Swan 0/3 (income 12 per night).
Your Catalogue: Swan 4/1, Swan 3/1, Crown 3/1, Swan 2/2, Crown 5/0, Swan 1/3, Crown 2/2 (20 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
Chosen: Calibrate: pay 2, move Hound 1/3 from Workshop to Catalogue (root value 0.711). Top alternatives: Calibrate: pay 2, move Hound 1/3 from Workshop to Catalogue (v=0.725, n=413); Calibrate: pay 2, move Swan 1/2 from Workshop to Catalogue (v=0.738, n=355); Rest: gain 1 coin (v=0.641, n=93); Calibrate: pay 2, move Swan 0/3 from Workshop to Catalogue (v=0.645, n=69)

## Example complete games (move list with values)
### game 9000 result [1.0, -1.0]
 0 P0: Discard Hound 4/1; file Hound 0/3 as Workshop and Swan 0/3 as Workshop  (v=0.164)
 1 P1: Discard Swan 2/1; file Hound 2/2 as Workshop and Crown 2/2 as Workshop  (v=-0.045)
 2 P0: Observe slot 4 (Crown 5/0) for 4 coins, file as Catalogue  (v=0.185)
 3 P1: Observe slot 1 (Swan 3/1) for 1 coin, file as Catalogue  (v=0.153)
 4 P0: Observe slot 1 (Hound 1/2) for 1 coin, file as Workshop  (v=0.255)
 5 P1: Observe slot 1 (Hound 2/1) for 1 coin, file as Catalogue  (v=-0.131)
 6 P1: Observe slot 1 (Swan 1/3) for 1 coin, file as Workshop  (v=-0.117)
 7 P0: Observe slot 1 (Crown 3/1) for 1 coin, file as Workshop  (v=0.382)
 8 P1: Scan: pay 1, look at the top 3 deck cards  (v=-0.151)
 9 P1: Leave the scanned cards in place  (v=-0.187)
10 P0: Scan: pay 1, look at the top 3 deck cards  (v=0.398)
11 P0: Move the card at deck position 1 (Swan 1/2) to the bottom of the deck  (v=0.185)
12 P0: Observe slot 2 (Hound 1/3) for 2 coins, file as Workshop  (v=0.239)
13 P1: Observe slot 1 (Crown 2/1) for 1 coin, file as Catalogue  (v=-0.007)
14 P0: Calibrate: pay 2, move Crown 3/1 from Workshop to Catalogue  (v=0.375)
15 P1: Rest: gain 1 coin  (v=0.17)
16 P1: Observe slot 2 (Hound 5/0) for 2 coins, file as Catalogue  (v=0.305)
17 P0: Observe slot 1 (Hound 3/1) for 1 coin, file as Catalogue  (v=0.334)
18 P1: Rest: gain 1 coin  (v=0.362)
19 P0: Rest: gain 1 coin  (v=0.477)
20 P0: Observe slot 1 (Swan 5/0) for 1 coin, file as Catalogue  (v=0.785)
21 P1: Observe slot 1 (Crown 0/3) for 1 coin, file as Workshop  (v=0.008)
22 P0: Rest: gain 1 coin  (v=0.73)
23 P1: Rest: gain 1 coin  (v=0.142)
24 P1: Observe slot 2 (Crown 4/1) for 2 coins, file as Catalogue  (v=0.33)
25 P0: Observe slot 1 (Swan 2/2) for 1 coin, file as Catalogue  (v=0.753)
26 P1: Calibrate: pay 2, move Crown 2/2 from Workshop to Catalogue  (v=0.161)
27 P0: Rest: gain 1 coin  (v=0.784)
28 P0: Observe slot 1 (Swan 4/1) for 1 coin, file as Catalogue  (v=0.949)
29 P1: Observe slot 1 (Crown 1/3) for 1 coin, file as Catalogue  (v=-0.097)
30 P0: Calibrate: pay 2, move Hound 1/2 from Workshop to Catalogue  (v=0.968)
31 P1: Calibrate: pay 2, move Hound 2/2 from Workshop to Catalogue  (v=0.017)
32 P1: Observe slot 2 (Swan 1/2) for 2 coins, file as Catalogue  (v=-0.364)
33 P0: Observe slot 1 (Crown 1/2) for 1 coin, file as Catalogue  (v=0.99)
34 P1: Calibrate: pay 2, move Swan 1/3 from Workshop to Catalogue  (v=-0.051)
35 P0: Calibrate: pay 2, move Hound 1/3 from Workshop to Catalogue  (v=0.996)
Final position:
history=[8, 14, 0, 4, 11, 19, 5, 10, 12, 23, 1, 21, 2, 20, 9, 13, 15, 7, 16, 3, 22, 6, 17, 18, 7, 3, 18, 12, 13, 12, 13, 13, 22, 23, 22, 24, 15, 12, 49, 27, 14, 12, 27, 27, 12, 13, 27, 27, 14, 12, 47, 27, 12, 12, 38, 39, 14, 12, 29, 37]
P0 view:
Game over. Scores: you 48, opponent 42.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 70. Your Workshop: Hound 0/3, Swan 0/3 (income 7 per night).
Your Catalogue: Crown 5/0, Crown 3/1, Hound 3/1, Swan 5/0, Swan 2/2, Swan 4/1, Hound 1/2, Crown 1/2, Hound 1/3 (25 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
P1 view:
Game over. Scores: you 42, opponent 48.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 49. Your Workshop: Crown 0/3 (income 4 per night).
Your Catalogue: Swan 3/1, Hound 2/1, Crown 2/1, Hound 5/0, Crown 4/1, Crown 2/2, Crown 1/3, Hound 2/2, Swan 1/2, Swan 1/3 (23 points).
Opponent: 11 cards behind their screen; coins and filings hidden.

### game 9001 result [-1.0, 1.0]
 0 P0: Discard Hound 4/1; file Swan 0/3 as Workshop and Swan 4/1 as Catalogue  (v=0.1)
 1 P1: Discard Hound 3/1; file Crown 0/3 as Workshop and Hound 2/2 as Workshop  (v=0.11)
 2 P0: Observe slot 2 (Crown 4/1) for 2 coins, file as Catalogue  (v=0.033)
 3 P1: Observe slot 1 (Crown 1/2) for 1 coin, file as Workshop  (v=0.13)
 4 P0: Observe slot 2 (Hound 1/2) for 2 coins, file as Workshop  (v=0.081)
 5 P1: Observe slot 1 (Hound 2/1) for 1 coin, file as Workshop  (v=0.059)
 6 P1: Observe slot 2 (Crown 5/0) for 2 coins, file as Catalogue  (v=0.118)
 7 P0: Observe slot 1 (Crown 2/2) for 1 coin, file as Workshop  (v=0.173)
 8 P1: Rest: gain 1 coin  (v=0.037)
 9 P0: Rest: gain 1 coin  (v=0.096)
10 P0: Scan: pay 1, look at the top 3 deck cards  (v=-0.008)
11 P0: Leave the scanned cards in place  (v=-0.285)
12 P1: Observe slot 2 (Hound 1/3) for 2 coins, file as Workshop  (v=0.515)
13 P0: Observe slot 1 (Swan 2/1) for 1 coin, file as Workshop  (v=-0.195)
14 P1: Rest: gain 1 coin  (v=0.602)
15 P1: Observe slot 2 (Swan 5/0) for 2 coins, file as Catalogue  (v=0.743)
16 P0: Observe slot 1 (Swan 1/3) for 1 coin, file as Workshop  (v=-0.391)
17 P1: Calibrate: pay 2, move Hound 2/1 from Workshop to Catalogue  (v=0.747)
18 P0: Rest: gain 1 coin  (v=-0.247)
19 P0: Observe slot 2 (Hound 5/0) for 2 coins, file as Catalogue  (v=0.161)
20 P1: Observe slot 1 (Crown 2/1) for 1 coin, file as Catalogue  (v=0.652)
21 P0: Rest: gain 1 coin  (v=0.045)
22 P1: Rest: gain 1 coin  (v=0.755)
23 P1: Observe slot 2 (Swan 2/2) for 2 coins, file as Catalogue  (v=0.766)
24 P0: Observe slot 1 (Crown 1/3) for 1 coin, file as Workshop  (v=0.165)
25 P1: Calibrate: pay 2, move Hound 2/2 from Workshop to Catalogue  (v=0.775)
26 P0: Calibrate: pay 2, move Swan 2/1 from Workshop to Catalogue  (v=0.292)
27 P0: Observe slot 1 (Crown 3/1) for 1 coin, file as Catalogue  (v=0.503)
28 P1: Observe slot 1 (Swan 1/2) for 1 coin, file as Catalogue  (v=0.714)
29 P0: Calibrate: pay 2, move Crown 2/2 from Workshop to Catalogue  (v=0.552)
30 P1: Calibrate: pay 2, move Crown 1/2 from Workshop to Catalogue  (v=0.672)
31 P1: Observe slot 2 (Swan 3/1) for 2 coins, file as Catalogue  (v=0.774)
32 P0: Calibrate: pay 2, move Crown 1/3 from Workshop to Catalogue  (v=0.485)
33 P1: Observe slot 1 (Hound 0/3) for 1 coin, file as Catalogue  (v=0.884)
34 P0: Calibrate: pay 2, move Hound 1/2 from Workshop to Catalogue  (v=0.732)
Final position:
history=[0, 6, 14, 13, 16, 11, 18, 22, 12, 10, 19, 23, 4, 9, 1, 7, 20, 15, 17, 3, 21, 2, 8, 5, 10, 3, 14, 13, 15, 13, 14, 13, 27, 27, 22, 23, 15, 13, 27, 14, 13, 40, 27, 14, 12, 27, 27, 14, 13, 39, 32, 12, 12, 47, 46, 14, 45, 12, 38]
P0 view:
Game over. Scores: you 46, opponent 49.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 63. Your Workshop: Swan 0/3, Swan 1/3 (income 7 per night).
Your Catalogue: Swan 4/1, Crown 4/1, Hound 5/0, Swan 2/1, Crown 3/1, Crown 2/2, Crown 1/3, Hound 1/2 (22 points).
Opponent: 12 cards behind their screen; coins and filings hidden.
P1 view:
Game over. Scores: you 49, opponent 46.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 60. Your Workshop: Crown 0/3, Hound 1/3 (income 7 per night).
Your Catalogue: Crown 5/0, Swan 5/0, Hound 2/1, Crown 2/1, Swan 2/2, Hound 2/2, Swan 1/2, Crown 1/2, Swan 3/1, Hound 0/3 (23 points).
Opponent: 10 cards behind their screen; coins and filings hidden.

### game 9002 result [1.0, -1.0]
 0 P0: Discard Swan 4/1; file Hound 0/3 as Workshop and Swan 2/2 as Workshop  (v=0.089)
 1 P1: Discard Hound 1/2; file Hound 5/0 as Catalogue and Crown 4/1 as Catalogue  (v=0.131)
 2 P0: Observe slot 2 (Crown 5/0) for 2 coins, file as Catalogue  (v=0.063)
 3 P1: Observe slot 3 (Swan 1/3) for 3 coins, file as Workshop  (v=0.226)
 4 P0: Observe slot 2 (Swan 0/3) for 2 coins, file as Workshop  (v=0.213)
 5 P1: Observe slot 1 (Swan 3/1) for 1 coin, file as Catalogue  (v=0.076)
 6 P1: Observe slot 2 (Hound 4/1) for 2 coins, file as Catalogue  (v=0.196)
 7 P0: Observe slot 1 (Swan 1/2) for 1 coin, file as Workshop  (v=0.314)
 8 P1: Rest: gain 1 coin  (v=0.139)
 9 P0: Scan: pay 1, look at the top 3 deck cards  (v=0.287)
10 P0: Move the card at deck position 2 (Crown 0/3) to the bottom of the deck  (v=0.123)
11 P0: Observe slot 2 (Crown 1/3) for 2 coins, file as Workshop  (v=0.11)
12 P1: Observe slot 1 (Hound 1/3) for 1 coin, file as Workshop  (v=0.457)
13 P0: Rest: gain 1 coin  (v=0.141)
14 P1: Rest: gain 1 coin  (v=0.543)
15 P1: Observe slot 2 (Crown 2/2) for 2 coins, file as Workshop  (v=0.402)
16 P0: Observe slot 1 (Hound 3/1) for 1 coin, file as Catalogue  (v=0.344)
17 P1: Rest: gain 1 coin  (v=0.287)
18 P0: Rest: gain 1 coin  (v=0.486)
19 P0: Observe slot 2 (Swan 5/0) for 2 coins, file as Catalogue  (v=0.785)
20 P1: Observe slot 1 (Crown 1/2) for 1 coin, file as Catalogue  (v=-0.096)
21 P0: Calibrate: pay 2, move Swan 2/2 from Workshop to Catalogue  (v=0.796)
22 P1: Rest: gain 1 coin  (v=0.079)
23 P1: Observe slot 1 (Crown 3/1) for 1 coin, file as Catalogue  (v=0.225)
24 P0: Observe slot 1 (Crown 2/1) for 1 coin, file as Catalogue  (v=0.788)
25 P1: Calibrate: pay 2, move Crown 2/2 from Workshop to Catalogue  (v=0.11)
26 P0: Rest: gain 1 coin  (v=0.858)
27 P0: Observe slot 1 (Swan 2/1) for 1 coin, file as Catalogue  (v=0.826)
28 P1: Observe slot 1 (Hound 2/2) for 1 coin, file as Catalogue  (v=0.188)
29 P0: Calibrate: pay 2, move Crown 1/3 from Workshop to Catalogue  (v=0.846)
30 P1: Calibrate: pay 2, move Swan 1/3 from Workshop to Catalogue  (v=0.101)
31 P1: Observe slot 1 (Hound 2/1) for 1 coin, file as Catalogue  (v=-0.148)
32 P0: Observe slot 1 (Crown 0/3) for 1 coin, file as Catalogue  (v=0.895)
33 P1: Rest: gain 1 coin  (v=-0.01)
34 P0: Calibrate: pay 2, move Swan 1/2 from Workshop to Catalogue  (v=0.965)
Final position:
history=[6, 8, 3, 10, 15, 22, 5, 23, 0, 1, 2, 14, 9, 16, 17, 13, 19, 18, 7, 21, 20, 4, 11, 12, 3, 0, 14, 17, 15, 12, 14, 13, 27, 22, 25, 15, 13, 27, 27, 15, 12, 27, 27, 14, 12, 31, 27, 12, 12, 47, 27, 12, 12, 45, 29, 12, 12, 27, 30]
P0 view:
Game over. Scores: you 48, opponent 42.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 73. Your Workshop: Hound 0/3, Swan 0/3 (income 7 per night).
Your Catalogue: Crown 5/0, Hound 3/1, Swan 5/0, Swan 2/2, Crown 2/1, Swan 2/1, Crown 1/3, Crown 0/3, Swan 1/2 (21 points).
Opponent: 11 cards behind their screen; coins and filings hidden.
P1 view:
Game over. Scores: you 42, opponent 48.
Horizon (west to east): empty
Deck: 0 cards.
Your coins: 37. Your Workshop: Hound 1/3 (income 4 per night).
Your Catalogue: Hound 5/0, Crown 4/1, Swan 3/1, Hound 4/1, Crown 1/2, Crown 3/1, Crown 2/2, Hound 2/2, Swan 1/3, Hound 2/1 (27 points).
Opponent: 11 cards behind their screen; coins and filings hidden.

