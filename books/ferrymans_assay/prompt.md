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
# Ferryman's Assay

(Players are Player 0, who leads round 1, and Player 1.)

## Components
- 5 goods: Salt, Wool, Tin, Amber, Spice. Each has a price between 1 and 12.
- 20 assay seals, 4 per good, with values **-4, -1, +1, +3**.
- 4 face-down Rumour slots (R1-R4) and 4 face-down Sunk slots (S1-S4).

## Setup
The seals are shuffled. Each player gets 6 seals as a private hand; 4 go face-down to R1-R4 and 4 face-down to S1-S4. Every price starts at 6. Each player starts with 25 coins and 1 crate of each good.

## True values
At the end, each good's value is **V = 6 + the sum of that good's seals in both hands (including declared seals) and the Rumour slots**. **Sunk seals do not count.** So V = 6 + (sum of all 4 of its seals) - (its Sunk seals) = 5 - (its Sunk seals), and V is between 1 and 10.

## Rounds
There are 6 rounds. Player 0 leads rounds 1, 3, 5; Player 1 leads rounds 2, 4, 6. Each round:
1. At the start of rounds 2-5, Rumour slot R(r-1) is revealed to both players, then put face-down in the Settled pile.
2. **Trading:** 8 actions in the order Leader, Other, Other, Leader, Leader, Other, Other, Leader.
3. In rounds 1-5, **Declaration:** each player reveals one seal from hand. The leader first picks a seal face-down; then the other player picks without seeing it; then both are revealed together and put face-down in the Settled pile. Declared seals still count toward values.

## Trading actions (choose one)
- **Buy g:** pay the price P, gain 1 crate of g, then P rises by 1. Illegal if P = 12, if you have fewer than P coins, or if you already hold 5 crates of g.
- **Sell g:** give up 1 crate of g, receive P-1 coins, then P falls by 1. Illegal if P = 1 or if you hold no crate of g. (A buy followed by a sell of the same good returns the price to where it was and nets 0.)
- **Assay Sk:** pay 2 coins and privately look at the seal in Sunk slot k. At most 2 assays per player per game, at most 1 per round, never the same slot twice, and you need at least 2 coins. The opponent sees which slot you assayed but not the seal.
- **Pass.**

## Information
All trades (who, buy or sell, which good, price) and all assays (which slot) are public. You always see your own hand, coins and crates, the current prices, your opponent's hand size and total crate count, and the number of seals in the Settled pile. Each Rumour, each declared seal and each of your assay results is shown **only once**, when it happens; the Settled pile is face-down. The opponent's crates per good and coins are not displayed; they can only be reconstructed from the trade history.

## End and scoring
The game ends after the 8 trading actions of round 6 (58 decisions in total; there is no declaration in round 6). Each player's last seal is revealed. Score = coins + sum over goods of (crates x V). The higher score wins. If scores are tied, the player with more coins wins; if that is also tied, the game is a draw.

## Note
Each good's 4 seals sum to -1, so every seal you have seen (hand, reveals, assays) narrows which seals can be Sunk. The opponent's trades are the evidence about their private seals.


# SELF-PLAY DIGEST
# Annotated self-play digest: ferrymans_assay
12 games of the strongest agent against itself. Seat-0 wins 5, draws 0, seat-1 wins 7. Mean decisions per game: 58.0.

## Most frequent moves by phase (move description: count)
- opening: Pass: 21, Sell 1 Salt for 5 (price then falls to 5): 14, Buy 1 Salt for 5 (price then rises to 6): 13, Buy 1 Spice for 6 (price then rises to 7): 12, Sell 1 Tin for 5 (price then falls to 5): 11, Sell 1 Amber for 5 (price then falls to 5): 10, Buy 1 Amber for 5 (price then rises to 6): 9, Sell 1 Wool for 5 (price then falls to 5): 9, Buy 1 Tin for 5 (price then rises to 6): 9, Buy 1 Amber for 6 (price then rises to 7): 9, Buy 1 Wool for 6 (price then rises to 7): 9, Buy 1 Tin for 6 (price then rises to 7): 9
- middlegame: Pass: 38, Sell 1 Wool for 6 (price then falls to 6): 9, Buy 1 Wool for 6 (price then rises to 7): 8, Buy 1 Amber for 6 (price then rises to 7): 8, Buy 1 Tin for 6 (price then rises to 7): 8, Sell 1 Salt for 6 (price then falls to 6): 8, Sell 1 Amber for 6 (price then falls to 6): 7, Buy 1 Spice for 7 (price then rises to 8): 7, Sell 1 Tin for 6 (price then falls to 6): 7, Sell 1 Spice for 7 (price then falls to 7): 7, Buy 1 Salt for 6 (price then rises to 7): 7, Buy 1 Wool for 5 (price then rises to 6): 7
- endgame: Pass: 29, Sell 1 Tin for 5 (price then falls to 5): 8, Sell 1 Salt for 6 (price then falls to 6): 8, Sell 1 Salt for 5 (price then falls to 5): 7, Sell 1 Amber for 5 (price then falls to 5): 7, Sell 1 Spice for 5 (price then falls to 5): 7, Buy 1 Salt for 5 (price then rises to 6): 6, Buy 1 Spice for 5 (price then rises to 6): 6, Sell 1 Amber for 4 (price then falls to 4): 6, Buy 1 Wool for 7 (price then rises to 8): 5, Sell 1 Spice for 6 (price then falls to 6): 5, Declare (reveal) your seal Wool -1: 5

## Critical moments (largest value swings), with the mover's view
### game 9010, ply 57, player 1: swing +1.57 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: you), trading action 8 of 8; your turn.
Prices: Salt 7, Wool 6, Tin 8, Amber 6, Spice 5
Your hand seals: Salt -4
Your coins: 20. Your crates: Salt 0, Wool 2, Tin 2, Amber 1, Spice 1
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 6 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Buy 1 Tin for 8 (price then rises to 9) (root value 0.934). Top alternatives: Buy 1 Tin for 8 (price then rises to 9) (v=0.962, n=150); Pass (v=0.955, n=124); Buy 1 Amber for 6 (price then rises to 7) (v=0.949, n=105); Buy 1 Wool for 6 (price then rises to 7) (v=0.941, n=84)

### game 9000, ply 40, player 0: swing +1.55 (vs_opponent_view)
Situation:
Round 5 of 6 (leader: you), trading action 1 of 8; your turn.
Prices: Salt 6, Wool 7, Tin 5, Amber 7, Spice 8
Your hand seals: Salt +3, Amber -4
Your coins: 30. Your crates: Salt 1, Wool 3, Tin 0, Amber 0, Spice 0
Your assays used: 0 of 2; you may assay this round
Opponent: 2 seals in hand, 9 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 12 seals.
Chosen: Buy 1 Wool for 7 (price then rises to 8) (root value 0.931). Top alternatives: Buy 1 Wool for 7 (price then rises to 8) (v=0.941, n=481); Pass (v=0.949, n=140); Sell 1 Salt for 5 (price then falls to 5) (v=0.941, n=111); Buy 1 Salt for 6 (price then rises to 7) (v=0.94, n=66)

### game 9000, ply 57, player 1: swing +1.54 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: you), trading action 8 of 8; your turn.
Prices: Salt 5, Wool 6, Tin 5, Amber 9, Spice 6
Your hand seals: Spice +1
Your coins: 3. Your crates: Salt 0, Wool 0, Tin 1, Amber 5, Spice 2
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 3 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Pass (root value 0.543). Top alternatives: Pass (v=0.579, n=428); Sell 1 Amber for 8 (price then falls to 8) (v=0.534, n=119); Sell 1 Spice for 5 (price then falls to 5) (v=0.527, n=103); Assay Sunk slot S2 (pay 2 coins, privately see its seal) (v=0.539, n=103)

### game 9000, ply 56, player 0: swing +1.50 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: opponent), trading action 7 of 8; your turn.
Prices: Salt 6, Wool 6, Tin 5, Amber 9, Spice 6
Your hand seals: Amber -4
Your coins: 31. Your crates: Salt 2, Wool 2, Tin 0, Amber 0, Spice 0
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 8 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Sell 1 Salt for 5 (price then falls to 5) (root value 0.999). Top alternatives: Sell 1 Salt for 5 (price then falls to 5) (v=1.0, n=144); Pass (v=1.0, n=140); Buy 1 Wool for 6 (price then rises to 7) (v=1.0, n=136); Sell 1 Wool for 5 (price then falls to 5) (v=1.0, n=90)

### game 9000, ply 55, player 0: swing +1.49 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: opponent), trading action 6 of 8; your turn.
Prices: Salt 6, Wool 7, Tin 5, Amber 9, Spice 6
Your hand seals: Amber -4
Your coins: 25. Your crates: Salt 2, Wool 3, Tin 0, Amber 0, Spice 0
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 8 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Sell 1 Wool for 6 (price then falls to 6) (root value 0.996). Top alternatives: Sell 1 Wool for 6 (price then falls to 6) (v=0.998, n=225); Sell 1 Salt for 5 (price then falls to 5) (v=0.998, n=136); Pass (v=0.998, n=133); Buy 1 Spice for 6 (price then rises to 7) (v=0.995, n=77)

### game 9010, ply 54, player 1: swing +1.48 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: you), trading action 5 of 8; your turn.
Prices: Salt 7, Wool 6, Tin 8, Amber 6, Spice 4
Your hand seals: Salt -4
Your coins: 24. Your crates: Salt 0, Wool 2, Tin 2, Amber 1, Spice 0
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 6 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Buy 1 Spice for 4 (price then rises to 5) (root value 0.838). Top alternatives: Buy 1 Spice for 4 (price then rises to 5) (v=0.877, n=510); Sell 1 Wool for 5 (price then falls to 5) (v=0.85, n=142); Buy 1 Amber for 6 (price then rises to 7) (v=0.844, n=116); Pass (v=0.826, n=83)

### game 9010, ply 56, player 0: swing +1.48 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: opponent), trading action 7 of 8; your turn.
Prices: Salt 7, Wool 6, Tin 7, Amber 6, Spice 5
Your hand seals: Salt +3
Your coins: 23. Your crates: Salt 3, Wool 0, Tin 1, Amber 1, Spice 0
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 6 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Buy 1 Tin for 7 (price then rises to 8) (root value 0.639). Top alternatives: Buy 1 Tin for 7 (price then rises to 8) (v=0.681, n=594); Buy 1 Salt for 7 (price then rises to 8) (v=0.633, n=302); Sell 1 Amber for 5 (price then falls to 5) (v=0.644, n=45); Pass (v=0.371, n=15)

### game 9000, ply 53, player 1: swing +1.47 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: you), trading action 4 of 8; your turn.
Prices: Salt 6, Wool 7, Tin 5, Amber 8, Spice 7
Your hand seals: Spice +1
Your coins: 5. Your crates: Salt 0, Wool 0, Tin 1, Amber 4, Spice 3
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 5 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Sell 1 Spice for 6 (price then falls to 6) (root value 0.526). Top alternatives: Sell 1 Spice for 6 (price then falls to 6) (v=0.572, n=663); Pass (v=0.514, n=145); Sell 1 Tin for 4 (price then falls to 4) (v=0.441, n=110); Assay Sunk slot S4 (pay 2 coins, privately see its seal) (v=0.445, n=41)

### game 9000, ply 39, player 0: swing +1.45 (vs_opponent_view)
Situation:
Round 4 of 6 (leader: opponent), declaration step (the leader has already chosen a seal face-down); your turn.
Prices: Salt 6, Wool 7, Tin 5, Amber 7, Spice 8
Your hand seals: Salt +3, Amber -4, Spice -4
Your coins: 30. Your crates: Salt 1, Wool 3, Tin 0, Amber 0, Spice 0
Your assays used: 0 of 2; you may assay this round
Opponent: 3 seals in hand, 9 crates in total (covered hold).
Face-down: Rumour slots R4; Sunk slots S1-S4; Settled pile holds 9 seals.
Chosen: Declare (reveal) your seal Spice -4 (root value 0.825). Top alternatives: Declare (reveal) your seal Spice -4 (v=0.848, n=737); Declare (reveal) your seal Salt +3 (v=0.808, n=205); Declare (reveal) your seal Amber -4 (v=0.594, n=57)

### game 9010, ply 55, player 0: swing +1.45 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: opponent), trading action 6 of 8; your turn.
Prices: Salt 7, Wool 6, Tin 8, Amber 6, Spice 5
Your hand seals: Salt +3
Your coins: 16. Your crates: Salt 3, Wool 0, Tin 2, Amber 1, Spice 0
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 6 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Sell 1 Tin for 7 (price then falls to 7) (root value 0.61). Top alternatives: Sell 1 Tin for 7 (price then falls to 7) (v=0.647, n=574); Buy 1 Salt for 7 (price then rises to 8) (v=0.626, n=150); Buy 1 Wool for 6 (price then rises to 7) (v=0.608, n=66); Buy 1 Amber for 6 (price then rises to 7) (v=0.561, n=57)

### game 9000, ply 54, player 1: swing +1.45 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: you), trading action 5 of 8; your turn.
Prices: Salt 6, Wool 7, Tin 5, Amber 8, Spice 6
Your hand seals: Spice +1
Your coins: 11. Your crates: Salt 0, Wool 0, Tin 1, Amber 4, Spice 2
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 5 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Buy 1 Amber for 8 (price then rises to 9) (root value 0.498). Top alternatives: Buy 1 Amber for 8 (price then rises to 9) (v=0.545, n=592); Buy 1 Spice for 6 (price then rises to 7) (v=0.502, n=198); Sell 1 Spice for 5 (price then falls to 5) (v=0.485, n=74); Assay Sunk slot S1 (pay 2 coins, privately see its seal) (v=0.451, n=31)

### game 9007, ply 57, player 1: swing +1.44 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: you), trading action 8 of 8; your turn.
Prices: Salt 6, Wool 6, Tin 5, Amber 5, Spice 8
Your hand seals: Spice -4
Your coins: 42. Your crates: Salt 1, Wool 0, Tin 0, Amber 1, Spice 0
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 8 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Buy 1 Wool for 6 (price then rises to 7) (root value 0.995). Top alternatives: Buy 1 Wool for 6 (price then rises to 7) (v=1.0, n=94); Buy 1 Amber for 5 (price then rises to 6) (v=1.0, n=94); Sell 1 Salt for 5 (price then falls to 5) (v=1.0, n=94); Buy 1 Salt for 6 (price then rises to 7) (v=1.0, n=93)

### game 9000, ply 52, player 0: swing +1.43 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: opponent), trading action 3 of 8; your turn.
Prices: Salt 6, Wool 8, Tin 5, Amber 8, Spice 7
Your hand seals: Amber -4
Your coins: 18. Your crates: Salt 2, Wool 4, Tin 0, Amber 0, Spice 0
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 8 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Sell 1 Wool for 7 (price then falls to 7) (root value 0.947). Top alternatives: Sell 1 Wool for 7 (price then falls to 7) (v=0.975, n=428); Buy 1 Tin for 5 (price then rises to 6) (v=0.95, n=144); Sell 1 Salt for 5 (price then falls to 5) (v=0.952, n=142); Pass (v=0.95, n=122)

### game 9010, ply 51, player 0: swing +1.43 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: opponent), trading action 2 of 8; your turn.
Prices: Salt 8, Wool 6, Tin 8, Amber 7, Spice 4
Your hand seals: Salt +3
Your coins: 3. Your crates: Salt 4, Wool 0, Tin 2, Amber 2, Spice 0
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 5 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Sell 1 Salt for 7 (price then falls to 7) (root value 0.642). Top alternatives: Sell 1 Salt for 7 (price then falls to 7) (v=0.652, n=515); Sell 1 Amber for 6 (price then falls to 6) (v=0.651, n=202); Sell 1 Tin for 7 (price then falls to 7) (v=0.639, n=110); Assay Sunk slot S4 (pay 2 coins, privately see its seal) (v=0.706, n=97)

### game 9010, ply 52, player 0: swing +1.43 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: opponent), trading action 3 of 8; your turn.
Prices: Salt 7, Wool 6, Tin 8, Amber 7, Spice 4
Your hand seals: Salt +3
Your coins: 10. Your crates: Salt 3, Wool 0, Tin 2, Amber 2, Spice 0
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 5 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Sell 1 Amber for 6 (price then falls to 6) (root value 0.641). Top alternatives: Sell 1 Amber for 6 (price then falls to 6) (v=0.66, n=268); Buy 1 Salt for 7 (price then rises to 8) (v=0.644, n=263); Assay Sunk slot S4 (pay 2 coins, privately see its seal) (v=0.673, n=239); Buy 1 Spice for 4 (price then rises to 5) (v=0.675, n=97)

### game 9000, ply 50, player 1: swing +1.42 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: you), trading action 1 of 8; your turn.
Prices: Salt 6, Wool 9, Tin 5, Amber 7, Spice 7
Your hand seals: Spice +1
Your coins: 12. Your crates: Salt 0, Wool 0, Tin 1, Amber 3, Spice 3
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 7 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Buy 1 Amber for 7 (price then rises to 8) (root value 0.484). Top alternatives: Buy 1 Amber for 7 (price then rises to 8) (v=0.536, n=629); Assay Sunk slot S4 (pay 2 coins, privately see its seal) (v=0.437, n=66); Assay Sunk slot S1 (pay 2 coins, privately see its seal) (v=0.418, n=55); Buy 1 Tin for 5 (price then rises to 6) (v=0.398, n=51)

### game 9000, ply 37, player 1: swing +1.41 (vs_opponent_view)
Situation:
Round 4 of 6 (leader: you), trading action 8 of 8; your turn.
Prices: Salt 6, Wool 7, Tin 5, Amber 7, Spice 8
Your hand seals: Wool -4, Tin +3, Spice +1
Your coins: 0. Your crates: Salt 1, Wool 0, Tin 1, Amber 3, Spice 4
Your assays used: 0 of 2; you may assay this round
Opponent: 3 seals in hand, 4 crates in total (covered hold).
Face-down: Rumour slots R4; Sunk slots S1-S4; Settled pile holds 9 seals.
Chosen: Pass (root value 0.637). Top alternatives: Pass (v=0.673, n=654); Sell 1 Spice for 7 (price then falls to 7) (v=0.606, n=195); Sell 1 Tin for 4 (price then falls to 4) (v=0.547, n=71); Sell 1 Salt for 5 (price then falls to 5) (v=0.504, n=55)

### game 9010, ply 53, player 1: swing +1.41 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: you), trading action 4 of 8; your turn.
Prices: Salt 7, Wool 6, Tin 8, Amber 6, Spice 4
Your hand seals: Salt -4
Your coins: 24. Your crates: Salt 0, Wool 2, Tin 2, Amber 1, Spice 0
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 6 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Pass (root value 0.765). Top alternatives: Pass (v=0.796, n=255); Buy 1 Spice for 4 (price then rises to 5) (v=0.785, n=247); Sell 1 Wool for 5 (price then falls to 5) (v=0.765, n=100); Buy 1 Amber for 6 (price then rises to 7) (v=0.767, n=98)

### game 9000, ply 51, player 0: swing +1.40 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: opponent), trading action 2 of 8; your turn.
Prices: Salt 6, Wool 9, Tin 5, Amber 8, Spice 7
Your hand seals: Amber -4
Your coins: 10. Your crates: Salt 2, Wool 5, Tin 0, Amber 0, Spice 0
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 8 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Sell 1 Wool for 8 (price then falls to 8) (root value 0.916). Top alternatives: Sell 1 Wool for 8 (price then falls to 8) (v=0.945, n=690); Buy 1 Salt for 6 (price then rises to 7) (v=0.914, n=66); Pass (v=0.877, n=63); Assay Sunk slot S4 (pay 2 coins, privately see its seal) (v=0.894, n=51)

### game 9000, ply 38, player 1: swing +1.39 (vs_opponent_view)
Situation:
Round 4 of 6 (leader: you), declaration step (leader chooses first, face-down); your turn.
Prices: Salt 6, Wool 7, Tin 5, Amber 7, Spice 8
Your hand seals: Wool -4, Tin +3, Spice +1
Your coins: 0. Your crates: Salt 1, Wool 0, Tin 1, Amber 3, Spice 4
Your assays used: 0 of 2; you may assay this round
Opponent: 3 seals in hand, 4 crates in total (covered hold).
Face-down: Rumour slots R4; Sunk slots S1-S4; Settled pile holds 9 seals.
Chosen: Declare (reveal) your seal Tin +3 (root value 0.623). Top alternatives: Declare (reveal) your seal Tin +3 (v=0.651, n=731); Declare (reveal) your seal Wool -4 (v=0.559, n=153); Declare (reveal) your seal Spice +1 (v=0.525, n=115)

### game 9010, ply 40, player 0: swing +1.38 (vs_opponent_view)
Situation:
Round 5 of 6 (leader: you), trading action 1 of 8; your turn.
Prices: Salt 9, Wool 6, Tin 7, Amber 6, Spice 7
Your hand seals: Salt +3, Tin -1
Your coins: 8. Your crates: Salt 5, Wool 0, Tin 1, Amber 1, Spice 0
Your assays used: 0 of 2; you may assay this round
Opponent: 2 seals in hand, 8 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 12 seals.
Chosen: Buy 1 Tin for 7 (price then rises to 8) (root value 0.49). Top alternatives: Buy 1 Tin for 7 (price then rises to 8) (v=0.536, n=378); Sell 1 Salt for 8 (price then falls to 8) (v=0.474, n=333); Assay Sunk slot S3 (pay 2 coins, privately see its seal) (v=0.499, n=99); Buy 1 Amber for 6 (price then rises to 7) (v=0.482, n=96)

### game 9000, ply 46, player 1: swing +1.38 (vs_opponent_view)
Situation:
Round 5 of 6 (leader: opponent), trading action 7 of 8; your turn.
Prices: Salt 6, Wool 9, Tin 4, Amber 7, Spice 7
Your hand seals: Wool -4, Spice +1
Your coins: 16. Your crates: Salt 0, Wool 0, Tin 0, Amber 3, Spice 3
Your assays used: 0 of 2; you may assay this round
Opponent: 2 seals in hand, 7 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 12 seals.
Chosen: Buy 1 Tin for 4 (price then rises to 5) (root value 0.424). Top alternatives: Buy 1 Tin for 4 (price then rises to 5) (v=0.464, n=502); Pass (v=0.439, n=207); Buy 1 Amber for 7 (price then rises to 8) (v=0.384, n=110); Buy 1 Spice for 7 (price then rises to 8) (v=0.417, n=77)

### game 9007, ply 56, player 0: swing +1.37 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: opponent), trading action 7 of 8; your turn.
Prices: Salt 6, Wool 6, Tin 5, Amber 5, Spice 8
Your hand seals: Amber +1
Your coins: 5. Your crates: Salt 1, Wool 2, Tin 1, Amber 0, Spice 4
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 2 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Pass (root value 0.445). Top alternatives: Pass (v=0.497, n=551); Sell 1 Tin for 4 (price then falls to 4) (v=0.429, n=307); Buy 1 Amber for 5 (price then rises to 6) (v=0.371, n=50); Sell 1 Salt for 5 (price then falls to 5) (v=0.358, n=30)

### game 9000, ply 49, player 1: swing +1.37 (vs_opponent_view)
Situation:
Round 5 of 6 (leader: opponent), declaration step (the leader has already chosen a seal face-down); your turn.
Prices: Salt 6, Wool 9, Tin 5, Amber 7, Spice 7
Your hand seals: Wool -4, Spice +1
Your coins: 12. Your crates: Salt 0, Wool 0, Tin 1, Amber 3, Spice 3
Your assays used: 0 of 2; you may assay this round
Opponent: 2 seals in hand, 7 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 12 seals.
Chosen: Declare (reveal) your seal Wool -4 (root value 0.433). Top alternatives: Declare (reveal) your seal Wool -4 (v=0.452, n=757); Declare (reveal) your seal Spice +1 (v=0.371, n=242)

### game 9007, ply 55, player 0: swing +1.36 (vs_opponent_view)
Situation:
Round 6 of 6 (leader: opponent), trading action 6 of 8; your turn.
Prices: Salt 6, Wool 6, Tin 5, Amber 5, Spice 8
Your hand seals: Amber +1
Your coins: 5. Your crates: Salt 1, Wool 2, Tin 1, Amber 0, Spice 4
Your assays used: 0 of 2; you may assay this round
Opponent: 1 seals in hand, 2 crates in total (covered hold).
Face-down: Rumour slots none left; Sunk slots S1-S4; Settled pile holds 14 seals.
Chosen: Pass (root value 0.438). Top alternatives: Pass (v=0.479, n=703); Sell 1 Tin for 4 (price then falls to 4) (v=0.402, n=153); Sell 1 Wool for 5 (price then falls to 5) (v=0.364, n=45); Buy 1 Amber for 5 (price then rises to 6) (v=0.27, n=25)

## Example complete games (move list with values)
### game 9000 result [1.0, -1.0]
 0 P0: Sell 1 Amber for 5 (price then falls to 5)  (v=-0.137)
 1 P1: Buy 1 Amber for 5 (price then rises to 6)  (v=0.02)
 2 P1: Buy 1 Spice for 6 (price then rises to 7)  (v=0.042)
 3 P0: Sell 1 Spice for 6 (price then falls to 6)  (v=0.233)
 4 P0: Sell 1 Salt for 5 (price then falls to 5)  (v=0.27)
 5 P1: Pass  (v=0.107)
 6 P1: Sell 1 Wool for 5 (price then falls to 5)  (v=0.163)
 7 P0: Buy 1 Wool for 5 (price then rises to 6)  (v=0.479)
 8 P0: Declare (reveal) your seal Tin -1  (v=0.509)
 9 P1: Declare (reveal) your seal Spice +3  (v=0.213)
10 P1: Buy 1 Spice for 6 (price then rises to 7)  (v=0.297)
11 P0: Sell 1 Tin for 5 (price then falls to 5)  (v=0.391)
12 P0: Buy 1 Tin for 5 (price then rises to 6)  (v=0.422)
13 P1: Buy 1 Salt for 5 (price then rises to 6)  (v=0.388)
14 P1: Buy 1 Amber for 6 (price then rises to 7)  (v=0.436)
15 P0: Buy 1 Wool for 6 (price then rises to 7)  (v=0.404)
16 P0: Sell 1 Tin for 5 (price then falls to 5)  (v=0.408)
17 P1: Pass  (v=0.445)
18 P1: Declare (reveal) your seal Salt -1  (v=0.465)
19 P0: Declare (reveal) your seal Wool +1  (v=0.457)
20 P0: Pass  (v=0.403)
21 P1: Pass  (v=0.566)
22 P1: Pass  (v=0.591)
23 P0: Sell 1 Wool for 6 (price then falls to 6)  (v=0.361)
24 P0: Buy 1 Wool for 6 (price then rises to 7)  (v=0.408)
25 P1: Pass  (v=0.573)
26 P1: Sell 1 Amber for 6 (price then falls to 6)  (v=0.573)
27 P0: Pass  (v=0.355)
28 P0: Declare (reveal) your seal Salt -4  (v=0.426)
29 P1: Declare (reveal) your seal Tin -4  (v=0.534)
30 P1: Buy 1 Amber for 6 (price then rises to 7)  (v=0.477)
31 P0: Pass  (v=0.665)
32 P0: Sell 1 Wool for 6 (price then falls to 6)  (v=0.679)
33 P1: Sell 1 Salt for 5 (price then falls to 5)  (v=0.521)
34 P1: Buy 1 Spice for 7 (price then rises to 8)  (v=0.582)
35 P0: Buy 1 Salt for 5 (price then rises to 6)  (v=0.684)
36 P0: Buy 1 Wool for 6 (price then rises to 7)  (v=0.77)
37 P1: Pass  (v=0.637)
38 P1: Declare (reveal) your seal Tin +3  (v=0.623)
39 P0: Declare (reveal) your seal Spice -4  (v=0.825)
40 P0: Buy 1 Wool for 7 (price then rises to 8)  (v=0.931)
41 P1: Sell 1 Salt for 5 (price then falls to 5)  (v=0.305)
42 P1: Sell 1 Tin for 4 (price then falls to 4)  (v=0.255)
43 P0: Buy 1 Salt for 5 (price then rises to 6)  (v=0.945)
44 P0: Buy 1 Wool for 8 (price then rises to 9)  (v=0.951)
45 P1: Sell 1 Spice for 7 (price then falls to 7)  (v=0.359)
46 P1: Buy 1 Tin for 4 (price then rises to 5)  (v=0.424)
47 P0: Pass  (v=0.935)
48 P0: Declare (reveal) your seal Salt +3  (v=0.934)
49 P1: Declare (reveal) your seal Wool -4  (v=0.433)
50 P1: Buy 1 Amber for 7 (price then rises to 8)  (v=0.484)
51 P0: Sell 1 Wool for 8 (price then falls to 8)  (v=0.916)
52 P0: Sell 1 Wool for 7 (price then falls to 7)  (v=0.947)
53 P1: Sell 1 Spice for 6 (price then falls to 6)  (v=0.526)
54 P1: Buy 1 Amber for 8 (price then rises to 9)  (v=0.498)
55 P0: Sell 1 Wool for 6 (price then falls to 6)  (v=0.996)
56 P0: Sell 1 Salt for 5 (price then falls to 5)  (v=0.999)
57 P1: Pass  (v=0.543)
Final position:
history=[6, 12, 0, 3, 9, 16, 4, 8, 11, 19, 1, 18, 2, 15, 7, 13, 10, 14, 5, 17, 8, 3, 4, 9, 5, 14, 6, 1, 24, 34, 4, 7, 2, 0, 3, 1, 7, 14, 16, 21, 14, 14, 14, 6, 1, 14, 8, 14, 15, 23, 3, 14, 6, 5, 4, 0, 1, 14, 26, 31, 1, 5, 7, 0, 1, 9, 2, 14, 18, 19, 3, 6, 6, 9, 3, 6, 5, 14]
P0 view:
Game over. Scores: you 53, opponent 39.
P1 view:
Game over. Scores: you 39, opponent 53.

### game 9001 result [-1.0, 1.0]
 0 P0: Sell 1 Amber for 5 (price then falls to 5)  (v=-0.063)
 1 P1: Buy 1 Amber for 5 (price then rises to 6)  (v=0.103)
 2 P1: Sell 1 Spice for 5 (price then falls to 5)  (v=0.028)
 3 P0: Sell 1 Salt for 5 (price then falls to 5)  (v=0.167)
 4 P0: Buy 1 Spice for 5 (price then rises to 6)  (v=0.126)
 5 P1: Buy 1 Salt for 5 (price then rises to 6)  (v=0.2)
 6 P1: Buy 1 Wool for 6 (price then rises to 7)  (v=0.186)
 7 P0: Sell 1 Wool for 6 (price then falls to 6)  (v=0.368)
 8 P0: Declare (reveal) your seal Tin -1  (v=0.339)
 9 P1: Declare (reveal) your seal Tin +1  (v=0.209)
10 P1: Buy 1 Wool for 6 (price then rises to 7)  (v=0.352)
11 P0: Buy 1 Tin for 6 (price then rises to 7)  (v=0.198)
12 P0: Buy 1 Spice for 6 (price then rises to 7)  (v=0.265)
13 P1: Buy 1 Salt for 6 (price then rises to 7)  (v=0.418)
14 P1: Sell 1 Tin for 6 (price then falls to 6)  (v=0.425)
15 P0: Sell 1 Spice for 6 (price then falls to 6)  (v=0.265)
16 P0: Buy 1 Tin for 6 (price then rises to 7)  (v=0.291)
17 P1: Buy 1 Amber for 6 (price then rises to 7)  (v=0.456)
18 P1: Declare (reveal) your seal Spice -4  (v=0.511)
19 P0: Declare (reveal) your seal Wool -1  (v=0.376)
20 P0: Sell 1 Tin for 6 (price then falls to 6)  (v=-0.136)
21 P1: Pass  (v=0.723)
22 P1: Pass  (v=0.765)
23 P0: Pass  (v=-0.154)
24 P0: Sell 1 Tin for 5 (price then falls to 5)  (v=-0.163)
25 P1: Sell 1 Wool for 6 (price then falls to 6)  (v=0.73)
26 P1: Buy 1 Wool for 6 (price then rises to 7)  (v=0.764)
27 P0: Pass  (v=-0.124)
28 P0: Declare (reveal) your seal Amber -4  (v=-0.156)
29 P1: Declare (reveal) your seal Amber +3  (v=0.788)
30 P1: Pass  (v=0.675)
31 P0: Buy 1 Tin for 5 (price then rises to 6)  (v=-0.186)
32 P0: Pass  (v=-0.179)
33 P1: Sell 1 Amber for 6 (price then falls to 6)  (v=0.655)
34 P1: Buy 1 Salt for 7 (price then rises to 8)  (v=0.669)
35 P0: Sell 1 Tin for 5 (price then falls to 5)  (v=-0.171)
36 P0: Pass  (v=-0.15)
37 P1: Sell 1 Salt for 7 (price then falls to 7)  (v=0.641)
38 P1: Declare (reveal) your seal Spice +1  (v=0.662)
39 P0: Declare (reveal) your seal Tin +3  (v=-0.088)
40 P0: Buy 1 Tin for 5 (price then rises to 6)  (v=-0.182)
41 P1: Buy 1 Wool for 7 (price then rises to 8)  (v=0.82)
42 P1: Sell 1 Amber for 5 (price then falls to 5)  (v=0.825)
43 P0: Sell 1 Spice for 5 (price then falls to 5)  (v=-0.171)
44 P0: Sell 1 Tin for 5 (price then falls to 5)  (v=-0.13)
45 P1: Sell 1 Wool for 7 (price then falls to 7)  (v=0.821)
46 P1: Buy 1 Wool for 7 (price then rises to 8)  (v=0.852)
47 P0: Sell 1 Spice for 4 (price then falls to 4)  (v=-0.039)
48 P0: Declare (reveal) your seal Salt -4  (v=-0.082)
49 P1: Declare (reveal) your seal Spice +3  (v=0.854)
50 P1: Buy 1 Spice for 4 (price then rises to 5)  (v=0.691)
51 P0: Buy 1 Tin for 5 (price then rises to 6)  (v=-0.308)
52 P0: Sell 1 Tin for 5 (price then falls to 5)  (v=-0.286)
53 P1: Sell 1 Salt for 6 (price then falls to 6)  (v=0.695)
54 P1: Buy 1 Spice for 5 (price then rises to 6)  (v=0.712)
55 P0: Buy 1 Amber for 5 (price then rises to 6)  (v=-0.414)
56 P0: Sell 1 Amber for 5 (price then falls to 5)  (v=-0.444)
57 P1: Sell 1 Wool for 7 (price then falls to 7)  (v=0.869)
Final position:
history=[0, 5, 12, 11, 13, 9, 15, 18, 10, 7, 16, 19, 3, 8, 1, 6, 17, 4, 14, 2, 8, 3, 9, 5, 4, 0, 1, 6, 24, 25, 1, 2, 4, 0, 7, 9, 2, 3, 31, 20, 7, 14, 14, 14, 7, 6, 1, 14, 27, 30, 14, 2, 14, 8, 0, 7, 14, 5, 33, 26, 2, 1, 8, 9, 7, 6, 1, 9, 15, 34, 4, 2, 7, 5, 4, 3, 8, 6]
P0 view:
Game over. Scores: you 49, opponent 61.
P1 view:
Game over. Scores: you 61, opponent 49.

### game 9002 result [1.0, -1.0]
 0 P0: Sell 1 Tin for 5 (price then falls to 5)  (v=-0.203)
 1 P1: Buy 1 Tin for 5 (price then rises to 6)  (v=0.035)
 2 P1: Sell 1 Wool for 5 (price then falls to 5)  (v=0.086)
 3 P0: Sell 1 Amber for 5 (price then falls to 5)  (v=0.053)
 4 P0: Pass  (v=-0.02)
 5 P1: Sell 1 Salt for 5 (price then falls to 5)  (v=0.091)
 6 P1: Buy 1 Tin for 6 (price then rises to 7)  (v=0.134)
 7 P0: Buy 1 Salt for 5 (price then rises to 6)  (v=0.324)
 8 P0: Declare (reveal) your seal Spice +1  (v=0.322)
 9 P1: Declare (reveal) your seal Amber -4  (v=0.18)
10 P1: Sell 1 Tin for 6 (price then falls to 6)  (v=0.099)
11 P0: Buy 1 Spice for 6 (price then rises to 7)  (v=0.413)
12 P0: Buy 1 Wool for 5 (price then rises to 6)  (v=0.46)
13 P1: Pass  (v=-0.013)
14 P1: Sell 1 Spice for 6 (price then falls to 6)  (v=0.032)
15 P0: Buy 1 Spice for 6 (price then rises to 7)  (v=0.469)
16 P0: Buy 1 Wool for 6 (price then rises to 7)  (v=0.534)
17 P1: Sell 1 Tin for 5 (price then falls to 5)  (v=-0.056)
18 P1: Declare (reveal) your seal Salt -4  (v=-0.114)
19 P0: Declare (reveal) your seal Amber -1  (v=0.574)
20 P0: Buy 1 Spice for 7 (price then rises to 8)  (v=0.449)
21 P1: Pass  (v=-0.156)
22 P1: Buy 1 Tin for 5 (price then rises to 6)  (v=-0.1)
23 P0: Sell 1 Spice for 7 (price then falls to 7)  (v=0.452)
24 P0: Sell 1 Salt for 5 (price then falls to 5)  (v=0.485)
25 P1: Buy 1 Tin for 6 (price then rises to 7)  (v=-0.075)
26 P1: Buy 1 Amber for 5 (price then rises to 6)  (v=-0.086)
27 P0: Buy 1 Salt for 5 (price then rises to 6)  (v=0.479)
28 P0: Declare (reveal) your seal Wool +3  (v=0.497)
29 P1: Declare (reveal) your seal Spice +3  (v=-0.029)
30 P1: Buy 1 Spice for 7 (price then rises to 8)  (v=-0.199)
31 P0: Sell 1 Salt for 5 (price then falls to 5)  (v=0.717)
32 P0: Sell 1 Salt for 4 (price then falls to 4)  (v=0.691)
33 P1: Sell 1 Spice for 7 (price then falls to 7)  (v=-0.171)
34 P1: Pass  (v=-0.159)
35 P0: Sell 1 Wool for 6 (price then falls to 6)  (v=0.652)
36 P0: Buy 1 Salt for 4 (price then rises to 5)  (v=0.64)
37 P1: Buy 1 Spice for 7 (price then rises to 8)  (v=-0.215)
38 P1: Declare (reveal) your seal Salt +3  (v=-0.19)
39 P0: Declare (reveal) your seal Wool -1  (v=0.769)
40 P0: Buy 1 Wool for 6 (price then rises to 7)  (v=0.909)
41 P1: Buy 1 Amber for 6 (price then rises to 7)  (v=0.108)
42 P1: Buy 1 Tin for 7 (price then rises to 8)  (v=0.062)
43 P0: Buy 1 Salt for 5 (price then rises to 6)  (v=0.955)
44 P0: Sell 1 Wool for 6 (price then falls to 6)  (v=0.971)
45 P1: Pass  (v=0.109)
46 P1: Sell 1 Amber for 6 (price then falls to 6)  (v=0.077)
47 P0: Sell 1 Wool for 5 (price then falls to 5)  (v=0.981)
48 P0: Declare (reveal) your seal Tin -4  (v=0.964)
49 P1: Declare (reveal) your seal Salt -1  (v=0.077)
50 P1: Sell 1 Tin for 7 (price then falls to 7)  (v=-0.881)
51 P0: Buy 1 Wool for 5 (price then rises to 6)  (v=0.975)
52 P0: Buy 1 Wool for 6 (price then rises to 7)  (v=0.987)
53 P1: Sell 1 Tin for 6 (price then falls to 6)  (v=-0.674)
54 P1: Sell 1 Tin for 5 (price then falls to 5)  (v=-0.645)
55 P0: Sell 1 Salt for 5 (price then falls to 5)  (v=0.943)
56 P0: Buy 1 Spice for 8 (price then rises to 9)  (v=0.976)
57 P1: Pass  (v=-0.577)
Final position:
history=[5, 7, 2, 8, 13, 18, 4, 19, 0, 1, 3, 12, 9, 14, 15, 11, 16, 10, 6, 17, 7, 2, 6, 8, 14, 5, 2, 0, 33, 27, 7, 4, 1, 14, 9, 4, 1, 7, 15, 28, 4, 14, 2, 9, 5, 2, 3, 0, 22, 34, 4, 5, 5, 9, 14, 6, 0, 4, 18, 20, 1, 3, 2, 0, 6, 14, 8, 6, 23, 16, 7, 1, 1, 7, 7, 5, 4, 14]
P0 view:
Game over. Scores: you 61, opponent 53.
P1 view:
Game over. Scores: you 53, opponent 61.

