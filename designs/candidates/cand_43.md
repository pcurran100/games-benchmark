# Frostline Orchard

## Pitch (2 sentences)
Two growers share one orchard and each night secretly program three orders (pick a row, cover a row against frost, scout the forecast, or rest), which then run interleaved, so a pick races the rival's pick. Each grower has seen a different part of a hidden frost schedule, and they have to read what the other knows from the timing of the other's harvests while counting picks and frosts that the board no longer shows.

## Components
- 6 orchard rows A-F (West = A, B, C; East = D, E, F), each with a fruit counter (0-6).
- Frost deck: 12 cards, two for each row A-F.
- 8 night slots in a line; 4 set-aside slots.
- Per player: an order supply (Pick x9, Cover x4, Scout x3; Rest is unlimited), a score track, and a start-player marker.

## Rules
**Setup.** Each row starts with 1 fruit. Shuffle the frost deck. Deal 8 cards face down to night slots 1-8 and 4 face down to the set-aside slots, which are never revealed. For each player, chance picks 3 distinct night slots. Which slots each player got is public. Each player privately looks at the cards in their own 3 slots. Chance decides who starts night 1.

**Night structure (8 nights).**
1. *Warning:* announce whether tonight's frost card is West or East.
2. *Programming:* the start player chooses orders for slots 1, 2 and 3, one at a time. Then the other player does the same without seeing them. An order may be used only if your supply still has one left. Rest is always legal.
3. *Execution:* in the order Start-1, Other-1, Start-2, Other-2, Start-3, Other-3, each order is revealed and resolved.
4. *Frost:* reveal tonight's card. If its row has no cover, all fruit there is destroyed. If the row is covered, the fruit survives and each player who covered it scores +2 (ice bonus).
5. *Growth:* every row gains +1 fruit (maximum 6), except a row that was frosted while uncovered.
6. Remove all covers. Next night's start player is the player with the lower score. If scores are tied, it is the player who did not start this night.

**Orders** (21 action ids):
- *Pick X* (6 ids): take all fruit currently on row X and score 1 point per fruit. If the row is empty, the Pick is still used up.
- *Cover X* (6 ids): put your cover on row X for tonight. You may not cover the same row twice in one night.
- *Scout N* (8 ids): privately look at the card in night slot N. N must be a future night (later than tonight) whose card you have not yet seen. Both players learn which N you scouted.
- *Rest* (1 id): do nothing.

**Information.** Both players see every executed order (including Scout targets), the warnings, the revealed frost cards, the fruit counts and the scores. Each player privately knows their peeked and scouted cards and their own unexecuted program. A spent order is gone; supplies are not displayed for the opponent.

**End.** The game ends after night 8 (exactly 48 programming decisions). Fruit left on the rows is worth nothing. The higher score wins and equal scores are a draw.

## Hidden information and chance
- **Hidden from the opponent:** the contents of your 3 peeked night cards and any scouted cards; your program for the current night until each order executes; your remaining supply. Your supply can be deduced from the history but is not shown.
- **Hidden from both:** unpeeked night cards and the 4 set-aside cards. Because the deck has exactly two cards per row and 4 cards are never revealed, a player can only prove a row safe by seeing both of its copies.
- **What chance decides:** the frost order and who peeks where, which is to say what each player knows. Frost is not a hidden reveal at the end of the game. One card is revealed every night, and every night's warning narrows it to 3 rows. A frost costs at most one row's fruit, and covering or picking ahead of it can prevent that loss. The fruit itself is deterministic and public, so outcomes come from pacing, race timing and inference. Over 8 nights each player has 9 Picks, and those choices compound.

## Why it is strategically deep
- **Ripen vs. race:** a row grows +1 every night, but whoever picks it first takes everything. Picking at 2 is safe but wasteful. Waiting for 5 invites the rival to snipe it in an earlier slot. Each player has only 9 Picks, so greedy "pick the biggest row now" play runs out of Picks by night 3 or 4, and the rival then harvests ripe rows alone in the late game.
- **Slot order:** within a night the start player wins ties for the same row. The other player must decide whether to contest a row (and risk an empty Pick) or go to a different row. Placing a Pick in slot 3 instead of slot 1 hides your intent, and it loses only to a rival Pick placed earlier.
- **Initiative from trailing:** the player behind starts the next night. Sometimes holding back a Pick to keep the start for a night with big ripe rows is worth more than the points.
- **Cover vs. pick before frost:** if you know row C frosts tonight, you can pick it now, or cover it for +2 and keep the fruit growing. The cover also protects the row for your rival, who may harvest it tomorrow.
- **Managing what you reveal:** an early, small harvest of a row signals "I know it frosts soon". A rival who peeked the same night may race you for it. A bluff pick costs you a real Pick. Scout targets are public, which hints at what you plan to wait for.
- **Several good plans:** at any moment a player can bank points, save Picks for a late harvest, collect ice bonuses or invest in information. Which of these is best depends on beliefs about the frost schedule and the rival's remaining supply, so no single line dominates.
- **Hidden information matters:** knowing the rival's peeked cards tells you which rows they will leave to ripen and which they will rush. That is exactly where races happen.

## What a player must remember
- **Your own peeked and scouted cards.** You see each one once and the position never shows it again. Forgetting them turns your Picks and Covers into guesses and wastes 3-6 points of foreknowledge.
- **Frost history per row.** The board shows only fruit counts, not which rows have already frosted. A row whose two copies have both appeared, counting revealed, peeked and scouted cards, is permanently safe and should be left to reach 6. A player who forgets this either picks safe rows too early or fails to protect rows that are still dangerous. This is worth several points late in the game.
- **The rival's remaining supply.** Count the rival's executed Picks, Covers and Scouts. When the rival has 0-2 Picks left, you can safely let rows ripen. If you misjudge it, you either lose the final-night races or waste tempo. This is often decisive in nights 6-8.
- **Which slots the rival peeked, and how they behaved before and on those nights.** For example: "They peeked night 6 and picked row E at 2 fruit on night 5, so E probably frosts on night 6." Inference like this decides whether you wait on a row or race for it.
- **The rival's Scout targets.** You know they now know night N, so their behaviour right before night N carries information.
- **Contested-slot habits.** Whether the rival tends to put contested Picks early or late helps you predict races.
The current position shows only the night, the fruit per row, the scores, the start player and your own supply. It does not show any frost card already seen, the frost history, the peek and scout assignments, or the rival's supply.

## Closest existing game and how this differs
The closest is **Colt Express** (or RoboRally): programmed orders that execute interleaved with the opponent's. In those games the programs drive movement and combat on a spatial board, and everything except the order sequence is public. Frostline Orchard has no movement or spatial positioning. The programs schedule claims on a shared resource that grows over time, so the skill is in timing harvests and anticipating races. The core uncertainty is an asymmetric, partly peeked event schedule that is revealed one night at a time, combined with finite order supplies that have to be counted from the history. There is no betting, bidding or bluff-calling. The interleaving resolves deterministically by slot order.

## Determinization sampler
The known cards are those that have been revealed, peeked or scouted by the sampling player. Remove them from the 12-card multiset (two copies per row). The unknown slots are the unseen future nights plus the 4 set-aside slots. Deal the remaining cards randomly into those slots, subject to the one hard constraint: tonight's card must match tonight's warning zone, so deal that slot first from the zone-matching remainder. Past nights are already revealed. Then the rival's private knowledge is simply the cards in their public peek and scout slots. Their remaining supply is deterministic from the history, and their current program is not yet executed, so it is resampled by the search. The sampler can optionally reweight samples by how well they explain the rival's past "early" picks and covers.

## Size estimate
- Decisions: 8 nights x 3 slots x 2 players = 48 player decisions, plus a few chance nodes (shuffle, peek slots, first start player).
- Branching: Rest, up to 6 Picks, 6 Covers (minus rows already covered by you tonight), and up to 7 Scouts give about 12-20 legal options per decision. A full night program has roughly 3,000-6,000 combinations per player.
- Distinct action ids: 21 player actions (Pick A-F, Cover A-F, Scout 1-8, Rest), plus chance ids for dealing (12 card positions, 8 peek slots, 2 start choices). The total is under 50.
- State: 6 fruit counters, 12 card positions, 2 peek sets, supplies, scores and the current program.

## Mechanics tags
action-programming, interleaved-execution, asymmetric-forecast, hidden-schedule, card-counting, race-timing, push-your-luck-ripening, inference, catch-up-initiative
