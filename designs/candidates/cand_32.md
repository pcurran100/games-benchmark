# Hock & Thaw

## Pitch (2 sentences)
Two rival pawnbrokers spend six winter weeks buying forfeited goods at a shared pawn counter and sending them face-down across three ice lanes that thin every week. Either broker can load or break any lane, and a lane that cracks sinks everyone's cargo on it, so you win by reading what your rival bought, shipped and still holds.

## Components
- 40 goods cards, 8 of each kind (weight / value):
  - Watch 1 / 2
  - Silver 2 / 3
  - Fur 3 / 4
  - Rifle 4 / 4
  - Stove 5 / 3
- 3 lane mats: North, Middle and South. Each player has a side on each mat.
- The Counter: a face-up row plus a face-down "sealed" stack.
- A score track.

## Rules
**Setup.** Shuffle the 40 goods. Deal each player 4 private cards. Both scores start at 0. The week leaders, in order, are P1, P2, P2, P1, P1, P2.

**Thaw schedule.** In week t (t = 1 to 6), North has strength 13−t, Middle 11−t and South 9−t. Week 1 is 12/10/8 and week 6 is 7/5/3.

**Each week:**
1. *Restock.* Deal 3 cards face-up onto the Counter row and 2 face-down onto the top of the sealed stack. Cards nobody takes stay for later weeks.
2. *Draft.* There are four picks, alternating, with the leader first (L, O, L, O). A pick takes either one face-up card of a named kind or the top sealed card, which the taker looks at privately. Taken cards join your hand.
3. *Load.* There are six turns, alternating, with the leader first. On a turn, choose one action:
   - **Ship:** place one hand card face-down on your side of a chosen lane.
   - **Pawn:** put one hand card face-up into the Counter row and score 1 point.
   - **Hold:** do nothing. A player with an empty hand must Hold.
4. *Thaw.* Check each lane on its own. If the total weight of all cards on it (both players) is greater than its strength, the lane **cracks**: its cards are discarded and nobody is shown them. Otherwise all its cards are revealed, each owner scores the values of their own cards, and then the cards are discarded face-down.

Hands carry over from week to week. A lane can hold any number of cards.

**Information.**
- Public: the Counter's face-up cards; each pick (the named kind, or "sealed"); the lane each Ship goes to; pawned cards; each thaw's crack/hold results and the cards revealed; scores; hand sizes; and the sizes of the sealed stack and the deck.
- Private: your hand, your own face-down cargo, and the identity of any sealed cards you drafted.
- Discards are face-down and can never be inspected again. Anything revealed is seen only once.

**End.** The game ends after the week 6 thaw. Cards still in hand score nothing. The higher score wins. If scores are tied, the player with more cards delivered (revealed on lanes that held) wins. If that is also tied, the game is a draw. The game always has exactly 60 decision points (6 weeks × (4 picks + 6 load turns)).

## Hidden information and chance
- **Hidden from the opponent:**
  - your 4 starting cards;
  - every sealed card you draft;
  - the identity of each card you ship until its lane thaws;
  - forever, the identity of any of your cards lost in a crack.
- **What chance decides:** the starting deal, which kinds appear face-up on the Counter, and what lies in the sealed stack. The ice schedule is fixed and public, and both players draft from the same Counter. The draft lead alternates.
- **Why chance mostly affects knowledge, not outcome:**
  - The things that decide a game are where weight sits on each lane and who carries what risk, and both players' choices decide those.
  - Chance shapes how much each side knows. Taking sealed cards keeps your hand secret but gives up choosing what you get.
  - Hidden information comes out a little at a time. Twelve thaws each reveal some cards, and every pick, lane choice and pawn adds a clue. There is never one big final reveal.

## Why it is strategically deep
- **Shipping versus sabotage.** Light goods (Watch, Silver) are efficient cargo. Heavy goods (Rifle, Stove) are poor cargo but are the tools for breaking a lane. Every heavy card is a choice: ship it early while the ice is thick, keep it as a threat, or pawn it for 1 point, which also hands it to the opponent as a breaker.
- **The thaw clock.**
  - Week 1 capacity is 30. Week 6 capacity is 15, and South holds only 3.
  - Watches gain value late. Stoves lose shipping value but become free breakers.
  - Choosing when to spend each kind is a plan spread over the whole game, not a one-move choice.
- **Shared lanes mean hostages.**
  - Putting cargo on a lane the opponent has loaded protects you, because breaking it now costs them too. It also exposes you, because they know the lane's total better than you do.
  - Breaking a lane is only worth it when the opponent's sunk value is larger than yours. That depends on their face-down weights, which you have to infer.
- **Order within a week.**
  - The leader picks first but must also ship first.
  - The other player answers last and can break a lane with the final card.
  - Leaders defend by spreading cargo, mixing their cargo into lanes the opponent has loaded, or keeping a card back to Hold and threaten later.
- **Greedy play loses.** A one-move greedy player ships its best-value card to the lane that looks safest. That stacks value where a final heavy card cracks it, and it wastes Watches early that it badly needs in weeks 5 and 6.
- **No dominant line.** Several plans work:
  - rush heavy goods across early;
  - hoard light goods for the late thin ice;
  - draft to deny the opponent (take the face-up Stove they need);
  - play a hidden hand by drafting sealed cards.
  Often two or three different moves are about equally good: a different lane, a different card, or a Hold to keep tempo.
- **Inference both ways.** Your picks and lane choices reveal your hand, so good players manage that signal. They sometimes take a sealed card to hide their hand, or ship a cheap Watch onto a lane to make it look loaded.

## What a player must remember
The visible position shows only:
- the current Counter;
- this week's face-down cargo counts per lane;
- scores, hand sizes, and the sealed stack and deck sizes.

It does **not** show any card ever drafted, revealed, pawned-and-retaken or lost. Discards are face-down. What a player must keep from the history:

1. **Every face-up kind the opponent drafted, and when.** These are known members of their hand until they appear in a thaw or a pawn. Late breaker threats (Rifles and Stoves still held) come mostly from this record.
2. **Every opponent card revealed in a thaw or pawned.** Subtracting these from (1) gives which known cards are still in hand.
3. **How many sealed cards the opponent took, and in which weeks.** This counts their unknown cards. A card drafted in week t can only be shipped from week t on.
4. **Kind counts of everything seen, out of 8 per kind.** This includes your own sealed cards and revealed cargo. It bounds what the opponent's unknown cards and the sealed stack can be. For example, once 7 Stoves have been seen, at most one more breaker of weight 5 exists.
5. **Cracks.** Record which lanes cracked, how many opponent cards were on them, and the bound "total weight > strength". Those opponent cards are gone but were never named. Use it to narrow which unknown cards they spent.
6. **Behavioural tells.** Note which lanes the opponent avoided, whether they held back their last turn, and whether they pawned heavy goods. Each says something about whether they still hold breakers or Watches.

A player who forgets (1) to (3) cannot tell in weeks 5 and 6 whether the opponent can still crack a thin lane. That is the deciding question of the endgame. They will either overload lanes that get cracked or hold back cargo out of needless fear. We estimate this costs a few points per late week, enough to turn most close games: winning margins are usually under 6 points.

## Closest existing game and how this differs
The closest game is **Schotten Totten / Battle Line**: players alternate placing cards onto a row of shared lanes. Hock & Thaw differs in structure:
- **Placement.** Cards are placed face-down.
- **What a lane is.** A lane is a shared weight budget that either player can collapse, destroying both sides' cards. It is not a contest won by forming a better formation or a majority.
- **Scoring.** Score is the value of individual cards that survive.
- **Campaign.** The game is a six-round campaign. Hands and the Counter carry over between rounds, cards arrive through a public/sealed draft, and lane capacity shrinks on a fixed thaw schedule.

The shared "bust" threshold resembles push-your-luck games, with two differences:
- the risk comes from the opponent's hidden choices, not a random draw;
- you can deliberately push a lane over its limit to hurt the other player.

## Determinization sampler
Each player knows:
- every card they have seen: their own hand and cargo, their sealed picks, every face-up Counter card, revealed lane cards and pawned cards;
- the full public action history.

To sample a world:
1. **Unseen pool.** Start with the 40 cards. Remove every card this player has seen. What remains fills these slots: the opponent's 4 starting cards, each sealed card the opponent drafted, the sealed cards still on the Counter, and the deck.
2. **Forced assignments.** Some opponent cards were revealed or pawned without being covered by a face-up pick the opponent made earlier. Each such card must sit in one of the opponent's unknown slots that existed by that time (a starting slot, or a sealed pick from that week or earlier). Assign these first by random matching. If no matching exists, restart.
3. **Fill the rest.** Fill the opponent's remaining unknown slots randomly from the unseen pool. Then shuffle the leftovers into the sealed stack and the deck.
4. **Replay shipments in order.** Go through the opponent's shipments chronologically. A shipment that was later revealed is already fixed. For each unrevealed shipment (cargo pending this week, or cargo lost in a crack), choose a uniformly random card from the opponent's simulated hand at that moment.
5. **Check the thaws.** At each thaw, check consistency: a lane that cracked must have total weight greater than its strength, and a lane that held is already fully revealed. If a check fails, resample that week's unrevealed shipments. After 50 failures, restart.

Constraints are only per-week sums and are usually loose, so acceptance is high. A typical sample takes fewer than 20 tries.

## Size estimate
**Decisions:** exactly 60 per game (30 per player), with forced Holds counted. That is 24 draft picks and 36 load turns.

**Branching factor:**
- Draft: 2 to 6 options (up to 5 face-up kinds plus "sealed").
- Load: 4 to 21 options (up to 5 kinds × 3 lanes, plus up to 5 Pawn kinds, plus Hold). Typically 8 to 15.

**Distinct action ids: 27.**

| Actions | Ids |
|---|---|
| Take face-up kind k | 5 |
| Take sealed | 1 |
| Ship kind k to lane ℓ | 15 |
| Pawn kind k | 5 |
| Hold | 1 |

**State:** 40 card locations, 3 lane piles, two scores, the week and the turn. This is small enough for Monte-Carlo search.

## Mechanics tags
multi-round campaign, hidden cargo, shared-capacity lanes, sabotage, open/sealed draft, card counting, tempo (thaw clock), deduction from history, information management
