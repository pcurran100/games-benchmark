# Harbour Cant

Two rival traders, Player 0 (P0) and Player 1 (P1), work a foreign port for {T} tides. The port's pidgin has {W} words (the vocabulary). Each word currently **means** one of six goods: Salt, Tea, Silk, Iron, Wax, Pepper. Nobody is told the meanings; they must be learned from market traffic, and they drift.

## Components
- **Stalls:** at most 3 open. Each shows two different words and a value from 1 to 3. A stall **accepts** a good if and only if that good is the current meaning of either of its words.
- **Quay:** 3 face-up goods. **Hands:** private, at most 5 cards. Every draw is uniform over the six goods.
- **Crates:** each player's numbered face-down crates (#1, #2, ...).

## Setup
Each word gets a random meaning. Each player draws 4 goods privately. The quay gets 3 goods.

## A tide
P0 acts first in odd tides, P1 in even tides.
1. **Stall.** A new stall opens with two random words and a random value. If 4 stalls are open, the oldest closes unfilled.
2. **Visits.** {V} times, a local brings a random good to a random open stall. Everyone sees whether it is accepted.
3. **Gossip.** For each player, a random open stall and a random good are picked; only that player learns whether the stall would accept that good. The opponent sees only which stall.
4. **Turns.** The first player acts, then the other. Each takes one action:
   - **Deliver** a hand good to an open stall. If accepted, it becomes your next face-down crate, you score the stall's value and the stall closes; the opponent sees the stall and the result but not the good. If refused, the good is shown and discarded, you lose 1 point, and the stall stays open.
   - **Sound out:** pick a hand good, then name any word. You privately learn whether that word currently means that good, and you keep the card. The opponent sees only the word.
   - **Restock** (only with at most 3 cards): take one quay good (public), then draw one good blind (private). The quay slot refills (public).
   - **Wait** is offered only when you would otherwise have fewer than two possible actions.
5. **Drift**, every {D}th tide (not on the last tide). The kinds repeat in the cycle Rebirth, Rebirth, Swap.
   - **Rebirth:** a random word gets a new, secretly drawn meaning (it may stay the same).
   - **Swap:** two random words exchange meanings. Everything learned about one word before the swap now applies to the other.
6. **Customs**, every {I}th tide (not on the last tide). For each player with face-down crates, one random face-down crate is turned face-up for good. Everyone sees its number and good.

## End
After tide {T}, all crates are revealed. For each good, the player with strictly more crates of it scores **{B}**. Total = stall values − refusals + majority bonuses. P1 adds 0.5, so there are no draws; the higher total wins.

## What you can see
The position shows the tide, points, the next drift and customs tides, the vocabulary, the open stalls, the quay, your hand, your crates (counts per good), the opponent's hand size and crate count, and every face-up crate. It never shows meanings or anything about the past: visits, gossip, sound-outs, refusals, which stall each crate went to, quay takes and drifts appear once, in the log, and must be remembered. A swap moves knowledge between words; a rebirth makes old knowledge about that word describe only crates shipped before it.
