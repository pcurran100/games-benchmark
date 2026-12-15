# Tincture Relay

## Pitch (2 sentences)
Two apothecaries work one wall of 12 face-down jars. They peek, swap and brew three-ingredient tinctures, and every brewed tincture is shown once and then sent down a return chute that drops those exact ingredients back into known jars a few brews later. Players who remember where each ingredient went, and what the rival's swaps gave away, can fetch exactly what they need and take away what the rival needs.

## Components
- 30 ingredient tiles: 5 essences (Amber, Briar, Cinder, Dew, Ember) x values 1-6. Each tile is unique.
- A Wall of 12 numbered jar slots (1-12), each holding one face-down tile.
- A Chute: a face-down queue of 12 tiles. Tiles are added at the bottom and drawn from the top.
- Score track. Turn counter for 2 legs of 9 turns per player.

## Rules
**Setup.** Shuffle the tiles. Deal 3 tiles to each player's private hand, 12 face-down onto the Wall slots, and the last 12 face-down into the Chute. Nobody looks at the Wall or the Chute.

**Turn structure.** There are two legs. Leg 1: A moves first. Leg 2: B moves first. Players alternate turns, and each player takes 9 turns per leg (36 turns in all). On your turn, take exactly one action:

**Inspect.** Choose a slot and privately look at its tile. Then either:
- *Leave* it, or
- *Take* it into your hand and put one of your 3 hand tiles face-down in that slot.

Your hand always stays at 3 tiles.

**Brew.** You may brew only if your 3-tile hand forms a tincture:
- *Pure*: all three tiles share an essence. Score = sum of values + 6.
- *Trio*: all three tiles share a value. Score = sum of values + 2.
- *Run*: three different essences with consecutive values. Score = sum of values.

If a hand qualifies as more than one kind, score the best. Reveal the hand and score it. Place the 3 tiles at the bottom of the Chute in ascending value order, with ties broken by essence order A-E. Then choose 3 different slots one at a time. Take each slot's tile into your hand without looking first, and immediately refill that slot with the top Chute tile, face-down.

**Baton hand-off.** After leg 1, each player secretly chooses one hand tile to pass. A chooses first, then B chooses without seeing A's choice. Then the two tiles swap hands.

**Information.** Both players see every action's public part: which slot was inspected, whether the tile was left or taken, every brewed tile and the order it went into the Chute, which slots a brewer took from, and which slot each refill went to. Only the inspector sees an inspected tile. Only the depositor knows which tile was deposited. Only the giver and receiver know the baton tile. The table shows only face-down slots, the scores, the turn and your own hand. It does not show past brews, the Chute's order or past inspections.

**Scoring and end.** The game ends after turn 36. Unbrewed hands score nothing. The higher total wins. Tie-breaks, in order: the higher single tincture, then fewer tinctures brewed. If both are still level, the game is a draw.

## Hidden information and chance
- **Hidden from the opponent:** your hand, the content of every slot you inspected, which hand tile you deposited on each Take, and the baton tile you passed.
- **Hidden from both:** the initial Wall, the first 12 Chute tiles, and any slot nobody has seen since it last changed.
- **What chance decides:** only the initial shuffle. That means which tiles start where, and therefore what each player learns first.

After setup there is no randomness. Information is uncovered gradually: by inspections, by brew reveals, by refills arriving from the known part of the Chute, and by inferences from the opponent's actions. Unlucky first glances cost about a turn, not the game. A typical game has about 8 brews, so no single reveal decides the result. A player's score builds up over about 50 meaningful decisions.

## Why it is strategically deep
- **Plans compete.** You can chase a Pure (high score, but you need three of one of only six tiles), a Trio, or a quick Run. Different moves serve different plans, and the best choice depends on what you know is on the Wall.
- **Brew now or wait (greedy vs. long-term).** Brewing a weak Run banks points now, but it costs a turn and forces three blind draws. It also shows the opponent your tiles, which then sit in the Chute where both of you can track them. Waiting risks the opponent taking your missing piece.
- **Peeking leaves a public trace.** Every Inspect tells the opponent which slots you now know. A Leave says "I didn't want this", which hints at your target essence. A Take says the slot now holds one of your former hand tiles.
- **Choosing deposits.** You choose where your discards go. A known deposit is a private cache you can collect later. If the opponent can work out what you hold, that cache can turn into bait.
- **Denial.** A Take that grabs a tile you know the opponent needs costs you a turn but can ruin their Pure. The tile you hand off at the baton should be useless to them, which means reading their goal from 18 turns of evidence.
- **Brew-draw choices.** When you brew, choosing slots for your blind draws is a memory test. Slots you know (because you inspected them, deposited there, or a tracked Chute tile landed there) are effectively free picks. Slots the opponent has inspected are where their information lies.
- **No dominant strategy.** Inspecting only gathers information and never scores. Brewing at every chance gives away tempo and information. Denial gives away tempo. Leg starts alternate, and each player gets the same number of turns, which keeps the seats balanced.

## What a player must remember
The current position shows only 12 identical face-down slots, the scores, the turn number and your own hand. To play well late in the game you need these details from the history:
1. **Your inspections.** The tile in each slot you looked at, and whether anyone has disturbed that slot since. Losing this turns every Take or brew-draw into a blind guess.
2. **Your deposits.** Which tile you put into which slot, possibly 15 turns earlier.
3. **The Chute queue.** Every brewed tile and its order, counted against the 12 unknown starting tiles. From this you can work out exactly which tile each refill drops into which slot. In the second half of the game most refills come from tiles that were revealed and then hidden again.
4. **The opponent's trail.** Which slots they inspected, left or took, and when. Combined with point 1, this tells you the tiles they took (their hand), what they rejected (their goal), and which slots now hold their discards.
5. **The baton.** The tile you gave is a tile you know they hold. The tile you received narrows down their earlier hand.
6. **Their brews.** Each brew shows which essences and values they have used up, and when their reveals will come back out of the Chute.

**Estimated cost of forgetting:** a player who keeps only the visible position (hand plus scores) has to treat every slot as unknown. Our estimate is that they brew about 40% fewer and weaker tinctures and cannot deny. Against an opponent with full memory they should lose roughly 80-90% of games. Forgetting only points 3-4 (the Chute and the opponent's trail) should still cost roughly 60-70%.

## Closest existing game and how this differs
The closest games are **Concentration/Memory**, crossed with draw-and-discard set collection (**Rummy**) and peek-and-swap card games like **Cabo/Golf**.
- **Unlike Memory:** tiles are not matched in place. Seen tiles move around because of hidden deposits.
- **Unlike Rummy:** discards are not public. They go face-down into a slot the discarder chooses. Melds also do not leave the game: they go into a public queue and come back into specific slots later.
- **Unlike Cabo/Golf:** the face-down tiles are a shared, contested wall, not your own layout. Scoring comes from timed tinctures, not from the lowest total at the end.

The core loop has no counterpart in those games. It is a private glance, then an optional hidden swap that leaves a public trace, then a revealed meld that re-enters known positions through the chute. The baton hand-off adds a one-shot exchange of information between the two halves.

## Determinization sampler
Each player keeps a token ledger, and samples by replaying it forward:
- **Starting ledger.** Every location (12 slots, 12 Chute positions, the opponent's 3 hand positions) holds a token. Initially these are anonymous "?" tokens. Tiles the player has seen become known tokens.
- **Public moves.** These move tokens exactly: Takes, brew-draws, refills and Chute insertions.
- **Opponent deposits.** When the opponent Takes, the slot receives "one of the opponent's 3 hand tokens". The sampler records the hand at that moment.
- **Sampling.** Replay the public log, picking each hidden deposit index (and the opponent's baton index) uniformly. Then deal the tiles not yet located, uniformly, to the remaining "?" tokens.
- **Rejection and backtracking.** Reject a sample if any of my own observations contradicts it (an inspected tile, a brew reveal, the received baton). To keep rejection low, choose deposit indices with forward checking: an index is allowed only if it leaves the token consistent with my next inspection of that slot.

There are at most about 18 opponent deposits with 3 options each, and the pool has 30 tiles, so samples are cheap.

## Size estimate
- **Turns:** 36. An Inspect turn is 2 decisions (slot, then Leave or which tile to give). A Brew turn is 4 decisions. The baton adds 2. A typical game, with about 8 brews, has around 96 decisions. Hard bound: 36 x 4 + 2 = 146.
- **Branching:** 12-13 at turn start, 4 after an inspect, 12/11/10 for brew draws, 3 for the baton.
- **Action ids (32):**
  - Inspect slot 0-11
  - Leave 12
  - Give hand tile 13-15 (hand sorted)
  - Brew 16
  - Draw slot 17-28
  - Baton tile 29-31
- **State:** 30 tile locations plus two scores, the turn counter and the Chute order.

## Mechanics tags
memory, private-peek, hidden-swap, set-collection, conveyor-queue, deduction, denial, tempo, information-leakage, alternating-start
