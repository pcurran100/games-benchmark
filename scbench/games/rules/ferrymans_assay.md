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
