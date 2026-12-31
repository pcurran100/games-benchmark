# Night Dial

(Players are Player 0, who moves first, and Player 1.)

## Components
- **Sky deck:** 48 cards, 4 constellations (Lyre, Crown, Hound, Swan) × values 1–6, two identical copies of each.
- **Patrons (9):** demand, points:
  Lens Grinder: three cards of one value (9) · Cardinal: two pairs of different values (10) ·
  Cartographer: one card of each constellation (8) · Astronomer Royal: three cards of one constellation (7) ·
  Navigator: three consecutive values (7) · Abbess: cards totalling 20 or more (7) · Duchess: two 6s (6) ·
  Almoner: three cards of value 2 or less (6) · Twins: two identical cards (6).
- **Dial:** shows the overhead constellation. Each player has a **Dome** (face-up mounts) and a **Journal** (slots 1–15).

## Setup
Random Dial start constellation; 3 random patrons revealed in patron slots P1–P3; each player is dealt 3
hidden cards; 3 cards face-up in Horizon slots 1–3. **Player 1 starts with 2 points (komi).**

## Rounds
Exactly 15 rounds; in each, Player 0 takes a turn, then Player 1. In round r the overhead constellation is the
start constellation advanced r−1 steps (Lyre→Crown→Hound→Swan→Lyre).

**A turn is three decisions:**
1. **Draw:** take a Horizon card (public; the slot is refilled from the deck at once) or the top deck card
   (only you see it). The deck never runs out.
2. **Choose** one of the 4 cards in your hand (hidden from the opponent).
3. **Place** it:
   - **Mount:** face-up in your Dome.
   - **Log:** face-down in Journal slot r (the current round).
   - **Commission P1/P2/P3:** face-down on your side of that patron. If your cards there now contain a subset
     meeting the demand, you reveal them and **claim** the patron for its points. Your revealed cards go to a
     face-up discard; the opponent's cards under that patron are discarded unseen; a new patron (if any remain,
     and not after the final turn) is revealed into the same slot. An empty slot cannot be commissioned.

You hold 3 cards between turns; cards left in hand at the end score nothing.

**Information.** You see all face-up cards, your own hidden cards, where the opponent draws from and places
(which Journal slot, which patron and how many cards are there), but not which card.

## Scoring (after round 15, everything is revealed)
- **Patrons:** each claimed patron scores its points.
- **Chairs:** for each constellation, the player with the strictly higher total value of mounted cards of that
  constellation scores 5. Ties score nothing.
- **Observations:** each mounted card of constellation c supports up to two logs of c; your best logs are
  supported automatically (the top 2 × mounts, by value + bonus). A supported log scores its value, plus a
  **clear bonus** if it was logged in a round when c was overhead: +3 if your c mount total is at least the
  opponent's, otherwise +1. Unsupported logs score 0.
- **Unclaimed patrons:** for each patron still face-up, the player with more cards under it scores 2.

Highest total (including komi) wins. Tie: more claimed patrons wins; still tied: Player 0 wins.

## Actions
Draw: take Horizon slot 1/2/3, or draw from the deck. Choose: hand card 1–4 (your hand is sorted; identical
cards appear once). Place: mount, log, commission under P1/P2/P3. Every game is exactly 90 decisions.
