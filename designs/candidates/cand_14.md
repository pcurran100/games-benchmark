# Vane & Vein

## Pitch (2 sentences)
Two salt barons work a ring of eight galleries around a central shaft. Only the gallery under the weather vane can be dug. The vane turns only clockwise and each step burns lamp oil, so whoever leaves the vane where it is hands the opponent that gallery for free.

## Components
- Ring of 8 galleries (N, NE, E, SE, S, SW, W, NW), each holding a stack of 3 salt tiles.
- 24 salt tiles in 3 grades (White, Grey, Rose), 8 per grade, valued 1,1,2,2,3,3,4,4. The grade shows on the back and the value is on the face.
- 1 weather-vane marker.
- 3 contract cards (one per grade).
- Oil tokens: 5 for the first player, 6 for the second.

## Rules
**Setup.** Shuffle the tiles face-down into the 8 stacks of 3. Every tile's grade is public, so all stack colour sequences are visible, but values are hidden. Deal each player 1 contract card secretly and set the third aside face-down. Chance picks 12 distinct tile positions: 6 go privately to each player, who looks at those values. Which positions each player peeked is public. Place the vane on a random gallery. P1 moves first, and players then alternate single actions.

**Actions (on your turn choose one):**
1. **Turn & Dig (r = 0..7):** Rotate the vane r steps clockwise and pay r oil. The gallery it now points at must be non-empty. Take that gallery's top tile into your store face-down. You see its value. The opponent sees only its grade unless they had peeked it. If no non-empty gallery is reachable with your oil, you may rotate free to the nearest non-empty gallery clockwise and dig there.
2. **Survey (gallery g):** Pay 1 oil and privately look at every tile in gallery g. The vane does not move. Each player may survey at most 2 times in the game, and the opponent sees which gallery was surveyed.

Oil can never go below 0.

**Information.** Public: stack grades, vane position, every action (rotation amount, gallery dug, grade taken, gallery surveyed), oil totals, peek positions, and the grades in each store. Private: your contract, the values you peeked or surveyed, and the values of your own tiles.

**Scoring and end.** The game ends when all 24 tiles are taken. That takes at most 24 digs + 4 surveys = 28 turns, so the game is finite. Each player scores:
- the sum of their tile values;
- the value of their contract-grade tiles again (so those tiles count double);
- +3 for each grade where they hold strictly more tiles than the opponent. These counts are public;
- +1 per leftover oil.

Higher total wins. Equal totals are a draw.

## Hidden information and chance
Each player privately knows their contract and different tile values (peeks, surveys and their own digs). Chance only shuffles values and grades, deals contracts and picks peek positions. All three grades have equal value totals, and both players see the same public colour structure, so chance changes what each player knows, not how many points are available. Values come out a tile at a time through digs and surveys, and the opponent's contract becomes clear from which grades they chase. No single final reveal decides the game: majorities are public all along, and the only hidden final quantity is the opponent's contract doubling, which a strong player has usually deduced by midgame.

## Why it is strategically deep
- **Tempo versus denial:** Digging with r=0 is free but leaves the vane on that gallery. The opponent then gets the next tile at no cost, and they may have peeked it. Paying oil to turn the vane costs points now but can strand the opponent in front of a gallery that is bad for them.
- **Greedy is exploitable:** Grabbing the highest known value often exposes a 4 underneath to the opponent, or burns oil that is worth 1 point per token. Lookahead about what the vane position leaves for the opponent matters more than the tile taken.
- **Inference:** Peek positions are public, so you know which tiles the opponent knows. Choices like "they paid 3 oil to dig a Grey" reveal both their values and their contract. Surveys trade oil and a turn for information, and they signal interest in a gallery.
- **Concealment:** Chasing your contract grade reveals it. Contesting count majorities in other grades hides it but dilutes your points.
- **No loops:** The vane only turns clockwise and every dig removes a tile, so progress is monotone.
- **Seat balance:** The second player gets 1 extra oil to offset the first player's opening choice, and ties are symmetric draws.

## Closest existing game and how this differs
The closest is the rondel games (e.g. *Imperial*, *Antike*), where a marker advances clockwise and further steps cost money. Here the rondel is shared by both players, and the position you leave it in is the opponent's free option. That makes it a tempo/denial engine over a partially known, depleting stack structure. The game also loosely resembles the shared-cursor picking of *Hey, That's My Fish!*. There is no bidding, no bluff-calling, no trick-taking and no grid movement. The hidden information is asymmetric value knowledge plus a secret contract, deduced from costly public choices.

## Determinization sampler
From player i's view:
1. **Opponent's contract:** sample one of the 2 grades that are not i's own contract. Optionally weight the choice by the grades the opponent has taken and the oil they paid for them.
2. **Tile values:** for each grade, take the multiset {1,1,2,2,3,3,4,4} minus every value i knows. That covers i's peeks, surveys and own store, plus any of the opponent's tiles that i had peeked. Shuffle the remaining values uniformly into the unknown positions of that grade: unknown gallery tiles and the opponent's unseen store tiles.

Grades are public, so every sample is consistent and no rejection is needed. The opponent's private knowledge (their peek and survey positions) is public as a set of positions, so the sampled values automatically define what the opponent "knows".

## Size estimate
- **Decisions:** 24-28 per game (12-14 per player).
- **Branching:** up to 8 dig options (fewer when oil is low or galleries are empty) plus up to 8 survey options. Typically 4-12 legal moves.
- **Distinct action ids:** 16 (Dig r=0..7, Survey g=0..7). Chance nodes come only at setup.
- **State:** 24 tile positions, a vane position, 2 oil counts, 2 survey counters, 2 contracts and knowledge masks.

## Mechanics tags
shared-rondel, tempo, denial, hidden-values, secret-objective, deduction, majority, resource-cost, depleting-stacks
