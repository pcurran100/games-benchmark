# Tideloom

## Pitch (2 sentences)
Two weavers feed coloured threads into a strip of cloth while the tide drags finished rows out of reach, but each weaver secretly profits from only two of the six dyes. Every thread you lay up helps your own colours, blocks your opponent's, or hides your intentions, and the tide decides how long anyone has to answer.

## Components
- 30 thread tiles: 6 colours (Red, Orange, Yellow, Green, Blue, Violet) x values 1-5.
- 15 Dye cards, one for each pair of colours. (Implementation: chance deals 4 distinct colours, 2 to each player.)
- A loom strip with three open row slots: **Far**, **Mid** and **Near** (Near locks next), plus a track for locked rows.

## Rules
**Setup.** Chance gives each player 2 secret colours, 4 different colours in total. The other 2 colours are *neutral* and belong to no one. Shuffle the tiles and deal each player a hidden hand of 4. The other 22 form a face-down draw pile. Three empty rows are open: Near, Mid and Far.

**Turn structure.** The game has 15 rounds of 2 placements each, 30 placements in total. In odd rounds Player 1 places first; in even rounds Player 2 places first. A placement:
1. Choose one tile from your hand and put it face-up in Near, Mid or Far. A row can hold any number of tiles.
2. If the draw pile is not empty, draw 1 tile.

**Tide.** After rounds 1-14, the tide moves. Near locks and is scored, Mid becomes Near, Far becomes Mid, and a new empty Far opens. After round 15, Near, then Mid, then Far lock and are scored in that order. The game produces 17 locked rows in total.

**Dyeing a row.** When a row locks, add up the tile values of each colour in it. If one colour has the highest total, the row is *dyed* that colour. If the row is empty or the highest total is tied, the row is *bare*.

**Scoring.** Locked rows form a sequence. A *band* is a run of consecutive locked rows dyed the same colour. When a row is dyed colour c, the player who secretly holds c scores 1 + (the number of rows directly before it in the same band of c). A band of k rows is therefore worth 1+2+...+k. A row dyed a neutral colour scores nothing, and so does a bare row. Any row that does not match ends the band.

**Actions.** Each legal action is one (tile in hand, row slot) pair, so a player has up to 4x3 = 12 options. There is no passing.

**Information.**
- Each player sees: their own colours, their own hand, every placed tile and which row it is in, all locked rows and dyes, both players' running *public facts* (which rows are dyed which colour), the size of the draw pile and the size of the opponent's hand.
- Each player does NOT see: the opponent's colours, the opponent's hand, or the draw pile order.
- Points are recorded secretly. Players can work out their own score, but not the opponent's.

**End.** The game ends when all 17 rows have locked, after exactly 30 placements. Both players reveal their colours and total their points. The higher score wins. If scores tie, the player with the longest scoring band wins. If that also ties, the game is a draw.

## Hidden information and chance
- **Hidden from the opponent:** your two colours (6 possible pairs from the opponent's view) and your 4-tile hand.
- **Chance decides:** the colour deal and the tile order. Both mainly decide *what each player knows*. The colour deal changes no physical resource: all colours have identical tile sets, and both players can play every tile. A "bad" hand is only bad relative to colours. Every tile still has full value for blocking, bluffing or band-breaking, and 22 later draws smooth out the luck of the opening hand. Outcomes depend on timing (which row to use), reading the opponent's colours, and concealing your own.

## Why it is strategically deep
- **Help vs. reveal.** Heavy plays in your own colours win rows but announce your colours. Once your opponent reads them, they can contest those rows with a neutral or their own colour. Strong players spread their investment, make decoy plays into neutral colours, and build bands late.
- **Tide timing.** A tile in Near is almost final; the opponent gets at most one reply. A tile in Far commits early and invites up to 5 replies, but Far is where bands get set up. Because the first-player role alternates, two placements in a row by the same player create real tempo shots on Near.
- **Blocking under uncertainty.** To stop the opponent's band, you need a colour that beats theirs without accidentally dyeing the row in their *other* colour. You must infer which of the 4 non-own colours are theirs and which are neutral. A neutral dye is the cleanest block, but you only know it is neutral if you have inferred correctly.
- **Band economics.** Bands grow in value quadratically, which rewards continuing a colour run. Each extra row in a run is worth more and is also more obvious, so breaking a long band with a cheap bare row (create a tie) is a key defensive resource.
- **No dominant strategy.** Always playing your own colours is readable and gets punished. Always blocking gives up your own scoring. Pure bluffing wastes tempo. The best mix depends on the opponent's beliefs, so you need to model what your actions reveal.

## Closest existing game and how this differs
**Heimlich & Co.** (hidden colour identity over shared pieces) and **Battle Line / Schotten Totten** (playing number cards into contested lines). Tideloom differs in several ways:
1. There are no player-owned sides or formations. Every row is shared, and the same tile can serve either player depending on hidden ownership.
2. A sliding three-row "tide" window enforces lock timing, so rows close on a schedule instead of when claimed.
3. Scoring comes from runs of consecutive dyes (bands) along a sequence, not from winning individual lines.
4. Each player holds two colours, and two colours are neutral, so blocking needs inference about which colours are neutral, not only who owns what.
There is no movement or dice track as in Heimlich, and there is no bidding or bluff-calling.

## Determinization sampler
From player i's information set:
1. **Colours.** List the 6 pairs drawn from the 4 colours not held by i. Every pair is always consistent, because no observation rules one out, so sample uniformly. An optional likelihood weighting is possible: weight each pair by the product over the opponent's past placements of a softmax policy score.
2. **Hand.** Unseen tiles = 30 - own hand - all placed tiles. Shuffle them, give the opponent as many tiles as their known hand size, and the rest form the draw pile in random order.
No rejection step is needed. Every sample is consistent by construction.

## Size estimate
- Decisions: exactly 30 per game (15 per player), plus chance nodes for the initial colour deal and the tile draws.
- Branching: 12 options for most of the game. It falls to 9, 6 and 3 as hands empty in the last 3 placements per player.
- Distinct action ids: 30 tiles x 3 slots = 90 player actions. Chance outcomes are modelled separately: colour assignment and tile draws over 30 tile ids.
- State: 30 tile locations, 4 colour assignments, round counter and a locked-dye sequence of length 17. This is very small.

## Mechanics tags
hidden-objective, hidden-hand, sliding-window, tempo, inference, bluffing-by-action, area-majority, set-collection-runs, deduction
