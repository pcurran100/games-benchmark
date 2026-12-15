# Monsoon Forwards

## Pitch (2 sentences)
Two tea brokers publicly sign forward contracts ("deliver 14 points of Hill tea in four turns") and then quietly fill them with face-down consignments, while the rival brings the monsoon down on any estate whose contracts look under-filled. Every card you buy in the open, every card you ship and every crate revealed at settlement tells the other broker something, and the revealed crates then go into a face-down spent pile, so only a broker who remembers them can count what tea is left.

## Components
- 32 tea cards: 4 estates (Hill, Valley, Coast, Delta) x values 1-8. Every card is unique.
- 4 rain tracks (0-3), one per estate.
- Contract slots: 2 per player. Each pending contract shows estate, target, number of cards consigned and turns left.
- Score track. A face-down spent pile.

## Rules
**Setup.** Shuffle. Deal 5 hidden cards to the first player and 6 to the second player (as seat compensation). Turn 3 cards face up as the market. The rest form the face-down deck. All rain is 0. Players alternate turns, 16 turns each (32 in total).

**Turn.** Take exactly one action:
1. **Gather.** Either take one market card into your hand and refill the market from the deck, or take the top 2 deck cards unseen by the opponent (if the deck holds only 1 card, take that 1).
2. **Sign.** This needs a free contract slot and at least 4 of your own turns left after this one. Publicly choose an estate E and a target T from {8, 11, 14, 17}, then consign 1 card from your hand face-down. Term = 4.
3. **Ship.** Add 1 or 2 cards from your hand face-down to one of your pending contracts (at most 4 cards per contract).
4. **Deliver.** Settle one of your pending contracts now (see Settlement).
5. **Rain.** Discard 1 card from your hand face up, then raise rain on any estate E by 1 (maximum 3). All market cards of estate E are swept away. Refill the market from the deck.
6. **Pass.**

At the end of your turn, reduce the term of each of your contracts that were not signed this turn by 1. A contract whose term reaches 0 settles. Then discard down to 8 cards in hand, face up.

**Settlement.** Reveal the consignment. Only cards of the contract's estate count, at face value. The requirement is R = T + 2 x rain(E), using the rain level at the moment of settlement. If the sum is at least R, score +T. Otherwise score -ceil(T/2). Overshooting earns nothing extra.

**Spent pile.** Every card revealed (settled consignments, rain discards, hand-limit discards, swept market cards) is shown once and then placed face-down in the spent pile. No one may look at the spent pile again, and it is never reshuffled. When the deck is empty, the market is not refilled.

**Information.** You see your own hand and your own consignments. Both players see the market, the rain levels, each pending contract's estate, target, card count and term, hand sizes, the deck count, the spent count, and every public event when it happens: which market card was taken, each sign and ship (card counts only), rain, and every revealed card.

**End.** The game ends after 32 turns. Every contract will have settled by then. The higher score wins. If the scores are tied, the player with more successful contracts wins. If that is also tied, the game is a draw.

## Hidden information and chance
- Hidden from the opponent: your hand (initial deal and blind draws), the identity of every card in your consignments, and therefore how close each of your public contracts is to its requirement.
- Chance decides only the deal and the deck order. Public information gradually narrows this down. Each market purchase is seen. Each settlement reveals 1-4 cards. Each rain discard reveals one card. With 32 unique cards and no reshuffle, a careful counter can shrink the unseen pool to a handful of cards by mid-game.
- The outcome turns on 6-10 settlements per player, spread over the game. No single final reveal decides it. A bad draw can be repaired with the market, by choosing a different estate or a lower target, or by Delivering early before rain arrives. Luck therefore shapes what you know and which estate suits you, while skill decides the score.

## Why it is strategically deep
- **Commit early or late.** Signing early locks in an estate and target while the market still holds cards, and starts the 4-turn clock. But it announces your estate, and the opponent can rain on it or sweep the market. Signing late hides your intent but leaves less supply and less time.
- **Buying in the open or drawing blind.** A market purchase is a sure, chosen card that the opponent sees forever after. A blind draw gives two cards but random ones, and keeps them secret. The same choice is a choice about how much you reveal.
- **Rain is a shared, costly weapon.** It costs an action and a card, which is also revealed. It raises the requirement on every contract of that estate, including your own pending and future ones. It is only worth casting when you infer that the opponent's consignment sits just above its current requirement. It is wasted if they are already safe, or already failing. Inferring that gap from shipped card counts, earlier purchases and estate counting is the central skill.
- **Deliver or wait.** Delivering early dodges future rain but spends an action. Not delivering hints that you are short, unless you are bluffing by shipping off-estate filler to look full. A bluff costs a card and wastes slot capacity.
- **Ambition and estate choice.** A target of 17 needs about 3-4 high cards of one estate, and each estate only has 36 points in total. Two players chasing the same estate starve each other, and rain on it hurts both. Avoiding the opponent's estates keeps rain aimed only at them, but concedes that estate's supply.
- **Several viable plans.** A player can sign many cheap 8/11 contracts that rain barely threatens, or a few 14/17 contracts per action, or play a denial game built on rain and market sweeps. Timing is flexible (sign, then ship over several turns, or front-load). Greedy play (always sign the highest target, never rain) is exploitable. The rival rains exactly when you are thin, and your loud market buys reveal what you hold.

## What a player must remember
- **Contents of the spent pile.** Every settled consignment, rain discard, hand-limit discard and swept market card is shown once and then hidden. To know whether Hill can still supply 17 points, or whether the opponent can possibly top up their Coast contract, you must recall which cards of each estate are gone. The current position shows only the spent pile's size. Forgetting this costs most of your estimate of the opponent's contracts, and leads to signing contracts the remaining supply cannot fill.
- **Which market cards the opponent took, and when.** A card bought before a Ship may be inside that consignment. One bought after it cannot be. The position does not show past market contents or purchases. Forgetting them turns targeted rain into guesswork.
- **The sequence of ships per contract.** For example, "shipped 2 cards right after buying Valley-7 and Valley-6". The board shows only the current card count, not which turns the cards came on.
- **The opponent's revealed discards when casting rain.** These show which estates they were willing to give up, which hints at what they are holding.
- **Your own blind draws and earlier deductions.** These narrow down the opponent's hand, for example "all Delta cards above 5 are accounted for".
- **The opponent's past Deliver and non-Deliver choices.** These show whether they tend to deliver as soon as they are able, which reveals how full their open contracts are.

Rough cost of forgetting: a player who forgets the spent pile and the purchase history can only treat the opponent's consignments as averages. I expect them to waste about half their rains and to misjudge which estates they can still fill, so they should lose clearly to an otherwise equal player who remembers.

## Closest existing game and how this differs
The closest is **Ticket to Ride** (commit early to goals, fulfil them later while the opponent blocks), with a surface resemblance to Lost Cities (committing cards to a colour, scoring by sum). The structure here differs:
1. Contracts are **public** (estate, target, deadline), while the **progress** toward them is hidden. In Ticket to Ride the goal is secret and the progress public.
2. Interference is a **parametric requirement increase** (rain) that hits both players' contracts on that estate, chosen by inferring how full the opponent's consignment is. It is not route blocking.
3. Fixed **deadlines** with an optional early settlement create a timing game.
4. A **face-down spent pile with no reshuffle** makes card counting a deliberate, memory-based skill.
5. There is no betting, no bluff-calling, no tricks and no simultaneous bidding.

## Determinization sampler
From the observing player's point of view, the unseen pool U is all 32 cards minus their own hand, their own consignments, the current market and every card ever revealed. The opponent's hidden slots are their hand (known size), each pending consignment (known count), and the deck (known count). The constraints are:
- Each market card the opponent bought and that has not since been revealed (set K) must be in their hand or in a consignment that received a Ship (or was Signed) after the purchase.
- Blind draws are unconstrained.

Sampling works in three steps:
1. Assign each card of K uniformly to a valid location that has capacity left, then reject if no valid location exists.
2. Shuffle U \ K into the remaining opponent hand slots, consignment slots and the deck.
3. Optionally reweight by action likelihood. For example, a contract with enough on-estate value that is not Delivered under heavy rain threat is less likely.

Rejection is rare because constraints exist only for K, which holds at most a few cards.

## Size estimate
- 32 main turns. Sign, Ship, Rain and hand-limit discards add sub-decisions (target, card choice, "add a second card or stop"). I estimate about 70-95 decisions per game.
- Branching: about 6-25 per decision (main action menu about 6-12; card choices up to hand size 8; Sign choice 16).
- Distinct action ids: Gather market slot 3 + blind draw 1 + Sign estate x target 16 + select card 32 + choose contract 2 + stop-shipping 1 + Deliver 2 + Rain estate 4 + Pass 1, about 62.
- State: 32 card locations, 4 rain levels, 4 contract records, scores and the turn counter.

## Mechanics tags
commitments-and-contracts, hidden-consignment, deadlines, card-counting, inference, shared-penalty-interference, open-vs-blind-drafting, timing, memory
