# Saltpan Pilgrims

## Pitch (2 sentences)
Two pilgrims cross a tidal salt marsh. Each one is paid by hidden salt pans that dry out whenever their marsh kind floods, and spends the salt in public on relics whose prices fall while they sit unclaimed. You win by reading your rival's hidden purse from the history of tides and purchases, so you know when you can wait for a bargain and when you must buy now.

## Components
- 18 pan tiles: 3 marsh kinds (Reed, Samphire, Creek), each kind with values 1,1,2,2,3,3.
- 12 tide cards: 4 Reed, 4 Samphire, 4 Creek.
- 30 relic cards: 10 per kind, each with price/VP 2/1, 3/1, 3/2, 4/2, 5/3, 6/3, 6/4, 7/4, 8/5, 9/6.
- Dust markers, salt counters (kept behind a screen), start-player marker.

## Rules
**Setup.** Each player gets three random face-down pans: one of value 1, one of value 2 and one of value 3 (kinds are random). Shuffle the other 12 pans into a face-down dig stack. Shuffle the tides and the relics. Deal 4 relics face-up into a row. Each player takes 3 hidden salt. P1 starts odd rounds and P2 starts even rounds.

**Round (12 rounds).**
1. *Tide:* reveal the next tide card. Its kind is flooded this round. Afterwards, discard the card face-down.
2. *Income:* each player secretly gains the sum of the values of their pans whose kind is not flooded.
3. *Actions:* the players alternate turns, start player first, until each has taken 2 actions (S, O, S, O).
4. *Dust:* each relic still in the row gains 1 dust. Then refill the row to 4 from the deck. New relics have 0 dust.

**Actions** (choose one per turn):
- **Buy** a relic in the row: pay its price minus its dust (minimum 1) and place it face-up in front of you. The gap is not refilled until step 4.
- **Dig:** pay 4 salt. Draw the top 2 pans, keep 1 face-down, and put the other face-down at the bottom of the stack. You may hold at most 5 pans.
- **Sink** a relic in the row: pay 1 salt and remove it from the game.
- **Rest:** gain 1 salt.

You cannot pay more salt than you hold. Rest is always legal.

**Information.** Public: every action, including the slot, the price paid and which relic was bought or sunk, and the current tide. Private: your own salt, your pans, and the 2 pans you saw when digging. Earlier tides are not displayed. Each kind floods exactly 4 times.

**Scoring and end.** The game ends after round 12, so it lasts exactly 48 actions plus the keep choices from digs. Reveal all pans. Each player scores:
- the VP printed on their relics;
- **Home marsh:** +1 for each relic whose kind matches at least one of their pans;
- **Majority:** for each kind, +3 to the player with strictly more relics of that kind.

Leftover salt scores nothing. If the totals are tied, the player with more leftover salt wins. If that is also tied, the game is a draw.

## Hidden information and chance
- **Hidden from the opponent:** the kinds of your three starting pans (the values 1/2/3 are known), the kind and value of every pan you dig, your salt stock, and the pans you saw and buried while digging.
- **Chance decides:** the kinds of the starting pans, the tide order, the relic order and the dig draws.
- **Why chance mostly shapes knowledge, not the result:** every player starts with pan values 1+2+3, and every kind floods exactly 4 of the 12 rounds. Starting-pan income is therefore exactly 12×6 − 4×6 = 48 salt for both players. Chance changes only *when* the salt arrives, which is exactly what the opponent tries to infer. Digging uses draw-2-keep-1, which softens the luck of the draw. Pans are revealed at the end, but the home-marsh bonus depends on choices made openly (which relics you bought), so the final reveal confirms the inference rather than swinging the result.

## Why it is strategically deep
- **Wait or buy:** a relic gets 1 cheaper every round it sits in the row. Waiting saves salt, but only if the rival cannot or will not take it first. Whether they *can* depends on their hidden stock, so the timing of every purchase is a bet on your estimate of their purse.
- **Engine vs points:** a dig costs 4 salt and a whole action. It pays back only over the remaining rounds, and only in rounds when its kind does not flood. Early digging builds an engine; late digging mostly buys a home-marsh kind or a disguise.
- **Specialise vs contest:** buying the kinds you hold earns the home-marsh bonus but tells the rival what you hold. They can then sink or buy those relics, or plan around your floods. Spreading across kinds hides your pans and fights for majorities but gives up the +1s.
- **Denial is costly:** Sink spends salt and an action to take a dusty bargain away from a rival you believe can afford it next turn. That is wasted if your read is wrong.
- **Flood timing as a signal:** a player who spends little in a Creek flood probably relies on Creek pans. Sometimes resting during your strong rounds, or buying big in a weak one with saved salt, deliberately misleads.
- **No dominant strategy:** greedy "best VP now" play overpays (no dust) and leaves the majorities open. Pure hoarding loses the contested relics. Pure engine play runs out of rounds. Several plans compete in most positions: buy now, rest for dust, dig, or sink to deny. Their relative value hinges on the hidden purse and kinds.
- **Balance:** start player alternates (6 rounds each), and incomes are equal by construction.

## What a player must remember
The current visible position shows only the relic row and its dust, each player's bought relics, the current tide and the number of pans each player holds. It does **not** show:
1. **Past tides:** which kinds have already flooded, and therefore which floods remain. This decides both players' future income. Forgetting it ruins income forecasts for the last 4–6 rounds.
2. **The opponent's spend in each round:** the price paid (dust varies, so the relics on the table do not show what was paid), 4 per dig, 1 per sink, and +1 per rest. Their current stock is starting salt + income − spend, so it can be reconstructed only from the full history.
3. **The link between tide and spend:** in which flood rounds they bought big or went quiet. This is the main evidence about their pan kinds. Without it, the home-marsh denial targets and their stock estimate become guesses.
4. **When they dug:** each dig adds unknown future income from that round onward. Its timing bounds how much extra salt they have earned.
5. **Your own dig draws:** the pans you saw and buried can't be the rival's starting pans, and the buried one may come back to whoever digs late.
6. **Relic composition:** which relics have been bought or sunk, which tells you which prices and kinds remain in the deck. This affects majority races.

A player who forgets 1–3 effectively plays with the opponent's stock unknown. They mistime purchases, lose roughly 1–2 contested bargains, and misplace denials. We expect that to cost about 6–10 VP in a game of roughly 35–45 VP per player, which decides most games between otherwise equal players.

## Closest existing game and how this differs
The closest are open-market engine builders such as Splendor, or Small World's race row, where skipped combos get cheaper. In those games the purse is public and the market alone drives play. Here the economy is hidden and *its timing is driven by public floods*. All players have equal total income, so the contest is about reading *when* the rival is rich. Prices fall over time but are paid openly, which is neither a sealed bid nor an auction. Pan kinds tie hidden income, end bonuses and flood signals into a single inference problem. No existing game links a public flood schedule to a private income source this way.

## Determinization sampler
From player X's view:
1. The opponent's three starting pans have values 1, 2, 3. Enumerate the 27 kind assignments and drop any that need a tile X holds or saw while digging (each kind has only two tiles of each value).
2. For each opponent dig, draw the kept tile uniformly from the tiles not accounted for. Buried tiles are treated as unknown stack contents.
3. Replay the history: income each round from the sampled pans and the known tides, minus the public spend. Reject a sample if their stock is ever below a payment they made.
4. Shuffle the remaining unseen pans into the stack (keeping X's known buried tile at its tracked bottom position), and shuffle the remaining tides and relics.

The state space is tiny (at most 27 base assignments times a few dig draws), so rejection sampling or exact enumeration is cheap.

## Size estimate
- **Decisions:** 48 action turns plus 1 keep choice per dig (typically 3–8 in total), about 51–56 per game.
- **Branching factor:** up to 10 per action turn (Buy ×4, Sink ×4, Dig, Rest), typically 4–7 after the affordability filter. Keep choices have 2 options.
- **Distinct action ids:** 12 (Buy slot 0–3, Sink slot 0–3, Dig, Rest, Keep first, Keep second).
- **State:** 18 pan positions, tide order, relic order, row with dust, and two stocks, all small.

## Mechanics tags
hidden-income economy, resource inference, descending-price market, engine building, set majority, denial, tempo, deduction from spending
