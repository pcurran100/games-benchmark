# Weighbridge Night

Two porters, Player 0 (Amber) and Player 1 (Jade), work rows of identical sealed crates that edge toward a night-market gate. {E} rows pass through the gate, one per night; up to {D} rows are on the street at once.

## Crates and rows
- A row has 9 lanes: lane 1 is west, lane 9 is east. Lanes 1-3 are Player 0's stall, lanes 7-9 are Player 1's stall, lanes 4-6 are the Square.
- A row holds 9 crates: for each seal (Amber, Jade, Grey) one Light (weight 1-3), one Middle (4-6) and one Heavy (7-9) crate. All 9 weights in a row are different. Chance assigns the weights and deals the crates into the lanes at random. All crates look the same.
- Rows have permanent numbers (#1, #2, ...). Rows #1 to #{D} start on the street at positions 1 to {D} (position 1 is at the gate); the rest wait in stock.
- **Slips (private):** when a row is dealt, each player learns the lane and weight of every crate of its own seal (Player 0 Amber, Player 1 Jade) in that row. Nobody is told anything about Grey crates or the opponent's crates.

## A night
Player 0 is on duty on odd nights, Player 1 on even nights. The porter on duty takes one action on every row on the street, starting with the row at the gate and working outwards. An action is one of:
- **Cross** lanes g|g+1: the two crates swap.
- **West-weigh** lanes g|g+1: the heavier of the two crates ends in lane g.
- **East-weigh** lanes g|g+1: the heavier of the two crates ends in lane g+1.
- **Lantern**, then choose a lane: you privately see the seal and weight of the crate in that lane. The opponent sees only which lane you looked at.

Every action is announced, but nobody is told whether a weigh moved the crates.

After every action the **crier** makes one statement about that row, on two random lanes: either whether their crates have the same seal or different seals, or which of the two crates is heavier (50/50).

**Dawn.** The row at the gate leaves. Each crate is opened publicly (seal and weight) and the crates in a stall score for that stall's owner:
- a crate of your seal: its tier (Light 1, Middle 2, Heavy 3);
- a crate of the opponent's seal: +1;
- a Grey crate: -1.
Crates in the Square score nothing. Then every row moves one position toward the gate and, while the stock lasts, a new row is dealt at position {D} (you receive its slips).

## End
After night {E} the street is empty. The higher total score wins; a tie goes to Player 1.

## What you can see
The position shows the night, the scores, who is on duty, the row being worked and the numbered rows on the street. It never shows any seal or weight, not even your own crates', nor any past action, crier statement, lantern result or opened crate. Those appear once, in the game log. To route your crates you must remember your slips and every action on each row since it entered, in order.
