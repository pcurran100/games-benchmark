# Ink and Interdict

## Pitch (2 sentences)
Two rival printers draft sheets from a shared tray, some openly and some blind, and print them into four editions of their broadsheets. At the end of every edition the Censor destroys whatever topic was printed the most, so every sheet you print is points for you and also a possible weapon against your rival.

## Components
- 45 sheet cards: five topics (Crown, Church, Guild, Science, Scandal) x values 1-9. Card id = topic*9 + (value-1).
- A 5-slot Tray, a face-down deck, a face-down discard pile.
- A Notoriety track per topic (0-3) and a score track per player.

## Rules
**Setup.** Shuffle the 45 cards. Deal 3 face-down to each player (their hand). Deal 5 face-up into the Tray. The rest form the deck. All Notoriety is 0 and both scores are 0.

**Turn structure.** The game has 4 Editions. In each Edition the players alternate turns until each has taken 4 turns (8 turns). Player 1 starts Editions 1 and 3; Player 2 starts Editions 2 and 4.

**Actions.** A turn has two decisions, in this order:
1. *Draft* (mandatory when possible). Either take one Tray card into your hand (an **open pick**; the slot is refilled face-up from the deck if the deck is not empty), or take the top deck card into your hand (a **blind pick**; only you see it). If the Tray and deck are both empty, skip this step.
2. *Print.* Place one card from your hand face-up in your row for this Edition, or pass. You may not pass if your hand holds 6 or more cards.

**Censor (end of each Edition).** For each topic, add up the values of all cards printed this Edition by both players. The topic with the highest total is Censored; if several topics tie for the highest positive total, all of them are Censored. Censored cards are discarded and score nothing, and each Censored topic gains 1 Notoriety (max 3). Every other printed card scores, for its owner, its value + 2 x its topic's Notoriety. Then all printed cards go to the face-down discard pile; only the scores and Notoriety stay on display.

**Information.** Everyone sees the Tray, which Tray card each open pick took, every printed card, Notoriety, scores, deck size and hand sizes. Your 3 starting cards and your blind picks are known only to you until you print them. The current-position observation shows only the current Edition's printed rows. Earlier Editions survive only in the move history.

**Scoring and end.** After the fourth Censor, each card still in a hand costs its owner 1 point. The higher score wins. If scores are tied, the player who lost fewer cards to the Censor over the game wins. If that is also tied, the game is a draw. The game always ends after exactly 32 turns (64 decisions at most).

## Hidden information and chance
- **Hidden from the opponent:** each player's 3 starting cards and every blind pick. Open picks are public at the moment they happen but then sit in a hidden hand, so the opponent only knows about them if they remember them.
- **Chance:** the shuffle decides the starting hands, the order cards reach the Tray, and what blind picks give. It decides *what is available and what each player knows*. It does not decide scoring. Every point comes from a print the player chose, judged against a public Censor rule that both players shape over 8 interleaved turns.
- There is no final reveal. Hidden cards come out one at a time as they are printed across four Editions, so uncertainty drains away gradually. Each Edition is a separate, small scoring event (roughly 10-25 points), so no single reveal decides the game.

## Why it is strategically deep
- **Points vs. exposure.** A high card is worth a lot, but it makes its topic the likely Censor target. Printing your 9 early invites the opponent to add a cheap card to that topic and push it to the top, which costs them a 2 and costs you a 9. Greedy one-move play ("print the biggest card that is safe right now") gets punished by the opponent's later prints in the same Edition.
- **The decoy dilemma.** Exactly one topic (the top one) dies each Edition, so whoever builds the biggest pile in a throwaway topic protects everything else, both players' cards included. Each player wants the other to pay for the decoy. Hidden hands make it uncertain who *can* build one, so bluffing with timing, and reading what the opponent can still print, decide who pays.
- **Notoriety creates long plans.** A topic that has been Censored becomes more valuable (+2 per star) but also attracts more printing, so it is likely to be Censored again. Collecting a Censored topic for later Editions, or burning a topic to make it valuable for cards you already hold, are both real plans that compete with scoring now.
- **Tempo and hand pressure.** Passing keeps information and options, but the 6-card limit and the end-of-game penalty for unprinted cards force prints. The last mover in an Edition has the final word on the Censor, and that role alternates, so players plan which Editions to push and which to play safe in.
- **Drafting is denial.** An open pick of a high card in a starred topic takes a scorer or a decoy away from the opponent, but it also tells them exactly what you hold. A blind pick hides what you got but leaves the Tray to the opponent. This trade-off comes up in every one of the 32 draft decisions.
- **No dominant strategy.** Spreading low cards is safe but scores little and can be sniped cheaply. Building one topic scores big if it survives. Decoying protects you at a cost. Which of these is best depends on Notoriety, what the opponent holds, and who prints last in the Edition, so several moves are often close in value because they serve different plans.

## What a player must remember
- **The opponent's open picks, minus their prints.** The board never shows the opponent's hand. Only the history tells you, for example, that "they took Scandal 8 and Crown 6 in Edition 1 and have printed only the 6", so they can still dump 8 points into Scandal on their last turn. Forgetting this is the main way to lose a 9 to a censor-snipe. The cost is roughly 5-10 points a game, often the margin of victory.
- **Which cards are used up.** Earlier Editions' prints go to a face-down discard pile and disappear from the current observation. Counting which 7s, 8s and 9s of each topic are gone tells you how big the opponent's hidden cards in a topic can be. This sets how big a lead in a topic is safe to print into.
- **What the opponent's hidden prints have revealed.** When the opponent prints a card they never picked openly, it came from their starting hand or a blind pick. This narrows down their remaining hidden cards: fewer unknown cards remain, and the remaining ones come from a smaller pool.
- **The opponent's habits.** Who built decoys in past Editions, and whether they hold cards until their last turn, predicts their next move. None of this is on the board.
- **Your own blind picks** are visible to you in your hand, but the opponent's model of your hand depends on which of your picks were open. Remembering what you have revealed lets you bluff with the rest.
- **What the current position DOES NOT show:** earlier Editions' printed and Censored cards, which open picks the opponent still holds, and how many of their hidden cards have already been played. It shows only the Tray, this Edition's printed rows, Notoriety, scores, deck size and hand sizes. A player who forgets the history is effectively playing against a hand of 3-6 fully unknown cards drawn from a pool they can no longer narrow down.

## Closest existing game and how this differs
The closest is **Biblios** (scriptorium theme, drafting with some hidden picks, scoring by category). Biblios gives each category to whoever holds the most of it at the end, with dice changing category values, and includes an auction phase. Ink and Interdict has no auction and no end-of-game majority. Instead:
1. Scoring happens in four rounds of plurality *destruction*. The topic with the highest combined print total is wiped out for *both* players, so you can attack the opponent by adding to their topic.
2. Prints are public and sequential and interleave with drafting, so the timing of commitment matters within each Edition.
3. Destruction feeds Notoriety, which makes a topic more valuable later.
4. Picks are known when made but then held in a hidden hand, so the game rewards remembering history rather than reading the board.

It is also not Coloretto or Sushi Go. There is no pack passing, no row claiming, and no set collection.

## Determinization sampler
From player P's view:
1. The known opponent cards are P's record of the opponent's open picks that have not yet been printed.
2. The number of unknown opponent cards is k = opponent hand size minus known cards. This equals 3 + their blind picks minus their prints of cards that were never picked openly.
3. The unseen pool is all 45 cards minus: P's hand, every card P has drawn or seen, the Tray, every printed card (Censored or not), and the opponent's known cards.
4. Shuffle the unseen pool. Give the first k cards to the opponent's hidden slots and put the rest, in random order, into the deck.

Card identities impose no other constraints, so every sample is consistent and no rejection is needed. An optional refinement can weight samples by how likely the opponent's past passes and prints were, using rejection against a simple heuristic policy, but this is not required.

## Size estimate
- **Decisions:** 32 turns x 2 decisions = 64 (Draft is forced or skipped only when the Tray is empty, which is rare). This is about 32 per player.
- **Branching:** Draft has up to 6 options (5 Tray slots + blind). Print has up to 7 (up to 6 hand cards + pass; pass is removed at 6+ cards). The usual range is 3-7.
- **Distinct action ids:** 52. Ids 0-4 are Tray slots, 5 is the blind pick, 6-50 are "print card id c" (45), and 51 is pass.
- **State:** 45 card locations, 5 Notoriety values, 2 scores, Edition and turn counters. This is small.

## Mechanics tags
open-drafting, blind-drafting, hidden-hand, plurality-destruction, denial, tempo, card-counting, inference, sacrifice-decoy, escalating-value
