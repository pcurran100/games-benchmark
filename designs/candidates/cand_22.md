# Lampwright's Atlas

## Pitch (2 sentences)
Rival lampwrights kindle face-down lanterns that secretly pour coloured light into hidden pools each night, then spend that light to claim the festival's charts before the other cartographer can. Every lamp you build is a secret the opponent is trying to reconstruct from your drafts and payments, because a well-aimed gust of the right colour snuffs it out.

## Components
- 40 lantern cards: 4 colours (Red, Gold, Jade, Blue) x (6 glow-1 + 4 glow-2).
- 18 chart tiles: 6 Lanes (2+2 of a colour pair, one per pair, 3 VP); 6 Quarters (3+3 of a colour pair, one per pair, 6 VP); 4 Beacons (3 of one colour, 1 VP and +1 light of that colour every round); 2 Festivals (2 of each colour, 10 VP).
- Per player: a workshop with slots 1-5, a hidden light pool (max 8 total light), a screen.

## Rules
**Setup.** Shuffle the cards; deal 3 to each player secretly; reveal 3 as the Market. Shuffle the charts; reveal 3 as the Chart Row. Pools start empty. P1 is first player in odd rounds, P2 in even rounds.

**Turn structure.** 10 rounds. Each round:
1. *Production (secret):* each lamp adds light of its colour equal to its glow; each Beacon adds 1 of its colour. Gains that would push a pool above 8 are lost (slots in order, then Beacons).
2. *Actions:* players alternate single actions, first player first, until each has taken 3.

**Actions.**
- *Draw:* take a Market card (refill from deck) or the top deck card unseen. Hand max 4.
- *Kindle:* place a hand card face-down in your lowest empty slot. A glow-2 card costs 2 light of its own colour, paid openly.
- *Release:* show a hand card and discard it; gain (1 + glow) light of its colour.
- *Claim:* pay a Chart Row tile's exact cost openly; keep it face-up; refill the row.
- *Gust (max once per round):* show and discard a hand card of colour C (it must be glow-1 if you hold a glow-1 of C) and name an opponent's occupied slot. That lamp is revealed to both. If it is colour C it is discarded and the slot empties; otherwise it is turned face-down again.
- *Pass.*

Discarded cards go face-down to a discard pile and never return. An empty deck cannot be drawn from; empty Market slots stay empty.

**Information.** Public at the moment it happens: Market and Chart Row contents, which Market card is drawn, every shown card, every payment, and Gust reveals. Permanently visible: claimed charts, Beacons, which slots are occupied, hand sizes, deck size. Private: your hand, your lamps' identities, your light pool (its size is also hidden). Nothing shown earlier is re-displayed later: discards, failed-Gust reveals, and payments survive only in the history.

**Scoring and end.** The game ends after round 10, or at the end of a round in which the Chart Row and chart stack are both empty. Most VP wins. Tie: more unspent light (revealed) wins; otherwise a draw. The game lasts at most 60 actions.

## Hidden information and chance
Each player hides their hand, the colour and glow of each face-down lamp, and their light pool (both contents and size). Chance decides the starting hands, blind draws, Market refills and the order charts appear. All of these mainly affect what each player knows. Light is produced deterministically by lamps the player chose to build, and VP come only from charts claimed by deliberate spending. No single reveal decides the game: lamp identities leak bit by bit through Market drafts, open glow-2 payments, the colours a player spends, and Gust reveals. Both players see the same Market and Chart Row, and the first player alternates by round, so draws even out over 60 actions.

## Why it is strategically deep
- **Engine vs points now.** A card can be released for 2-3 light immediately or kindled for 1-2 light every remaining round. Claiming a cheap Lane now competes with saving toward a Quarter or Festival, which pay more VP per light. A greedy player who releases and claims Lanes falls far behind a player who builds an engine by round 3. An engine still kindling in round 8 has nothing left to convert.
- **Several viable plans.** A focused two-colour engine aims at Quarters. A diverse engine aims at Festivals. Beacons are uncatchable production that cost VP now. Which plan is best depends on the Chart Row and on what the opponent appears to be building, and many positions have two or three reasonable moves.
- **Racing under hidden pools.** Charts are first-come. You must judge whether the opponent can afford the Quarter you are saving for next turn, so you need to estimate their hidden pool from their lamps and past spending.
- **Information management.** Drafting from the Market gives a sure colour but tells the opponent what entered your hand, and so possibly which lamp you kindle next. Blind draws keep your engine secret. Glow-2 kindles reveal a slot's colour. A known lamp is vulnerable to a certain Gust.
- **Disruption with inference.** A Gust only works with the matching colour, so attacks reward reconstructing the opponent's workshop. Bluffing a colour plan through your Claims, while building something else, misdirects their Gusts.
- **No dominant strategy.** Pure engine loses the chart race. Pure points starves. All-in Gust burns cards and actions. Kindling only blind cards gives up the Market choices.

## What a player must remember
The current position shows only: claimed charts, Beacons, how many slots each player has filled, hand sizes, the Market, the Chart Row and the deck count. It does NOT show any of the following:
1. **Opponent lamp colours by slot.** This is learned from glow-2 kindle payments, from Market cards drafted and then kindled, and from failed Gust reveals (shown once, then face-down again). A player who forgets it gusts at random, with about a 25-35% hit rate instead of near-certain, and loses a card and an action on each miss.
2. **Opponent hand contents.** Which Market cards they took and have not yet shown, kindled or discarded. This tells you what their next kindle or release can be.
3. **Opponent light history.** Every payment and release, together with estimated production. The pool is hidden and has no visible counter, so only accumulated history tells you whether they can afford a Quarter or Festival before you. Misjudging this loses races worth 6-10 VP.
4. **The discard pile.** It is face-down. Counting which colours and glows have been used up shapes blind-draw odds and narrows what the opponent's unknown lamps and hand can be.
5. **Which opponent slots were already probed or emptied,** and which of your own lamps the opponent has learned. You need this to decide whether to protect or exploit them.

A player who keeps only the current position plays roughly like a player with no read on the opponent. They lose most races for big charts and waste Gusts, so they should lose clearly to an equally skilled player with full memory.

## Closest existing game and how this differs
The closest game is **Splendor**, where you buy permanent gem producers and race for point cards and nobles. Race for the Galaxy is also close for its dual-use cards. The structure here differs in these ways:
- The whole engine is hidden: face-down lamps and a secret pool whose size is also secret.
- Information is a resource. Drafting openly or blind trades certainty for secrecy.
- There is direct, inference-gated destruction of engine pieces. A colour-matched Gust needs knowledge of the opponent's workshop.
- Every card is either permanent production or a one-shot burst, with no purchasing currency for cards.
- Production is fixed per lamp and capped, so timing the switch from building to claiming is a central decision.

There is no tableau of public purchasable engine cards, no deck-building and no bidding.

## Determinization sampler
For the opponent, sample the identities of the cards that were unknown when they entered the opponent's possession, then replay their history:
1. **Unseen pool.** The 40 cards minus everything you have seen and can locate: your hand and lamps, the face-up Market, all shown cards (releases, Gust discards, revealed lamps), and opponent cards whose identity you know. Every discard is shown before it goes face-down, so discards are known. The pool therefore holds exactly the deck, the opponent's blind-drawn cards and their unknown starting hand.
2. **Replay.** Go through the opponent's history in order. Each blind draw, and each initial hand card, gets an identity sampled uniformly from the remaining unseen pool. For each Kindle, choose uniformly which hand card was placed, restricted to cards consistent with any open payment (a glow-2 kindle fixes the colour and glow; no payment means glow-1). Releases and Gust discards are shown, so they fix hand removals exactly.
3. **Check constraints.** Every failed or successful Gust reveal fixes that slot's identity. Simulate production and payments with the cap rule. Reject the sample if any open payment would have been unaffordable, or if any lamp contradicts a reveal. The final light pool then follows deterministically.
4. Rejection is cheap: at most about 25 sampled cards and 60 events. If rejection rates get high, resample only the lamps involved in the first infeasible payment (local resampling) rather than restarting.
5. The deck order is sampled by shuffling the leftover unseen cards. The chart stack order is shuffled from the unclaimed, unrevealed charts.

## Size estimate
- Decisions: at most 60 (10 rounds x 2 players x 3 actions), typically 54-60. Each one is an engine, race or information decision.
- Branching: usually 6-18 legal actions (Draw up to 4, Kindle and Release up to 4 hand types each, Claim 0-3, Gust up to 4 colours x 5 slots, Pass).
- Distinct action ids: 44. Draw (Market 0-2, deck) = 4; Kindle by card type (colour x glow) = 8; Release by card type = 8; Claim row slot 0-2 = 3; Gust colour x target slot = 20; Pass = 1.
- State: 40 card locations, 18 chart locations, two pools of 4 colour counts at most 8 in total, round and action counters.

## Mechanics tags
engine-building, hidden-engine, dual-use-cards, resource-race, deduction, memory, open-vs-blind-drafting, targeted-disruption, tempo
