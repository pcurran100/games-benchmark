# Umbra Orchard

## Pitch (2 sentences)
Seven fruit trees stand in a ring, and each player secretly owns two of them, but every tree's fruit is public and anyone may tend it or prune it. An eclipse shadow that both players steer sweeps around the ring and harvests one tree per turn for its hidden owner, so the game is about building up your own trees without being found out, and finding and cutting back your opponent's.

## Components
- 7 trees in a ring, T0..T6 (clockwise), each with a fruit counter (0-6).
- 1 shadow marker.
- 7 root cards, one per tree.
- One private score tally per player.

## Rules
**Setup.** Shuffle the 7 root cards. Deal 2 face-down to each player. These are the trees they own. Put the other 3 face-down in slots S0, S1, S2. Those 3 trees have no owner. Every tree starts with 1 fruit. The shadow starts on T0. P1 moves first.

**Penumbra.** The two trees directly clockwise of the shadow form the penumbra. Nobody can tend or prune a penumbra tree.

**Turn structure.** Players alternate turns until 24 turns have been played, 12 each. A turn is one combined decision made of an Action and a Step.

**Actions (choose one):**
- **Tend t.** Add 2 fruit to tree t, up to a cap of 6. Legal if t is outside the penumbra and has fewer than 6 fruit.
- **Prune t.** Remove 2 fruit from tree t, down to a floor of 0. Legal if t is outside the penumbra and has at least 1 fruit.
- **Scout k.** Privately look at the card in slot Sk. Legal only if you have not already looked at Sk.

**Step (choose one):** after the action, move the shadow 1 or 2 trees clockwise. That means it lands on one of the two penumbra trees. The tree it lands on is **harvested**: its fruit goes into its owner's secret tally, or is discarded if nobody owns it, and its counter goes to 0. If the shadow moves 2, it skips the first penumbra tree, which keeps its fruit.

**Information.** Both players see everything public:
- all fruit counts and the shadow's position;
- every action, including its target tree or slot index;
- every step, and the amount of fruit each harvest takes.

What stays private:
- each player's own root cards;
- the contents of the slots that player has scouted;
- each player's tally, which is never announced but can be worked out by whoever knows the owners.

A player never learns what the opponent saw when they scouted, only which slot they scouted.

**Scoring and end.** The game ends right after turn 24. Reveal all cards. Each player scores their harvest tally, and the higher score wins. If scores are tied, compare the fruit still standing on each player's own trees, and the higher total wins. If that is also tied, the game is a draw.

## Hidden information and chance
- **What is hidden.** Each player's two owned trees are hidden from the opponent. So are the slot cards a player has scouted, which identify trees nobody owns. From one player's view, the opponent owns 2 of the 5 trees that are not their own: 10 equally likely pairs at the start.
- **What chance decides.** Chance does only one thing: the deal at the start, which decides who owns which trees. Every tree is identical, starts with the same fruit, and sits on a symmetric ring. Nobody's deal is better than anyone else's.
- **Why chance affects knowledge, not the result.** The only minor positional effects are where your trees sit relative to the shadow's start and to each other. The steerable step and the 24-turn length largely wash these out. After the deal, nothing is random. Results therefore come from inference, timing and concealment.

## Why it is strategically deep
- **Tending your own tree gives it away.** The obvious move is to tend your own trees, but repeated tending tells the opponent which trees are yours, and a Prune cancels a Tend one for one. Fruit is only safe once it reaches the penumbra, where nobody can touch it. The skill is to grow your trees just before they enter the penumbra, as the shadow approaches, so the opponent gets few chances to prune.
- **Bluffing costs tempo.** Tending a tree nobody owns, or one of the opponent's, is a pure decoy and costs you value. Pruning only ever tells the opponent "I don't own this", but done well it removes 2 points from them. You must decide how much real value to give up to protect your secret.
- **Steering the shadow is a decision in its own right.** Each step chooses between the two penumbra trees.
  - Harvesting a full tree that belongs to the opponent, or skipping your own, gives information away.
  - Skipping a full opponent tree sends it round the ring again, exposed to pruning for several turns. But that only helps if you then spend tempo pruning it.
  - When both penumbra trees belong to the opponent, you are forced to hand them one, so you pick the smaller.
- **Scouting trades a turn for certainty.** Each scout removes one candidate tree from the opponent's possible pair. Three scouts identify their trees exactly, but cost a quarter of your turns. Scouting is also public, which warns the opponent that their trees may be known.
- **Why no strategy dominates:**
  - "Always tend own" loses to an opponent who infers your trees and prunes them.
  - "Always prune" wastes turns on trees with no owner.
  - Pure bluffing falls behind in fruit.
  - A greedy shadow policy reveals ownership.

  Good play means keeping a belief over the opponent's 10 possible pairs, updated from their tends, prunes, steps and scouts, while controlling what your own move pattern reveals.

## Closest existing game and how this differs
The closest is **Heimlich & Co. (Top Secret Spies)**, where players secretly own shared public pieces that anyone can move. The structure here differs in four ways:
- There is no race track. Value builds up on fixed objects, and the same action menu can raise or lower any of them.
- Scoring happens through a shared, player-steered clock, the shadow. On every turn, its binary step forces a choice of which tree pays out. Heimlich has nothing like this.
- There is a separate pool of unowned trees that players can investigate privately (Scout). This turns deduction into a choice of how much tempo to spend on information.
- Scores stay hidden while the game is played, and are only worked out through inference.

There is no betting, no bluff-calling, no simultaneous bidding and no combat.

## Determinization sampler
From player i's view:
1. Take the 5 trees that player i does not own.
2. Remove every tree player i has seen in a scouted slot.
3. Pick the opponent's 2 trees from the candidates that remain. Uniform sampling is valid, or weight pairs by a likelihood model of the opponent's actions, for example from importance weights or rejection against a policy.
4. Assign the leftover non-owned trees to the slots player i has not scouted, uniformly at random.
5. The opponent's scout knowledge is fully determined by which slots they scouted (public) plus the sampled slot contents.

No action's legality depends on hidden information, so every sample is consistent with what player i has seen. No rejection is needed for legality. At most 10 pairs × 6 slot arrangements are possible, so exact enumeration is also trivial.

## Size estimate
- **Decisions:** exactly 24 per game (12 per player). There are no chance nodes apart from the initial deal.
- **Branching:** each turn offers up to 5 tend targets, 5 prune targets and up to 3 scouts, each combined with 2 steps. That is at most 26, typically 14-22.
- **Distinct action ids:** (7 Tend + 7 Prune + 3 Scout) × 2 steps = 34. Action id = 2 × base + step, where step 0 means move 1 and step 1 means move 2. Chance outcomes for the deal: 7 ids (dealt card by card).
- **State:** 7 fruit counters, shadow position, turn counter, 2 tallies, the deal, and scouted flags. Tiny.

## Mechanics tags
hidden-ownership, deduction, bluffing-by-action, tempo, shared-clock, timing, information-purchase, steering
