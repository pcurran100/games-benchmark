# Borrowed Guides

## Pitch (2 sentences)
Two rival expeditions hunt different relics with the same four hired guides, whose stamina is shared and finite. Each relic is claimed by gathering a secret combination of guides on its site, so every step you pay for can complete the rival's hidden find, and a worn-out guide stays put forever.

## Components
- **Map of 9 sites:** a centre site called the Hub, and a ring of eight sites: N, NE, E, SE, S, SW, W, NW.
  - Each ring site is adjacent to its two ring neighbours.
  - The Hub is adjacent to N, E, S and W.
  - Each ring site has 2 claim slots.
- **4 guides,** each with a public stamina track: Scout (S), Boatman (B), Climber (C), Digger (D).
- **24 relic cards.** Each card names a site and the guides it requires. Each ring site has three cards:

| Site | Cards |
|---|---|
| N | SB, BC, SBC |
| NE | SC, BD, SBD |
| E | SD, CD, SCD |
| SE | BC, SB, BCD |
| S | BD, SC, SBC |
| SW | CD, SD, SBD |
| W | SB, BC, SCD |
| NW | SC, BD, BCD |

  A card that requires 2 guides is worth 3 points. A card that requires 3 guides is worth 5 points.
- **6 Patron cards:** River, Spade, North, South, Grand, Rival.
- Claim markers in two colours.

## Rules
**Setup.**
1. All four guides start on the Hub with 10 stamina each.
2. Shuffle the relic cards. Deal 4 to each player as a private hand. Turn 2 face-up as **Rumours**. The rest form the face-down deck.
3. Deal each player 2 Patrons. Each player secretly keeps one and discards the other face-down, out of the game.
4. The second player starts with 1 point. The starting seat alternates between games.

**Turn.** Do these steps in order:
1. **Claim** (optional).
2. **Action.** Choose exactly one:
   - **Move:** choose a guide with stamina left. Move it to a site at distance 1 or 2 (shortest path) and reduce its stamina by that distance. A guide at 0 stamina is exhausted and never moves again.
   - **Rest:** do nothing.
   - **Survey:** discard one hand card face-up, then Draw.
3. **Claim** (optional), but only if you did not claim in step 1. You may claim at most once per turn.

**Claim.**
- You may reveal a hand card if its site has a free slot and every guide it requires is standing on that site.
- Put your marker in a slot there, score the card's value, then Draw.
- Claimed and surveyed cards stay face-up.

**Draw.**
- Take one Rumour and refill the Rumour row from the deck, or take the top deck card unseen.
- If no cards remain anywhere, skip the draw.

**End.** The game ends at the end of a turn if any of these is true:
- all four guides are exhausted;
- all 16 slots are full;
- that turn and the previous turn both had no Move.

**Scoring.** Add your relic points and your Patron bonus. Patron bonuses count your own claimed relics:
- **River:** +2 for each relic that requires the Boatman.
- **Spade:** +2 for each relic that requires the Digger.
- **North:** +2 for each relic at W, NW, N or NE.
- **South:** +2 for each relic at E, SE, S or SW.
- **Grand:** +3 for each 3-guide relic.
- **Rival:** +2 for each site where both players have a marker.

The higher total wins. If totals tie, the player with more claimed relics wins. If that also ties, the player who did not start wins.

**Observations.**
- Public: every Move (guide, path, stamina left), Rest, Survey discard, claim, which Rumour was taken and what refilled the row, and the fact that a player drew unseen.
- Private: your own hand, the card you drew unseen, and your Patron.

**Bound.** No two consecutive turns can both lack a Move, and there are only 40 stamina steps in total. So a game lasts at most 81 turns.

## Hidden information and chance
- **What each player hides:** 4 relic cards, which are also the routes they are pursuing, and one Patron.
- **Chance nodes:** only the initial deal, unseen draws, and Rumour refills.
- **How hidden information is uncovered:**
  - Claims reveal cards.
  - Rumour takes reveal a card held by a known player.
  - Surveys reveal what a player abandoned.
  - Declined claims are visible to an attentive opponent. If a configuration stood open and the player did not claim, they probably lack that card, or they are slow-playing it.
  - By mid-game a careful observer can usually narrow the rival's hand to a handful of candidate cards and their Patron to two.
- **How luck is limited:**
  - The Rumour row and Survey let players trade tempo or information for better cards.
  - Every configuration on the board can be used by either player, so who wins depends on who forms which configuration, when.

## Why it is strategically deep
Every Move does three things at once, and they pull against each other:
1. It spends stamina that both players need.
2. It may complete a configuration for you.
3. It may complete or set up one for the rival.

The key fact is that a guide brought next to another guide creates a threat for *whoever holds the matching card*. Each of your moves therefore leaves the opponent a board you must judge against their probable hand. Further pressures:
- **Exhaustion is permanent.** It turns a guide into a fixed anchor, so stamina management becomes positional play.
- **Slot scarcity.** Two slots per site, against three cards per site, creates races. Holding SB and SBC at N is strong, but only if the rival does not take a slot there first.
- **Ending the game.** The end condition "two turns without a Move" creates endgame zugzwang. A leader who Rests forces the trailer to spend stamina, and that spending may open configurations for either side.

## Competing plans and room for creativity
1. **Patron specialist.** Example: a River player keeps the Boatman moving, claims every relic that needs him, and uses Surveys to cycle towards Boatman cards. The Patron leaks as claims accumulate, so the rival starts parking the Boatman far away.
2. **Tempo collector.** Grab many cheap 3-point pairs quickly, using guides the rival has just positioned, and fill second slots to deny the rival.
3. **Anchor and freeze.** Deliberately run one guide down to 0 on a site where several of your cards need it. Example: freeze the Digger at E while holding E-SD and E-CD. It can never be dragged away, and each later Move of a single other guide claims for you.
4. **Contest and deny.** Take Rumours that match sites the rival is building at. Crowd sites where they already hold a slot (Rival Patron). Exhaust guides away from their suspected targets.

**Typical open positions:**
- **Claim now or set up something bigger.** Option A is to move the Boatman 2 steps and claim a 3-pointer now. Option B is to move the Climber 1 step so that S, B and C will meet next turn for a 5-pointer the rival cannot easily break, because the Scout is nearly exhausted. Option C is to Survey a dead card and keep the board unchanged. All three often score within a point of each other.
- **Two equal anchors.** Late in the game, freezing the Scout at NW and freezing it at SW can serve different halves of your hand equally well. The choice depends on which half you want the rival to believe in.

**Deviations a strong player makes:**
- Leaving a pair of guides together on a site with an open slot, when every card at that site that could match is already visible (in your hand, in the Rumours, or claimed).
- Slow-playing a claim when the rival provably cannot fill the site, so that the claim does not reveal your Patron.

## What a strategy book would say
1. **"Never end your move with two guides together on a site that has a free slot unless you claim there."**
   *Wrong when:* the cards that could match are all visible. It is also wrong when the configuration is a lure: the rival spends stamina breaking it, and that stamina was what they needed for their own route.
2. **"Spend stamina from the guide your hand needs least."**
   *Wrong when:* you can exhaust a needed guide *onto* your best site, so it becomes a permanent anchor that serves you every turn.
3. **"Take Rumours early for selection, draw unseen late for secrecy."**
   *Wrong when:* a Rumour matches the site where the rival just placed a guide. Taking it denies them even if it is a poor fit for you. Drawing unseen early is right when your Patron is already readable.
4. **"Claim at once; delay loses slots."**
   *Wrong when:* claiming the 3-point card fills the slot your 5-point card needs, and the rival cannot contest the other slot. Also wrong when the claim would confirm your Patron while the rival still controls guides that could stop that Patron's remaining relics.
5. **"Keep guides near the Hub; centrality equals flexibility."**
   *Wrong in the late game:* central guides serve both players equally. Pushing them to the far ring, near your sites and away from the rival's suspected sites, is worth the stamina.
6. **"When ahead in the endgame, Rest to force the opponent to move."**
   *Wrong when:* the remaining stamina sits in guides that only help the rival. Resting hands them free claims.
7. **"Survey cards whose site is full or whose guides are exhausted elsewhere."**
   *Wrong when:* the tempo matters more. A Survey is a non-Move turn, so it gives the rival a free positional move or lets them end the game while ahead.

## Seat balance
- **Opening tension:** the first Move from the crowded Hub can open a site to the reply. The starting player picks a guide and site that clash least with their own hand; cards in your own hand cannot match the rival.
- **Compensation:** the second seat starts with 1 point, and the starting seat alternates between games. Self-play tuning adjusts the bonus (−1 to +2) to reach a 40–60% win rate for the first seat.
- **Ties** are rare (totals around 25–35, two tiebreaks).

## Why simple play loses
- **Greedy one-move lookahead** claims whenever it can and otherwise picks the move that is best right now. It routinely leaves guides paired for the rival, spends its anchors, and Rests at the wrong moments.
- **First-legal** play spends stamina without aim.
- **Random play** gives away configurations every turn.

A search player that models the rival's likely hand avoids completing configurations the rival can claim, and it denies slots and Rumours. This should win well over 65% against all three.

## Closest existing games and how this differs
- **Heimlich & Co. / Top Secret Spies (shared pawns, secret identities).**
  - In those games, scoring depends on where the shared pieces stand at fixed scoring moments.
  - Here, scoring is a race to *claim* combinations of several guides at once, and each site has only 2 slots.
  - Objectives refresh through drawing, stamina is per guide, and permanent exhaustion acts as anchoring.
- **Ticket to Ride (hidden destination cards).**
  - That game's hidden goals are pursued with each player's own trains.
  - Here, every piece is shared and a completed configuration benefits whoever holds the matching card.
- **Mirror Locks (this benchmark).**
  - Its charters target single barges moving under coupled water levels.
  - Here, goals are combinations of several guides gathered on one site, claimed by either player.
- **Turncoat Chancery (this benchmark)** uses secret mandates that change over the game. Borrowed Guides uses neither changing mandates nor petitions, and none of the core loops on the forbidden list.

## Determinization sampler
Exact, sampled from player *i*'s point of view:
1. **Unseen relic pool U:** all 24 cards minus *i*'s hand, the Rumour row, claimed cards and surveyed cards.
2. **Known cards:** any Rumours the opponent has taken and not yet revealed are known to be in their hand. Fix those.
3. **Opponent hand:** fill the rest of the opponent's hand (the hand size is public) uniformly from U.
4. **Deck:** shuffle the remaining cards of U as the deck.
5. **Opponent Patron:** the opponent was dealt 2 of the 4 Patrons that *i* has not seen. Sample that pair uniformly, then which of the two they kept uniformly. The Patrons not chosen and *i*'s discard are out of play.
6. **Optional refinement:** weight each sample by how likely the opponent's earlier declined claims are. For example, use a factor of 0.3 for each open configuration they declined with a matching card. This is done by importance weighting, not rejection.

## Size estimate
- **Decisions per game:** about 30 Moves, which are split into two decisions each (choose a guide, then choose a destination). Add about 5 Rests or Surveys, about 13 claim choices, about 15 draws and 2 Patron choices. That is roughly 90–100 decisions, all well inside the 40–150 range.
- **Branching factor:**
  - Choosing a guide or Rest or Survey: up to 6 options.
  - Choosing a destination: up to 8.
  - Claiming: at most 5 options.
  - Drawing: at most 3.
  - Choosing the Survey card: 4.
- **Action ids (73 total):** 4 guide selections, 9 destinations, Rest, Survey, 24 Survey-discard ids, 24 claim ids, Skip, 3 draw choices, 6 Patron choices.
- **Playout cost:** the state is tiny (9 sites, 4 guides, 24 cards), so a random playout takes about 1–2 ms in Python.
- **Game record:** about 80 event lines, roughly 1,200–1,500 tokens.

## Risks
- **Greedy claiming may be too strong** if the deal produces many easy pairs. Possible fixes: the second slot of each site could cost +1 stamina, or 2-guide cards could be worth 2 points.
- **Patron swing** could make the single end-of-game Patron reveal decide too many games. Possible fix: cap the bonus at +8.
- **The opening may be dominated by luck** of whose cards match the first pair formed. This should be measured, and the guides' start sites adjusted if needed.
- **Endgame Rest wars** could get shallow. The "no two consecutive non-Move turns" rule is meant to bound this.

## Mechanics tags
Asymmetric hidden objectives; shared neutral pieces; combination claims; shared depleting stamina; permanent exhaustion as anchoring; slot racing; open/blind drafting; hand inference from declined actions; endgame zugzwang.
