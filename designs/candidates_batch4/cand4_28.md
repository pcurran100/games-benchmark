# Heartnote

## Pitch (2 sentences)
Two perfumers draft essence vials from a shared organ and pour them in layers into four flacons. Each flacon is sealed against one of several overlapping accords, some public and some secret, and every accord pays less each time anyone claims it, so claiming a secret accord is a race against your own reveal.

## Components
- **30 vials**: 5 families (Citrus, Floral, Green, Wood, Amber) × strengths 1, 2, 3 × 2 copies, kept in a bag.
- **Organ**: 5 face-up vial slots.
- **4 flacons per player** (A–D), each with three layers: top, heart, base.
- **12 accord cards**, each with its own claim ladder of 5 → 3 → 1:

| # | Accord | Requirement |
|---|---|---|
|1|Chypre|Citrus top, Wood base|
|2|Fougère|Green top, Amber base|
|3|Cologne|Citrus top, Citrus heart|
|4|Bouquet|Floral top, Floral heart|
|5|Leather|Wood heart, Amber base|
|6|Ozonic|Green top, Wood heart|
|7|Powder|Floral heart, Amber base|
|8|Verdant|Green heart, Wood base|
|9|Soliflore|all three layers one family|
|10|Prism|three different families, total strength ≥7|
|11|Gourmand|at least two Amber, total strength ≥6|
|12|Breeze|total strength ≤4|

## Rules
**Setup.** Shuffle the accords. Reveal 1 accord as public. Deal 2 private accords to each player. Set the remaining 7 aside face-down. Fill the organ from the bag. P1 draws 1 vial blind and P2 draws 2. Over a match, players alternate which seat starts.

**Turn.** A turn has three steps.

1. **Acquire.** Take one organ vial (the opponent sees which), then refill that slot from the bag. Alternatively, draw one vial blind from the bag (the opponent sees only that you drew).

2. **Pour.** Choose a hand vial to pour, or Keep. Keep is allowed only if your hand would then hold 3 or fewer vials.
   - A poured vial goes into an empty layer of one of your open flacons, or opens your next unused flacon.
   - You may have at most 2 open (partly filled, unsealed) flacons.
   - Top and base vials are poured face-up. Heart vials are poured face-down.
   - If you cannot pour and your hand would exceed 3, discard a vial face-up instead.

3. **Seal.** When a flacon's third layer is filled, it seals at once and its heart is revealed. You then claim one accord the flacon satisfies, or none.
   - You may claim a public accord or one of your own private accords.
   - Claiming a private accord reveals it, and it becomes public for both players.
   - Claimed accord: score the accord's current ladder value (5 for its first claim, 3 for its second, 1 thereafter), then advance its ladder. If the accord is one of your own private accords, add +2.
   - Unclaimed flacon (**Absolute**): score total strength − 4, minimum 0.

**Critic.** After the 6th, 12th, and 18th completed turns of the game, reveal one set-aside accord. It becomes public.

**End.** The game ends when either of these happens:
- The bag and organ are both empty at the start of a turn.
- A player seals their fourth flacon. The opponent then takes two more turns, and the game ends.

Unsealed flacons and hand vials score 0.

**Winner.** The higher score wins. If tied, the player with more first claims wins. If still tied, P2 wins.

**Observations.** You see everything face-up, your own hand, your own hearts, and your own private accords. Each event is shown as one line, for example:
- "P2 takes Wood-2 from slot 4"
- "P1 pours a hidden vial into B-heart"
- "P2 seals A (G3/W1/A2) claiming Fougère: 5"

**Bound.** Every turn removes a vial from supply, so there are at most 27 turns.

## Hidden information and chance
Each player privately holds:
- their 2 private accords;
- vials drawn blind;
- which hand vial went face-down into each heart.

Information is uncovered gradually by play. Organ takes are public, so a player who drafts in the open tells the opponent what is in their hand. Each sealed heart reveals a vial and confirms a plan, and each private claim exposes an accord. Critic reveals open new public plans mid-game.

Chance enters at three small chance nodes:
- organ refills (≤15 vial types);
- blind draws (≤15 vial types);
- Critic reveals (≤7 accords).

Chance mostly governs what is known, such as which accord appears next or what the blind draw concealed. It does not decide outcomes, because almost every vial satisfies several accords and the Absolute floor always exists.

## Why it is strategically deep
Each turn combines three coupled choices:
- **What to take.** The choice builds your flacons, denies the opponent, and reveals information.
- **Where to pour.** It sets commitment and ambiguity.
- **What to claim.** Claiming spends a ladder rung and reveals intent.

The shared, decaying ladders create race tension on every accord. The +2 holder bonus means a secret accord is worth 7 on its first claim and 5 on its second. Once revealed, the same accord is worth only 3 or 1 to the copier, so building two matching flacons in parallel and sealing them back to back is strong. However, the 2-open-flacon limit and visible tops and bases make this slow and readable.

Face-down hearts keep reads ambiguous. For example, Green top over Amber base could become Fougère, Powder, Leather, Gourmand, or a Prism. The race end also adds tempo: finishing your fourth flacon zeroes the opponent's half-built ones.

## Competing plans and room for creativity
1. **Signature double.** Build two flacons toward a private accord. Take ingredients by blind draw where possible, then seal both consecutively for 7 + 5.
2. **Public sprint.** Grab first claims (5) on the starting and Critic accords. This plan is flexible and works with whatever the organ offers.
3. **Absolute concentrate.** Hoard strength-3 vials and seal unclaimed flacons for 4–5 each, often overlapping with Prism or Gourmand. This gives nothing away and denies the opponent strong vials.
4. **Tempo rush.** Seal cheap Breeze or low-value flacons quickly to trigger the end while the opponent sits on two open flacons.
5. **Mimic and deny.** Read the opponent's tops, bases, and organ takes, then take their key vial. Once their accord is revealed, copy it at 3.

**Typical open positions:**
- The organ shows Wood-3 and Amber-1, and you hold a Citrus top. Wood-3 serves Chypre, while Amber-1 denies the opponent's evident Leather and keeps Breeze alive. Both are worth about the same. Taking Wood-3 openly announces Chypre, so a blind draw is a third reasonable move.
- With your 4th flacon one vial away, sealing now (tempo) and pouring into the other open flacon to set up a 7-point double are often close in value.
- On sealing, a flacon may satisfy both Prism (first claim, 5) and your private Ozonic (7, but it becomes public). Claiming Prism keeps the secret for a later 7 + 5 double.

**Deviations:** Taking the obvious best vial for your accord is wrong when the opponent's blind draws suggest they already hold its twin. In that case, deny their visible need instead. Heart-first pours are a deliberate feint.

## What a strategy book would say
1. **Seal private accords as a back-to-back pair.**
   *Wrong when* a Critic reveal is imminent and may hand the opponent a better race. Take the 7 now while the ladder is fresh.
2. **Draft openly early and blind late.**
   *Wrong when* your private accord needs a specific family. Draw blind from the start, because one open take of Citrus after a Citrus top gives Cologne away.
3. **Strength-3 vials are premium; take them.**
   *Wrong when* Breeze is public and unclaimed, or the opponent has abandoned the Absolute plan. In those cases strength-1 vials are scarcer in value.
4. **Pour the heart last to keep ambiguity.**
   *Wrong when* your hand vial is publicly known. Hiding it gains nothing, and pouring it first frees hand space.
5. **Deny the opponent's one-vial-from-complete accord.**
   *Wrong when* that accord's ladder is already at 1. Their gain is small, and your tempo matters more.
6. **Never hold two open flacons going into the last six turns.**
   *Wrong when* the opponent has only one sealed flacon and cannot trigger the end in time.
7. **Claim rather than take Absolute.**
   *Wrong for* a 3-3-3 flacon whose only match is a second-claim public accord (3 versus 5).

## Seat balance
- P2 receives an extra blind vial, which compensates for P1's first pick of the organ and first shot at the opening public accord.
- P2 wins the final tie-break.
- The match alternates seats.
- The extra vial (0, 1, or 2) is the tuning knob if self-play leaves P1 outside 40–60%.

## Why simple play loses
- **Greedy one-move lookahead** claims at once, revealing secrets for single 7s instead of 7 + 5 pairs. It always takes the visible best vial, broadcasting its plan, and never denies.
- **Random play** fills flacons into no accord, leaving Absolutes of about 1 and open flacons when the game ends.
- **First-legal-move play** always takes organ slot 0 and pours into the first layer.

Strong play exploits the ladder race and the tempo end against all three, so a 35% ceiling for these opponents is plausible.

## Closest existing games and how this differs
- **Sagrada.** Dice go into patterned slots, scored by private and public objectives. In Heartnote, objectives are shared ladders that decay with each claim by either player. Claiming publishes your secret objective, and placements are partly face-down.
- **Ticket to Ride.** Players have hidden goals and choose between an open market and blind draws. Heartnote has no network; it uses per-flacon multi-recipe choice with a single claim per set, plus a race end.
- **Sushi Go / 7 Wonders set collection.** Heartnote has no simultaneous drafting and no fixed set values. A set's value depends on which overlapping recipe you spend it on and when.
- **Perfume-themed designs.** I make no claim about their structure. Heartnote's core is the layered pour with hidden hearts and the 5/3/1 claim ladder with reveal-on-claim.

## Determinization sampler
This sampler is exact under a uniform prior.

1. **Accords.** Draw the opponent's 2 private accords uniformly from the accords that are not public, not yours, and not set aside but revealed. The unrevealed set-aside accords fill the remainder. No observation constrains them, since claims are optional.
2. **Vials.**
   - Compute the unseen multiset: all 30 vials minus face-up vials, your hand, and your hearts. Also exclude the opponent's publicly taken but concealed vials, called set K.
   - The opponent's concealed positions are their hand slots and face-down hearts. For each blind draw among them, sample an identity from the unseen multiset.
   - Randomly permute K together with these sampled vials across the concealed positions.
   - Shuffle the remainder into the bag.

Every result is consistent. No rejection sampling is needed. The sampler can optionally weight accords by the opponent's tops and bases.

## Size estimate
- **Decisions:** about 55–85 per game (max ≈ 27 turns × 3 + 8 claims = 89).
- **Branching:**
  - Acquire: ≤6
  - Pour-choice: ≤5
  - Slot: ≤9
  - Claim: ≤5
- **Action ids:** 33 in total.
  - Acquire: 6
  - Pour vial (4 options) or Keep (1): 5
  - Slot: 9
  - Claim (12 accords) or none (1): 13
- **Playout:** ≈ 80 cheap steps, well under 2 ms in Python.

## Risks
- **Readability.** Tops and bases may make private accords too readable; the face-down heart and blind draw are the counterweights.
- **Supply squeeze.** The 30-vial supply may end games before tempo matters. Tune P2's extra vial, the Critic turns, or use 33 vials if needed.
- **Dominant accord.** Breeze or Prism could dominate; their thresholds can be adjusted.
- **Tie-break frequency.** Tie-break wins must be monitored.

## Mechanics tags
Flexible set building; hidden recipes; shared decaying claim ladders; open/blind drafting; layered placement with face-down slots; reveal-on-claim; denial; race ending.
