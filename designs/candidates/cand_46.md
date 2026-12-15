# Sandbar Pilots

## Pitch (2 sentences)
Two harbour pilots draft waiting ships from a shared roadstead into secret holds, then race to bring them in over a sandbar whose depth rises with the tide but is dragged down to the draught of every ship that crosses. Each crossing scores you points and sets the channel your opponent must use next, so you need to remember what they drafted to know when to cash your big ships and when to block theirs with a small one.

## Components
- 40 Ship cards: 4 cargo colours (Red, Blue, Green, Yellow) x draught 1-10. Each card is unique.
- Bar marker on a depth track 1-10.
- Roadstead: 5 face-up slots (the shared pool). Deck: face-down draw pile.
- Each player has a Hold (hidden hand, limit 6) and a Harbour (face-up row).

## Rules
**Setup.** Shuffle the 40 ships. Deal 3 face-down to each Hold. Deal 5 face-up into Roadstead slots 1-5. The rest form the Deck (27 cards). Bar = 3. A chance event picks the first player (P1).

**Turn order.** 48 turns in snake order, by pairs: P1,P2 | P2,P1 | P1,P2 | ... (24 pairs, so each player takes 24 turns and gets the "double turn" equally often). After **every** turn, Bar rises by 1 (max 10).

**Actions.** On your turn, choose exactly one:
1. **Hail slot k** (Hold has fewer than 6 cards, slot k occupied): take that Roadstead ship into your Hold. Both players see which ship it was. Refill slot k face-up from the top of the Deck, if any.
2. **Sound** (Hold has fewer than 6 cards, Deck not empty): privately look at the top two Deck cards. Then, as a second decision, keep one in your Hold and put the other back face-down on top of the Deck. If only one card remains, take it. Your opponent sees only that you sounded.
3. **Pilot ship X** (X in your Hold, draught of X <= Bar): place X face-up in your Harbour. Then set Bar = draught of X. (The end-of-turn +1 still applies.)
4. **Wait**: do nothing. Always legal.

So piloting a ship exactly at the Bar lifts the channel for your opponent; piloting a lower ship drops it on them.

**Information.** Public: Roadstead, both Harbours, Bar, Deck size, both Hold sizes, and every action taken (including which Roadstead ship was hailed). Private: your own Hold contents and the cards you saw while sounding. Hailed cards are not re-displayed; only memory keeps track of them.

**Scoring and end.** The game ends after turn 48. Each player scores:
- + draught of every ship in their Harbour;
- + 5 for each complete set of four different colours in their Harbour (a ship counts toward at most one set);
- - 3 for every ship still in their Hold ("stranded").

The higher score wins. If scores are tied, the player with more ships in their Harbour wins. If that is also tied, the game is a draw.

## Hidden information and chance
- **Hidden from the opponent:** your Hold. That includes the 3 starting ships and every ship gained by Sound. It also includes which of your publicly hailed ships you still hold, though that can be worked out exactly by anyone who remembers your hails and watches your pilots. The top Deck card after a Sound is known only to the sounder.
- **Chance decides:** the deal (starting Holds, initial Roadstead) and the Deck order, so it decides what enters the shared pool and what a Sound offers. It never resolves a contest. Every point comes from a ship a player chose to draft and chose when to pilot. Nothing random happens at scoring.
- **Why chance mostly affects knowledge:** about 15% of the 40 ships start hidden. Over the game the opponent's Hold becomes mostly *known-by-memory*: hails are public, pilots reveal cards, and refills often surface cards a sounder returned. Starting-hand quality differences (average draught sum 16.5 each) are small next to ~25 draft decisions and the ~60-80 point totals. Hidden ships come out gradually through pilots, one card at a time. The final reveal of stranded ships costs only -3 each, and their owner knew that in advance, so it is never a swing that luck decides.

## Why it is strategically deep
- **Scoring vs channel control.** Every pilot scores its draught *and* resets the shared Bar. Cashing a 4 when the Bar is 9 earns 4 points but hands your opponent a Bar of 5 instead of 10. That is a block if they are sitting on a 9 or 10. If they hold only small ships, it simply wastes your tempo.
- **Climbing creates a chicken game.** Piloting exactly at the Bar lifts it for your opponent first. Two players both holding big ships must decide who opens the deep channel. Whoever pilots slightly early gives the other the higher window. Whoever waits risks a block.
- **Drafting is denial and commitment.** A hailed 10 is worth 10 if it ever crosses but -3 if stranded. It also tells the opponent exactly what to block against. Hailing a low ship gives you blocking ammunition and fills a colour set, and the opponent sees that too. Sound gives you a hidden pick at the cost of a random, but chosen-from-two, outcome.
- **Two viable plans plus timing.** You can go *Deep-draught* (few big ships, defend the rising Bar) or *Convoy* (many cheap ships across four colours for +5 sets, frequent pilots that keep the Bar low and strand the opponent). Many positions have several reasonable moves: hail for denial, sound to hide intent, pilot now, or Wait to let the tide rise.
- **No dominant strategy.** Greedy play (always hail the biggest, always pilot the biggest legal ship) is beaten by a blocker who drops the Bar just before the greedy player's big ships become legal, which strands them. Pure blocking burns turns on 1-3 point ships and loses to a set builder. Waiting too long strands ships, because the turn limit is fixed.
- **Inference.** Whether the opponent waits or pilots at a given Bar, and what they hail or decline from the Roadstead, gives evidence about their hidden ships. Sounding hides your own intent but leaves a gap the opponent must reason about.

## What a player must remember
The current position shows the Roadstead, both Harbours, the Bar, the Deck size and Hold *sizes*. It does **not** show:
1. **Every ship the opponent hailed, and when.** This is the single most important fact. After the hail the card is face-down in their Hold. Knowing "they hailed Yellow 9 on turn 14 and haven't piloted it" tells you not to let the Bar reach 9 on their turn, and that they need no more Yellow. A player who forgets loses most of their blocking accuracy. In playtesting terms we expect them to strand fewer of the opponent's ships and to let 1-2 big crossings (10-20 points) through per game.
2. **Your own Sound history.** That covers the card you put back on top (you know what the next Sound or refill gives), and whether the opponent's later Sound saw it. If that card never reappears, it is in their Hold.
3. **Which hidden-slot ships are still unaccounted for.** The unseen set is 40 minus the Harbours, Roadstead, your Hold and the opponent's remembered hails. Counting it tells you, for example, "only two 8+ ships are unseen, and the opponent has 3 unknown cards." That bounds the risk of raising the Bar. Without the hail history this count is impossible.
4. **The opponent's past behaviour at each Bar level.** A player who waited at Bar 8 with 5 cards in Hold, and then hailed a 2, is probably saving a deep ship and arming a blocker. This only shows up when you compare past turns.
5. **Colour needs.** These are visible in Harbours, but the opponent's *held* colours (from remembered hails) decide whether denying a Roadstead colour hurts them.

A player with perfect memory can usually name 3-5 of the opponent's 5-6 held ships by mid-game. A forgetful player knows only the Hold count and plays the Bar blind.

## Closest existing game and how this differs
The closest is **Ticket to Ride's card draw** (open face-up market plus blind deck draws into a hidden hand, then spending cards to claim). The closest in tempo terms is **Lost Cities** (play cards when the sequence allows). Here the defining structure is a **single shared numeric gate (the Bar)** that every play both scores against and *rewrites* for the opponent: it is set to the crossing ship's draught and rises by 1 each turn. That makes each pilot an offensive cash-in and a defensive block at once. There are no per-player ascending piles, no routes or majorities, no bidding, and no tricks. Sound's "keep one, return the other to the top" mechanism also plants private knowledge of the shared pool's next item, which later public refills can confirm.

## Determinization sampler
Track the following from the observed history:
- **Known opponent cards:** hailed ships not yet piloted.
- **Opponent unknown slots:** the 3 starting cards, plus one per opponent Sound, minus unknown cards they have since piloted (piloted cards remove from known first if they match a hail, otherwise from the unknown slots).
- **Known top card:** the card you returned in your last Sound, if nothing has been drawn since.
- **Returned-card ambiguity:** if you returned card R and the opponent then sounded, R is either in their Hold or back on top of the Deck. If a later refill or Sound showed R, its location is known.

Sampling: let U = all 40 cards minus the Harbours, Roadstead, your Hold and the known opponent cards. Place any card fixed by your Sound knowledge (top card, or R with 50/50 hold/top where ambiguous). Then deal the remaining U uniformly into the opponent's unknown slots and a random Deck order. All these constraints are local, so no rejection loop is needed. Optionally, weight samples by a likelihood of the opponent's past Wait or Pilot choices, for example by rejecting samples where they waited while holding an at-Bar ship that would have completed a set.

## Size estimate
- **Decisions:** 48 turns plus one keep-choice per Sound (~6-10), so ~55-58 decisions per game.
- **Branching:** typically 5-12 options: up to 5 hails, Sound, up to 6 pilots, and Wait. A keep-choice has 2.
- **Distinct action ids:** 5 (Hail slot) + 1 (Sound) + 2 (keep first or second seen card) + 40 (Pilot ship id) + 1 (Wait) = **49**.
- **State:** the location of each of 40 cards, plus Bar, turn index and sound-knowledge flags. This is small and MCTS-friendly.

## Mechanics tags
drafting-shared-pool, hidden-hand, blind-draw, shared-threshold, tempo, blocking, set-collection, card-counting, deduction, memory
