# Switchyard Harvest

Two players: Player 0 (moves first) and Player 1.

## Components
- A binary switch tree: S1 (level 1) → S2/S3 (level 2) → S4–S7 (level 3) → 8 silos A–H. Switch Sk pointing Left sends wagons to S(2k), Right to S(2k+1); S4→A/B, S5→C/D, S6→E/F, S7→G/H.
- 8 silos, each with a crop (Wheat, Corn, Grape, Apple; 2 silos per crop) and a base value. A crop's two silos have values {2,5} or {3,4}.
- 24 wagon cards (6 of each crop). 6 lever tokens per player.

## Setup (random, public except hands)
Silo crops are placed randomly so that a crop's two silos never share a level-3 switch. Each crop gets values {2,5} or {3,4}, in random order. Every switch is set randomly to L or R. Each player is dealt 9 wagons secretly; the other 6 cards are unused and never seen.

## Structure
Two Harvests of 11 turns each; turns alternate. Player 0 takes turn 1 of Harvest 1, Player 1 takes turn 1 of Harvest 2. Turns 1–8 of a Harvest are dispatch turns (each player dispatches 4 wagons per Harvest); turns 9–11 are flush turns. Switches, silo contents and tokens carry over. The game is exactly 22 turns.

## A turn (in order)
1. **Throw (optional).** Spend 1 lever token to flip any one switch S1–S7, or pass. With no tokens you must pass.
2. **Advance (automatic).** Every wagon in the network moves one node along the setting of the switch it sits on. A wagon leaving a level-3 switch enters a silo and is revealed. If its crop matches the silo, its owner scores 1 delivery point immediately; otherwise it stays there as *spoilage*.
3. **Dispatch (turns 1–8 only).** Place one wagon of your choice from your hand face down on S1. Your 9th wagon is never played.

So a wagon dispatched on your turn leaves S1 on the opponent's next turn (after the opponent's throw), leaves its level-2 switch on your following turn (after your throw), and enters a silo on the opponent's turn after that (after their throw). A throw stays in place and affects every later wagon reaching that switch.

## Information
Public: switches, tokens, all throws, silos, the owner of each wagon in transit, and every arrived wagon's crop. Private: your own hand and the crops of your own wagons in transit. The opponent only learns that you dispatched a face-down wagon.

## Scoring and end
After turn 11 of Harvest 2 the network is empty and the game ends. Each silo's effective value is its base value minus its spoilage wagons (minimum 0). The player with strictly more matching wagons in a silo scores its effective value; a tie scores nothing. Total = delivery points + silo scores. Higher total wins. If totals tie, the player with more matching deliveries wins; if that also ties, the game is a draw.
