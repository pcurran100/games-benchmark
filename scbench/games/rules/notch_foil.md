# Notch & Foil

(Players are numbered Player 0 and Player 1. Each round Player 0 decides first, but Player 1 does not see that decision, so choices are effectively simultaneous.)

## Components
- 24 unique cargo cards: 4 goods (Brandy, Tea, Lace, Tobacco) x quantities 1-6.
- Each player's landing line on a shared tally board.
- Price by supply rank: 5 / 3 / 1 / 0.

## Rules
**Setup.** Shuffle the cards. Deal 8 to each player as a private hand. The other 8 are the Wreck, which nobody ever sees.

**Rounds.** The game lasts exactly 8 rounds. In each round both players secretly choose one action; Player 0 chooses first, then Player 1 chooses without seeing Player 0's choice. Then both actions resolve together. Every action uses up exactly one card from hand, so hands are empty after round 8.

**Actions** (pick one):
1. **LAND c**: put card c face-down at the end of your landing line. Its quantity is announced to both players; its good stays hidden for now.
2. **INFORM c, g**: discard card c face-down (it never scores and is never revealed), then, as a second decision, name a good g. After both actions resolve, you are told privately how many cards of good g are now in the opponent's hand (after their action this round). An INFORM in round 8 is always answered 0.

**Tide.** At the end of round r, every card landed in round r-1 (by either player) is turned face-up, revealing its good. At the end of round 8, all landed cards are turned face-up. Discards and the Wreck stay hidden for the whole game.

**Information.** Each player knows their own hand, own landings and own discards. Both players see every landed quantity, every face-up good, which action type each player chose, and the good named in each INFORM, all when the round resolves. An INFORM answer is seen only by the asker (the answerer knows what it answered). Hand sizes and discard counts are public.

**Scoring and end.** After round 8, total the landed quantity of each good over both players' landed cards. Rank goods from lowest to highest total; the ranks get prices 5, 3, 1, 0. Tied goods each get the lowest price among the ranks they share (two goods tied for lowest supply both get 3; all four tied all get 0). A good with no landings has total 0 and is still ranked. Each landed card scores its good's price for the player who landed it; quantity does not multiply the score. The higher total wins.

**Tie-break.** If scores tie, the player with more landed cards in the lowest-priced good wins (if several goods share the lowest price, cards in all of them count). If that also ties, the game is a draw.

## Strategy notes
- A low-quantity card in a scarce good scores well, but its good is revealed next round and the opponent can then crash that good with high quantities; crashing usually scores 0 for the crasher.
- INFORM gives up a landing to learn about the opponent's hand, and can also get rid of a card that would only add supply to your own good. The named good is public.
