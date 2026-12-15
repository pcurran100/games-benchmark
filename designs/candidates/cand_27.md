# Monsoon Ropewalk

## Pitch (2 sentences)
Two ropemakers hang hidden-value coils in five drying sheds while they secretly feed rain clouds into one shared face-down Sky queue, which drops a single cloud at the end of every round. Each cloud is shown once and then lost in the gutter, so your rope survives only if you remember which clouds you seeded, what you peeked at, what has already fallen, and where your rival's best coils went.

## Components
- 5 sheds in a row, A B C D E (A-B, B-C, C-D and D-E are adjacent).
- 30 cloud cards with identical backs: 5 each of A, B, C, D, E, plus 5 Clear.
- 12 coil tiles: each player owns coils valued 1, 2, 3, 4, 5, 6 (backs show only the owner's colour).
- A score track.

## Rules
**Setup.** Shuffle the clouds. Deal 4 face-down in a row as the **Sky** (position 1 is the front). P1 privately looks at Sky positions 1 and 3, and P2 at positions 2 and 4. Deal each player 3 clouds as a hidden hand. The other 20 form the face-down deck. Each player holds their six coils in hand. Scores start at 0.

**Turn structure.** The game lasts 28 rounds. P1 acts first in odd rounds and P2 in even rounds. In each round, each player takes exactly one action. Then **Rain** happens. After rounds 7, 14, 21 and 28, a **Market** follows.

**Actions.**
- **Hang(coil, shed):** place a coil from your hand face-down in a shed that holds fewer than 3 coils in total.
- **Shift(coil, left/right):** move one of your hanging coils to an adjacent shed that holds fewer than 3 coils.
- **Seed(cloud):** put a cloud from your hand face-down at the back of the Sky. Then draw 1 cloud if the deck is not empty.
- **Peek(k):** privately look at Sky position k, where 1 ≤ k ≤ min(10, Sky length).
- **Pass:** always legal.

**Rain.** If the Sky is not empty, reveal its front card to both players. Then place it face-down in the gutter, where no one may look at it again. A shed cloud ruins every coil in that shed: each ruined coil is revealed and goes back to its owner's hand. Clear does nothing. Every remaining Sky card moves forward one position.

**Market.** Each player announces the total value of their coils now hanging and adds that total to their score.

**Information.** Each action is announced to both players with its hidden part masked:
- Hang shows the owner and the shed, but not the value.
- Shift shows the origin and destination sheds, but not which coil moved.
- Seed shows only that a card was seeded.
- Peek shows k, but not the card.

The table shows only the following: face-down coils with their owner and shed, the Sky length, the sizes of the deck, gutter and hands, and the scores. It never shows:
- fallen clouds;
- which Sky card each player seeded;
- the results of peeks;
- coil values revealed by Rain;
- past Market totals.

You always know your own hand, your coils and the clouds you seeded.

**End.** The game always ends after the round-28 Market. The higher score wins. If scores are tied, the player whose round-28 Market total was higher wins. If that is also tied, the game is a draw.

## Hidden information and chance
**Hidden from the opponent:**
- your cloud hand;
- the identity of every cloud you seeded and where it now sits in the Sky;
- what you peeked at;
- your two initial Sky glimpses;
- the value of each of your hanging coils, and which coil moved in each Shift;
- which coils are still in your hand.

**Hidden from both players:** the order of the deck, and Sky cards that no one has seen.

**What chance decides:**
- the 4 opening Sky cards;
- each player's opening glimpses;
- which clouds each player holds and draws, which decides which sheds a player can threaten and when.

After round 4, chance makes no rain at all. Every later cloud in the Sky was placed by a player who chose its shed and its timing. The result depends on whether you anticipate rain and hang or shift away from it, and on whether you aim your clouds where the rival's hidden high coils are. A poor cloud hand limits your aggression. It never makes your coils fall, and it never adds points directly. A ruin does not destroy a coil. It costs you Market income and a tempo, and it reveals the coil's value. The game also scores four Markets spread over 56 decisions. For these reasons we expect skill to compound and expect no single reveal to decide the game.

## Why it is strategically deep
- **Exposure against income.** A coil hung in round 1 can score at all four Markets, up to 4 times its value. Each round it hangs, it is also exposed to clouds the opponent has seeded. Hanging everything at once is greedy and gets punished. Hanging late is safe but forfeits Markets.
- **Rain hits everyone.** A cloud ruins your own coils in that shed too. A good target is a shed where the rival's hidden value is higher than yours. That makes it worth using low coils as bait beside high ones, or as cheap blockers that fill the 3-coil capacity.
- **Lag and tempo.** A seeded cloud falls only after the whole Sky ahead of it. A long Sky gives the victim time to Shift away. A short Sky gives a fast strike, but only once earlier clouds have drained the Sky. Seeding, Peeking, Hanging and Shifting all compete for the single action each round.
- **Inference both ways.** Each opponent action carries information:
  - the timing of their Seeds;
  - their hanging pattern (they avoid sheds they know will be hit);
  - their Peeks (which position worried them);
  - their Shifts (whether they are dodging something real or are bluffed by a Clear).

  Seeding a Clear is a credible feint: it can make the rival waste actions. In the same way, the rival's caution shows where their own seeds are not.
- **Several viable plans.** Three styles are all reasonable, and many positions have several good moves:
  - an aggressive seeder who keeps the Sky short and punishes;
  - a turtle who hangs into sheds proven safe by counting;
  - an information player who Peeks and then dodges precisely.

  The order in which you do things also matters: hang now or after this Rain, seed now or keep the card for a later strike.
- **No dominant strategy.**
  - Always seeding wastes Markets.
  - Always hanging walks into known rain.
  - Never shifting lets a remembered threat land.
  - Pure Clear-feinting surrenders pressure.

## What a player must remember
The visible position shows only face-down coils, the Sky length and the totals. None of the following can be recovered from it:
1. **Your own seeds.** For each one, you need its shed and its current Sky position, which moves forward each round. If you forget them, you rain on yourself or wrongly fear rain. This is probably the largest single loss: we expect a seeder with amnesia to lose most games against an equal player who remembers.
2. **Your peeks and opening glimpses.** You must update their positions as the Sky drains.
3. **The opponent's seed timing.** If you remember that "their seed is now at position 2", you know exactly when an unknown threat lands. Combine it with the moment they seeded and with the sheds they were then avoiding to guess the shed.
4. **Fallen-cloud counts per shed.** There are 5 clouds of each shed. Once your hand, your known Sky cards and the fallen cards account for all five, that shed is permanently safe for you. The gutter is face-down, so this exists only in memory.
5. **Revealed coil values and where they went.** A ruined coil returns to its owner's hand. If you remember that their 6 went back to hand in round 9, then their next Hang is likely the 6. Tracking this tells you which face-down coil is worth raining on.
6. **The opponent's Market totals and their Hang and Shift history.** Each total constrains the set of coils they had hanging; for example, a total of 15 from 3 coils means {4,5,6}. Following which face-down coil moved where locates their high coils.
7. **Their Peek positions.** These show which Sky slots they know, and therefore which rain they will dodge.

**Expected effect of forgetting.**
- Forgetting items 1–2: we expect a heavy loss.
- Forgetting items 3–6: we expect the player to target and dodge blindly, roughly at random. We expect a clear but smaller loss, around a 65–75% win rate for the player who remembers.

## Closest existing game and how this differs
The closest game is **Colt Express**. Players add action cards, some face-down, to a shared programming queue that later resolves in order.

How this game differs:
- The Sky is a **persistent conveyor**. It drains one card per round for the whole game, never resets each round, and has a variable lag that players control.
- All cards have **identical, unowned backs**, so remembering who seeded what is up to the players.
- Queued cards are not each player's own movements. They are **area hazards that hit both players**. They are aimed at **hidden-value placements** that are scored by periodic exposure.
- In Colt Express the queue is fully revealed each round. Here each card is shown once and then gutters face-down, and there are private peeks.

It is not a Concentration-style matching game: nothing is ever matched or collected. Memory serves only timing and targeting. It is not area majority: sheds are never claimed or compared. Rain is binary and scoring is income from survival.

## Determinization sampler
For player *i*:

1. **Clouds.**
   - Known cards: player *i*'s hand, the gutter (every gutter card was revealed when it fell, so the gutter is exactly the fallen sequence) and every Sky slot *i* has knowledge of. Those are *i*'s own seeds and peeked or glimpsed cards, each tracked forward as the Sky drains.
   - Unknown pool *U*: the full 30-card multiset minus the known cards.
   - Shuffle *U*. Deal it into the opponent's hand (known size), the unknown Sky slots and the deck (known size).
   - No other constraint applies: any card could have been seeded from the opponent's hand. The sizes always match, so this step never rejects.
2. **Opponent coils.** Replay the opponent's action history with a randomized depth-first search over coil identities.
   - Each Hang picks a coil currently in their hand.
   - Each Shift picks one of their coils in the origin shed.
   - Each Rain ruin must reveal exactly the values shown, and those coils return to their hand.
   - Each Market total must equal the sum of their hanging coils.
   - With only 6 coils and at most 56 events, the search is tiny. Exhaustive enumeration with uniform choice among complete histories is practical. Simple random DFS with restart on contradiction also works.

   The final state of the search gives the values of their hanging coils and the coils in their hand.

## Size estimate
- **Decisions:** exactly 56 (28 rounds × 2 players). There are no chance decisions after setup except draws.
- **Branching factor:** typically 8–25.
  - Hang: up to 6 coils × 5 sheds, fewer once coils are out or sheds are full.
  - Shift: at most 12.
  - Seed: at most 3 distinct cards.
  - Peek: at most 10.
  - Pass: 1.
- **Distinct action ids: 59.**
  - Hang: 30 ids (6 coils × 5 sheds).
  - Shift: 12 ids (6 coils × 2 directions).
  - Seed: 6 ids (A–E, Clear).
  - Peek: 10 ids (k = 1..10).
  - Pass: 1 id.
- **State:** 5 sheds of at most 3 coils, a Sky of at most about 20 cards, small hands, and 4 scores. This is easy for Monte-Carlo search.

## Mechanics tags
memory-dependent information, shared hidden queue, delayed effects, hidden-value placement, periodic income scoring, deduction from opponent actions, card counting, bluffing via decoys, tempo, area hazard
