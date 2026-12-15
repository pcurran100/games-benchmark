# Lanternwalk

## Pitch (2 sentences)
Two errand-runners race down parallel lanes of a night market. You hang face-down paper lanterns in your rival's path, and they can only get past one by walking through with a card of its hidden colour. That colour has to be worked out from everything that has been shown, taken and failed earlier in the game.

## Components
- 48 Lantern cards: 4 colours (Red, Gold, Jade, Violet) x values 1-4 x 3 copies of each. That makes 16 card types.
- Two lanes, one per player, each with spaces 1-24, then the Gate (25).
- Two runner pawns.
- A 2-card face-up Market, a face-down Deck and a face-down discard pile.

## Rules
**Setup.** Shuffle the 48 cards. Deal 5 to each player as a hidden hand and 2 face-up to the Market. The rest form the face-down Deck. The first player's runner starts at position 0 on their own lane. The second player's runner starts on space 1, which compensates for tempo.

**Turn structure.** Players alternate turns. On your turn you (1) take exactly one Action and then (2) Draw one card, so you start every turn with 5 cards.

**Actions.**
- *Walk:* play a card face-up from your hand. Your runner advances one space at a time, up to the card's value. When it would enter a space holding a lantern, compare colours:
  - If the lantern's colour matches the walked card, the lantern is turned face-up ("snuffed") and discarded, and the runner keeps moving.
  - If the colours differ, the runner stops on the space before the lantern and loses its remaining movement. The lantern stays face-down, and both players now know it is not that colour.
  - Reaching position 25 or beyond wins immediately.
  - Walk is always legal.
- *Hang:* play a card of value v face-down onto your opponent's lane, exactly v spaces ahead of their runner. This is legal only if that space is 24 or lower and has no lantern. The placement makes the lantern's value public, but its colour stays hidden. Nobody may look at a face-down lantern, including the player who hung it.

**Draw.** Take one Market card and refill the Market from the Deck, or take the top Deck card blind. If the Deck is needed while empty, shuffle the discard pile into a new Deck; this is announced. If no card is available, skip the draw.

**Discards.** Walked cards and snuffed lanterns are shown to both players. They then go face-down onto the discard pile, which nobody may search.

**Information.** You see your own hand, both runners' positions, where the lanterns are (face-down), the Market, and the Deck and discard counts. You also witness each public event as it happens: every walked card and which lantern it reached, with success or failure; the value and target space of every Hang; which Market card was taken; blind draws (shown only as "blind"); and reshuffles. You never see your opponent's hand or any face-down lantern.

**Scoring and end.** The first runner to reach the Gate wins. If 40 turns per player pass with no winner, the runner further along wins, and equal positions are a draw.

## Hidden information and chance
- **Hidden from the opponent:**
  - Each player's 5-card hand.
  - The colour of every lantern you hang. You know it at the moment you hang it but may never look again, so even the owner has to remember it.
  - Your blind draws.
- **Public but not shown on the board:** each lantern's value (it equals the distance at the moment of hanging), every revealed card, and every failed crossing.
- **What chance decides:** the deal, the Deck order, Market refills and reshuffles. Chance mainly sets who knows what, through which cards you see and which copies are still unseen.
- **Why chance mostly doesn't decide the winner:**
  - Raw card values matter less than they seem. Low cards are the strongest lanterns (a 1 blocks the very next space), and high cards are the best walkers, so every card has a good use.
  - The Market lets you smooth out bad draws.
  - Information builds up gradually over about 30 turns. A crossing attempt is a coin flip only for a player who hasn't been counting cards. There is no big reveal at the end, because each lantern is settled where it hangs, one at a time.

## Why it is strategically deep
- **Racing versus interfering.** Hanging costs a card and a whole turn of movement (about 2.5 spaces). It pays off only if the rival then loses more: a failed crossing costs them remaining movement or a whole turn, and lacking the colour costs them draws. Against an opponent who counts well, lanterns are a loss. Against one who doesn't, they are crushing. So no fixed hang rate dominates.
- **Each card has two uses.** A 4 walks far but can only hang four spaces ahead, where the rival has time to approach exactly and prepare. A 1 walks badly but makes an adjacent lantern that forces an immediate guess. Keeping low cards for hanging slows you down; spending them on walking disarms you.
- **Colour coverage.** To get through a lantern you must hold its colour. Walking with your only Violet card leaves you exposed to a Violet lantern. The hanger therefore wants to hang the colour you most likely lack, which they infer from your Market picks, your walks and your failed attempts. You want to keep your colour holdings unclear.
- **Draws reveal or conceal.** Taking a face-up Market card reveals a card in your hand. A blind draw hides it but gives up the choice. Leaving a card in the Market tells your opponent, and lets them use, a card for counting.
- **Approaching a lantern.** You can stop just short of a lantern with an exact walk and attempt it later with better knowledge or a better card, or you can risk it now. Several lines are often close in value: walk-and-wait, hang, or attempt. They follow different plans, such as a tempo race, building a wall of lanterns, or fishing for a colour.
- **Walls of lanterns.** Stacking 2-4 lanterns in front of a rival near the Gate can stall them for several turns, but it means falling behind yourself.
- **Greedy play is exploitable.** A player who takes the biggest step every turn burns their colour spread and never hangs, so lanterns of the colours they lack wall them in.

## What a player must remember
The current position shows only runners, face-down lantern locations, your hand, the Market and counts. It does not show any of the following:
1. **Each lantern's value.** It is the distance from the rival's runner when the lantern was hung, and the runner has moved since. Without it, the lantern can't be narrowed to the unseen copies of one value.
2. **Every revealed card since the last reshuffle:** walks, snuffed lanterns and taken Market cards, with 3 copies of each of the 16 types. If all three Jade 1s have been seen, a value-1 lantern can't be Jade. The discard pile is face-down, so this exists only in the history.
3. **Failed crossings.** For example, "the lantern on 17 is not Red and not Gold." Forgetting this leads to repeating a failed colour, wasting a full turn.
4. **The colours of your own lanterns.** You can't look at them again. You need them to count unseen copies and to predict whether your rival can get through.
5. **Market cards your opponent took and has not yet played.** These are known cards in their hand. They tell you which colours not to hang and reveal their walking range.
6. **Your opponent's plays.** What they walked, what they avoided walking and when they declined to attempt a crossing all point to the colours they lack.
7. **Reshuffle points.** They reset which counts are valid.

**Cost of forgetting.** A player who forgets items 1-3 guesses lantern colours at near base rates (1/4, then 1/3) instead of often 1/2 or certainty. That costs roughly one extra turn per lantern, over the 4-8 lanterns in a typical game. A player who forgets items 4-6 hangs colours the rival already holds and wastes their own turns. Either kind of forgetting should turn a close race into a clear loss.

## Closest existing game and how this differs
**Mille Bornes** is the closest: a race to a distance in which you play hazard cards on your rival, and they need specific remedy cards to clear them. Lanternwalk differs in its structure:
- **Hidden hazards.** A lantern's identity (its colour) is hidden from the victim. Clearing it is a guess-and-infer problem, not a check of whether you hold the right remedy.
- **No dedicated remedies.** Any walking card of the right colour clears a lantern and keeps the move, so every card is movement, hazard and remedy at once.
- **Placement encodes information.** The hazard's value is set by how far ahead it hangs, which leaks partial information and creates memory dependencies.
- **Failed attempts reveal information.** Partial failure gives public "not that colour" facts.
- **Hiding your own hand matters.** The open Market versus blind draw makes managing what you reveal central.

It also differs from Flamme Rouge (card-driven race movement, with no hidden hazards or deduction) and from Stratego-style hidden blockers (no board fighting, and identities are settled by colour-matched crossings).

## Determinization sampler
From player A's view, the cards fall into three groups:
- **Known:** A's hand; the Market; every publicly revealed card since the last reshuffle (now in the discards); the Market cards B took and has not played (fixed in B's hand); A's own lanterns on B's lane (A remembers their colours).
- **Unseen pool:** all 48 cards minus the known ones.
- **To fill:** B's unknown hand slots, the colours of B's lanterns on A's lane, and the Deck order.

Sampling steps:
1. For each of B's face-down lanterns, in a random order, pick a card from the unseen pool with the lantern's public value and a colour not excluded by any failed crossing.
2. Deal B's remaining unknown hand slots from what is left.
3. Shuffle the rest into the Deck. If any step has no valid card, restart. Failures are rare because only 1-4 lanterns are constrained.

Optionally, reweight samples by how likely B's past actions were under a simple policy (for example, rejecting worlds where B walked a card while holding the colour needed for an adjacent lantern).

## Size estimate
- **Decisions per game:** about 14-22 turns per player, with 2 decisions each (Action, then Draw), so 55-90 decisions in total. The hard cap is 80 turns, or 160 decisions.
- **Branching:**
  - Action phase: up to 10 options (5 Walks plus up to 5 Hangs, fewer when hand types repeat or spaces are blocked), typically 6-9.
  - Draw phase: 3 options.
- **Action ids:** 16 Walk ids (one per card type) + 16 Hang ids (card type; the target space follows from the value) + 3 Draw ids (Market slot 1, Market slot 2, blind) = **35**. Chance nodes deal cards and refill the Market and Deck.
- **State:** two positions, at most about 8 lanterns (each with type and excluded colours), two 5-card hands, the Market, the Deck order, and the discard set. This is small.

## Mechanics tags
race-with-interference, hidden-hazards, card-counting, deduction, hand-inference, dual-use-cards, open-draft-vs-blind-draw, tempo, memory
