# Tradewind Signal Book

## Pitch (2 sentences)
Two merchant houses act only by hoisting a flag card from hand: its suit picks the verb, its port picks the target, and its number sets the strength. Meanwhile each house secretly stows cargo into port stacks that the rival boards newest-first, and every round Customs names one arbitrary old turn whose flag is hunted down in the holds and then flown again as a free "echo", so the whole signal book stays live.

## Components
- **144 unique flag cards**, each a suit × port × value combination.
  - Suits: Red (Board), Blue (Ship), Gold (Bond), Black (Sound).
  - Ports: Aden, Bahia, Cebu, Dakar, Elmina, Fogo.
  - Values: 1–6.
  - Cards are written "Red-5 Cebu".
- **Per player:**
  - a hand rack with hoist pegs;
  - a hold, which is a row of face-down slots, each tagged with the turn on which it was stowed.
- **Shared:** a wind die (6 ports), a writ board, spotted / sounded / bond markers, a score track and a face-down discard pile.

## Rules
**Setup.** Shuffle the deck. Deal 4 cards to each player, one at a time. Player B (second in round 1) starts with 1 point.

**Round k = 1…R.** Player A starts odd rounds; B starts even rounds.
1. **Wind:** roll the die; that port is the wind.
2. **Writs:** execute the writ posted in round k−2, if any. Then, from round 2 on, post a writ naming a uniformly random earlier turn of this round's starting player.
3. **Lookout:** in each hold, one uniformly random slot without a spotted or bond marker is spotted. Announce whether it is "high" (4–6) or "low" (1–3), and mark it.
4. **Turns:** each player takes one turn, starter first.

**Turn.**
1. Draw one card (private). If the deck is empty, shuffle the discard pile to form a new deck.
2. Choose a card X to hoist and a card Y to stow (Y may be X).
   - X must carry fewer than 3 pegs and must not be the card you hoisted on your previous turn.
   - Show X and add a peg to it. Pegs clear when a card leaves your hand.
   - If no card is legal, **Strike**: show X and discard it; there is no action, and Y≠X.
3. Act according to X's suit, using its port P and value v:
   - **Red – Board.** Reveal the opponent's port-P slots, newest first.
     - While the revealed card's value is below your remaining strength (starting at v), capture it: score its value, discard it, subtract its value from your strength, and continue.
     - The first card that is not below the remaining strength repels: it returns face-down and boarding stops.
     - If you captured nothing, discard X and the opponent scores 1.
   - **Blue – Ship.** Name a depth d (1–12). Your d-th newest port-P slot, if it exists, is shown and discarded. You score its value if it is bonded or if P is the wind; otherwise you score min(value, v).
   - **Gold – Bond.** Name a depth d. Your d-th newest port-P slot is shown, returned face-down, and sealed.
   - **Black – Sound.** Privately look at the opponent's newest port-P slot that you have not yet sounded, and mark it.
4. Stow Y face-down as your newest slot, tag it with the turn number, and announce its port. Skip this if Y was discarded. If your hold now exceeds L slots, jettison your oldest slot: show it and discard it, with no score.
5. Draw back up to 4 cards (private).

**Executing a writ on turn r.** If turn r was a Strike, nothing happens. Otherwise, let C be the card hoisted on that turn.
- (a) **Seizure:** if C lies in an unbonded hold slot, show it and discard it; that hold's owner loses C's value. If C is in a hand, its holder shows it.
- (b) **Echo:** the player who hoisted C performs C's action once more. No card is shown, pegged or lost. The strength is C's value v if the wind of turn r's round was C's port; otherwise it is ⌈v/2⌉. Echo boards skip bonded slots.

**Observation.** All shown cards, announcements and results are public. Draws and sound results are private. Nobody may look at a face-down slot, including their own.

**End.** The game ends after round R; pending writs lapse. Cargo left in holds scores nothing. The higher score wins; equal scores are a draw.

## Load parameter

| load | R | L | turns | decisions | history tokens |
|---|---|---|---|---|---|
| 0 | 36 | 16 | 72 | ≈120 | ≈8k |
| 1 | 150 | 40 | 300 | ≈505 | ≈30k |
| 2 | 300 | 56 | 600 | ≈1,005 | ≈58k |
| 3 | 600 | 64 | 1,200 | ≈2,010 | ≈115k |

**What grows with load.** Writs draw uniformly over all earlier turns, so the live signal book grows with R. A larger L keeps more slots, and older slots, in play. The core rules never change.

**Decisions per turn.**
- 1 combined (hoist, stow) choice.
- About 0.45 depth choices (Ship or Bond turns).
- Per round, about 0.45 echo depth choices.
- Total: 3.35 decisions per round.

**Log tokens per turn.**

| Line | Example | Tokens |
|---|---|---|
| Draw | "Turn 74 (A): draws." | 8 |
| Private draw | "You drew Gold-5 Cebu." | 8 on own turns, so 4 on average |
| Hoist | "A hoists Red-5 Cebu." | 9 |
| Action result | "A boards B's Cebu slots: slot 61 Gold-2 taken; slot 47 Blue-1 taken; slot 33 Black-6 repels." | about 20 on average |
| Stow | "A stows slot 74, port Aden." | 9 |
| **Total** | | **≈50** |

**Log tokens per round.**

| Item | Tokens |
|---|---|
| Two turns | 100 |
| Wind line | 10 |
| Two lookouts | 20 |
| Writ: posting + execution + echo | 8 + 25 + 25 = 58 |
| **Total** | **≈188**, i.e. ≈56 per decision |

**Totals.**
- **Load 1:** 150 × 188 = 28.2k, plus ≈1.7k of rules and position, ≈ 30k tokens. 150 × 3.35 ≈ 505 decisions.
- **Loads 2 and 3:** the same arithmetic.
- If measured tokens fall short of 32k, raise R by ≤7%.

## Hidden information and chance
**Hidden information:**
- each hand (4–5 cards);
- every face-down slot, including the owner's own slots, since there is no peeking;
- the deck order.

**Chance nodes, all explicit:**
- deal or draw, as three stages: suit (≤4) → port (≤6) → value (≤6), weighted by the remaining composition;
- wind (6);
- lookout slot (age block, then slot, each ≤8);
- writ turn (tens, then units; at load 3, hundreds first).

**What chance decides.** Chance mostly decides what is known: which slot is spotted, and which old turn a writ names. Writs alternate between the players by round, so each player receives exactly the same number of writs. Wind affects shipping and echo strength, but players can time around it.

## Why it is strategically deep
**Each hoist bundles four consequences.**
- The action it allows.
- A public reveal of a hand card.
- An echo deposit: the turn may later be re-flown, at full strength only if you hoisted the card in its own port's wind.
- Seizure exposure, if that card is ever stowed unbonded.

Hoisting Red-6 Cebu now buys a strong board. It also tells B to put a high Cebu blocker on top of that stack, and it banks a future echo.

**Stowing is stack-building.**
- Because boards cascade newest-first, a high card stowed on top shields the weaker cargo beneath it.
- The port announcement tells the rival which stack grew.
- Stowing an unhoisted card is safe from Customs but wastes a flag.
- Stowing a hoisted card frees hand space but risks seizure.

**Pegs force rotation.** Each card can be hoisted at most 3 times per stint, and never twice in a row. Hands therefore churn, so a fixed "known" hand cannot be milked.

**Viable plans:**
- *Raider:* hoard Reds and read the rival's port stacks.
- *Trader:* hold Blues for wind ports, and bond big cargo to ship it off-wind.
- *Echo banker:* hoist high cards in their own wind.
- *Clean hold:* stow only unhoisted cards.

**Reading the opponent through hard constraints:**
- Which cards are known in their hand.
- Which ports they stacked, and when.
- Which slots were spotted high or low, or repelled.
- Whose echo is coming in two rounds.

## What a player must remember

| Fact | Appears | Used | Cost of forgetting |
|---|---|---|---|
| **Signal book:** card hoisted each turn, plus that round's wind | Once, at the hoist | When a writ names the turn: on average about R/2 rounds later, up to the whole game (≈10–28k tokens at load 1), plus a 2-round preparation window | A strength-6 echo board clears 2–3 slots (≈6–9 pts) that could have been shipped or shielded; an unshipped seizure costs v; own echoes are wasted |
| **Own stow history:** card, port and order per stack | Your private draw line plus the stow line | Every Ship/Bond depth choice, every blocker decision, every seizure check; slots live up to L rounds (≈7.5k tokens), some longer | Shipping the wrong depth (capped or empty), losing seized cards |
| **Opponent stow ports and times** | Stow line | Every board decision on that stack | Boarding into repellers loses the Red and gives 1 point |
| **Lookout bands** | Once per slot | Boards, while the slot lives | Mis-estimated stacks |
| **Repels, bonds, sounds, jettisons** | Once | Board strength choice, card counting | Mis-estimated stacks |
| **Opponent hoists before a stow** | At the hoist | Defines which cards could be in which slot: a card hoisted at turn t is in hand, or in a slot stowed after its last hoist | Lost posterior over slots |

**What the position does not show:**
- slot contents (including your own);
- slot ports;
- lookout results;
- which slots repelled or were revealed;
- any past hoist;
- past winds;
- the card behind a pending writ;
- discard contents;
- your own past draws and sound results.

It shows only scores, round, wind, your hand with pegs, slot tags and markers, pending writ turn numbers, and deck and discard sizes.

**How often things can be re-observed:**
- Slot band: at most once (spotting).
- Slot exact value: only on bond, repel, sound, or removal.
- A book entry: only if a writ names that turn, and then only after the 2-round preparation window has passed.

## Late-reference mechanism
**One writ per round.**
- Each writ names a uniformly random earlier turn of the round's starting player.
- When posted, it gives only the turn number.
- The card involved is named only on execution, two rounds later.

**What preparing for a writ requires:**
- the raw old hoist line: which card, at what strength, in what wind;
- where that card went afterwards, for seizure;
- what the echo will hit now.

**Why relevance is unknowable at logging time.** Any turn can be named, at any later time, by an independent uniform draw. Whether an old weak-looking hoist matters depends on:
- the current stacks it will echo into;
- whether its card later drifted into a hold.

## Sufficient statistic and the 1,000-token note
**Minimal decision-sufficient summary at load 1:**

| Component | Tokens |
|---|---|
| Signal book: 300 entries × (turn, verb, port, echo strength, card id) | ≈1,300 |
| Own hold: ≤40 slots × card | ≈160 |
| Opponent slots: port, band, revealed values, pending hoisted cards with windows | ≈300 |
| What the opponent knows of mine | ≈50 |
| Deck epochs | ≈100 |
| **Total** | **≈1.9k** |

At load 2 it is ≈3.8k; at load 3, ≈7.5k.

**Honest verdict: this is below the 3,000-token target at load 1.**
- The dominant part, the book, is an append-only, per-turn log, not a current-state table: it grows with turns, not with state.
- The rest is a compact current-state table.

**Best 1,000-token note.** It keeps:
- own hold;
- opponent stacks;
- exposure;
- about 120 of the 300 book entries, preferring wind-matched, high-value and possibly-in-hold cards.

**What it drops and what that costs.** It drops about 60% of book entries, mostly echoes of strength ≤3. Those still matter:
- An echo of strength 3 captures one low slot or bonds a slot.
- Dropped opponent hoists also lose slot-window constraints.

I estimate the note player scores about 38–42% against full memory, but this is uncertain.

**A printed "memory aids" table** (own hold plus opponent stacks) would capture about half of the decision value. Without the book, it loses clearly; with the book, it is essentially the whole statistic.

## Memory value under a uniform opponent model
All memory value comes from hard constraints:
- shown hoists (a card is in hand at t, so it cannot be in slots stowed before its last hoist);
- stow-port announcements;
- spotted bands;
- repels, bonds, sounds and jettisons;
- writ executions;
- your own private draws and stows.

Under a uniform opponent policy, every assignment consistent with these constraints is equally likely. So remembering them shifts the sampled worlds directly; no "why that card?" reasoning is needed.

The largest memory items, your own hold and the signal book, are not even about the opponent's hidden information.

## Forced reveal: what the choice does
**The hoist is the action.**
- Suit sets the verb, port sets the target stack or market, value sets the strength.
- It is a truthful full reveal on every turn (100% of turns).
- It also creates a book entry: future echo potential for you, and future seizure exposure for that card.
- The stow port is a second forced reveal, of one attribute of a card you choose, and it fixes that card's position in a boarded stack.

**Why a harmless reveal is often unavailable.**
- Already-known cards may be pegged out, or may be the card you hoisted last turn.
- A known Red aimed at a stack topped by a known repeller loses the Red and gifts a point.
- A known Blue off-wind ships at a cap.
- A Gold forces you to expose your best cargo.
- When the only useful card is unknown, showing it costs concealment; showing a known one costs tempo.

**What a reveal tells the opponent.**
- By hard constraint: this card is in your hand until stowed after its last hoist, its echo strength is fixed, and this stack just grew.
- By inference only: "they kept their Blue back, so they expect the Cebu wind".

## Reference player
IS-MCTS values most of the reveal choice:
- immediate action effects;
- cascades;
- echo deposits and seizure risk, since future writs are explicit chance;
- stack building.

**What it under-values.** Concealment: in determinized worlds the simulated opponent effectively knows everything, so hiding a Red has no modelled value. I estimate 15–20% of the skill is concealment or signalling, chiefly delaying hoists of key cards and stowing unhoisted cards.

**Small exact version ("Signal Book Mini").**
- 2 ports, Red/Blue only, values 1–3 (12 cards).
- Hand 2, 6 rounds.
- Writs from round 3, executing after 1 round.
- No lookout, Sound or Bond.
- About 4×10⁵ information sets; solvable with external-sampling MCCFR.

**Memory filters.** They run with search unchanged, because the sampler accepts any subset of the observations.

## Seat balance
**Sources of seat advantage:**
- Seeing the wind and acting first in a round, which lets you ship first or board before a blocker is stowed.
- Being the last mover, especially in the final round.

**Neutralisers:**
- The start player alternates every round, and R is even.
- Writs are bound to the round's starter, so writ counts are exactly equal.
- B receives 1 point of komi for moving second in round 1; tune this from self-play to land within 45–55%.
- Expected draws are about 3%.

## Why simple play loses
- **Greedy one-step play:**
  - ships immediately at capped values;
  - boards whenever a capture is possible (often into repellers);
  - hoists its strongest card (exposing it and wasting wind-matched echoes);
  - stows its weakest card on top, which gifts cascades.
- **Random play** repeatedly loses Reds, ships empty depths and leaves hoisted cards in holds for Customs.
- **First-legal play** always hoists and stows by hand index, so it never times the wind or builds stacks.

Deep search instead:
- waits for wind;
- shields stacks;
- banks wind-matched echoes;
- clears seizure-exposed cargo during writ windows.

## Closest existing games and how this differs
**Published games.**
- *Glory to Rome / Mottainai:* a card's suit picks a role, and cards double as materials and hidden vault.
  - Here the card returns to hand and is pegged.
  - Its port also fixes the target.
  - There is no following or leading of roles.
  - Cargo sits in boarded, port-sorted stacks.
  - Customs re-flies arbitrary past hoists.
- *Concordia / Race for the Galaxy:* actions come from cards, but nothing is hidden-and-shown, and there is no hold.

None of the forbidden families applies: no betting, no bluffing (reveals are truthful), no tricks or suit-following, no guessing of named cards.

**Benchmark games.**
- *Spurious Hands, Writ & Tithe:* also have late audits.
  - Those audit lots or crates via provenance or flows.
  - Here the core loop is reveal-to-act, and audits re-fly the raw action of a named turn.
- *Long Bore Post / Homing Season:* nothing returns after a delay. Jettison only trims the hold.
- *Tell Season:* no layer-claiming seals.
- *Floodbell, Hagmoss:* raids there come from guarding, footprints or caches, not port-indexed cascades driven by shown flags.

## Determinization sampler
**From player i's view.**
- Unseen cards are: 144 minus your own hand and slots, minus discards in the current deck epoch (all of which were shown), minus revealed opponent slots.
- Each unrevealed opponent slot s has a port P_s, a band (if spotted), and a time t_s.
- An opponent-hoisted card c is eligible for slot s only if t_s exceeds c's last hoist.
- Cards hoisted since their last possible stow are pinned to the opponent's hand.

**Sampling procedure.**
- Under the uniform policy, all consistent assignments are equiprobable.
- Ports never compete, so the problem factorises by port.
- Within a port: run a backward count DP over slots (≤12) with state = number of unplaced pending hoisted cards (≤4), then sample forwards. Unseen cards are drawn by value class respecting bands.
- A global check that no more than 4 pending known cards share the hand rejects whole samples rarely (estimated <5%).
- Deck order is sampled lazily on draw.
- Cost: about 6×12×5 DP steps plus identity draws, ≈1 ms in Python.

**From a subset of the history.**
- Missing stow lines widen a slot's port to "any port".
- Missing private draws turn your own slots into constrained unknowns, handled by the same DP.
- A forgotten hoist on turn r is sampled uniformly from cards consistent with the kept observations, after located cards are placed.

All chance is explicit and replayable.

## Size estimate
- **Decisions:** 120 / 505 / 1,005 / 2,010 at loads 0–3.
- **Branching:** (hoist, stow) pairs ≤25 (typically 12–20); depth 12; about 3 events per decision.
- **Action ids:** 25 pairs + 12 depths ≈ 37.
- **Random load-1 playout:** 300 turns × ≈40 µs ≈ 12 ms.

## Risks
1. **Note-compressibility at load 1.** The statistic (≈1.9k) is below 3k, and a priority-pruned book may keep enough. Levers if the 0.60 test fails:
   - flatten echo strengths so every entry matters equally;
   - or give cards separate cargo and flag numbers, which doubles the book's content.
2. **Echo luck.** Writ targets are random, and a single big echo can swing close games. Equal writ counts and the 2-round warning limit this; check the skill gap at 10 vs 1,000 simulations.
3. **Clean-hold degeneracy.** Stowing only unhoisted cards could make seizure irrelevant. Pegs and the hand size of 4 should force stowing hoisted cards; verify in self-play.

## Mechanics tags
reveal-to-act; hand-as-resource; hidden ordered holds; port-indexed cascading raids; forced attribute announcement; late-reference writs; echo of past actions; card counting; wind timing; constraint-window inference
