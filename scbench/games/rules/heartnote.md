# Heartnote

Two perfumers (Player 0 moves first, then Player 1) draft essence vials and pour them in layers into flacons, then claim accords on shared, decaying ladders.

## Components
- **30 vials**: 5 families (Citrus, Floral, Green, Wood, Amber) × strengths 1–3 × 2 copies, in a bag. A vial is written like `Wood-2`.
- **Organ**: 5 face-up slots (0–4).
- **4 flacons per player** (A–D), each with layers top, heart, base.
- **12 accords**, each with a claim ladder 5 → 3 → 1 (then 1 forever):

| Accord | Requirement |
|---|---|
| Chypre | Citrus top, Wood base |
| Fougere | Green top, Amber base |
| Cologne | Citrus top, Citrus heart |
| Bouquet | Floral top, Floral heart |
| Leather | Wood heart, Amber base |
| Ozonic | Green top, Wood heart |
| Powder | Floral heart, Amber base |
| Verdant | Green heart, Wood base |
| Soliflore | all three layers one family |
| Prism | three different families, total strength ≥ 7 |
| Gourmand | at least two Amber, total strength ≥ 6 |
| Breeze | total strength ≤ 4 |

## Setup
One random accord is public. Each player is dealt 2 secret private accords. The other 5 are set aside face-down. The organ is filled from the bag. Player 0 draws 1 vial blind (secretly); Player 1 draws 2.

## Turn
Players alternate turns. A turn has up to four decisions.

1. **Acquire.** Take a vial from an organ slot (public; the slot is refilled from the bag if possible), or draw a vial blind from the bag (the opponent only sees that you drew).
2. **Pour choice.** Choose a hand vial to pour, or **Keep** (pour nothing). Keep is allowed only if your hand then holds 3 or fewer vials. Your choice is private until step 3.
3. **Layer.** Put the vial into an empty layer of one of your open flacons, or open your next unused flacon (A, then B, C, D) by pouring into any of its layers. At most 2 of your flacons may be open (started, not sealed). Top and base vials are face-up; a heart vial is face-down (the opponent sees only that you poured a hidden vial into that heart).
4. **Seal and claim.** When a flacon's third layer is filled it seals and its heart is revealed. If it satisfies at least one accord (any of the 12), you choose: claim one satisfied accord that is public or one of your own private accords, or claim nothing. If it satisfies no accord, it scores as an Absolute automatically.
   - **Claim:** score the accord's current ladder value (5 for its first claim, 3 for the second, 1 after), and the ladder moves down. Claiming your own private accord adds +2 (also on later claims) and reveals it: it becomes public, so your opponent may claim it too (without the bonus).
   - **Absolute (claim nothing):** score total strength − 4, minimum 0.

**Critic.** After the 6th, 12th and 18th completed turns of the game, one random set-aside accord is revealed and becomes public.

## End
- At the start of a turn, if the organ and the bag are both empty, the game ends.
- When a player seals their 4th flacon, the opponent takes two more turns in a row, then the game ends (earlier if supply runs out or the opponent also seals all four).

Unsealed flacons and hand vials score 0. Every turn removes one vial from the supply, so the game lasts at most 28 turns.

**Winner.** Higher score wins. If tied, more first claims (claims at value 5) wins. If still tied, Player 1 wins.

## Information
You see every face-up vial, the organ, the bag size, ladders, scores, your own hand, your own hearts, your private accords, the size of the opponent's hand, and the whole history of public events. You do not see the opponent's private accords (until claimed), their blind draws, or their face-down hearts (until the flacon seals). An organ take tells you which vial the opponent now holds; you must remember it yourself.
