# Backstairs Tattle

## Pitch (2 sentences)
Over a long country-house weekend, 24 guests drift among twelve rooms, pulled toward wherever the two rival footmen stand. Each footman slips face-down tattles ("Voss was here", "Kemp never was", "Hart and Sage together") into their current room. Every round the Dowager opens one tattled room at a random old moment under a freshly drawn condition, and the rivals nudge the time window before each slip is judged against the whole timeline.

## Components
- **Rooms (3×4 grid, orthogonal adjacency):** Library, Gallery, Study, Chapel / Drawing, Hall, Billiards, Gunroom / Morning, Dining, Conservatory, Terrace.
- **24 guests in four parties, identified by initial letter:**
  - Army (A–F): Ames, Birch, Colt, Drake, Esk, Frost
  - Bench (G–L): Gale, Hart, Ince, Jude, Kemp, Lowe
  - Clergy (M–R): Mead, Nye, Oakes, Peel, Quill, Rook
  - Drama (S–Y): Sage, Tate, Ure, Voss, Wynn, York
- **Footmen:** one per player.
- **Tattle deck:** 48 guest cards, two per guest.
- **Claim tokens:** Present and Absent.
- **Score track.**

## Rules
**Setup.** Chance places each guest in a uniformly random room. Both footmen start in the Hall. Shuffle the deck and deal 4 cards to each player as a private hand. Scores start at 0. Turns are numbered T1, T2, … and every round has two turns. P1 takes the first turn in odd rounds and P2 in even rounds. The game lasts N rounds (see load).

**Turn.** The active player does exactly one of the following:
- **Walk:** move your footman 1 or 2 orthogonal steps to a different room.
- **Slip:** place face-down in your footman's current room one of:
  - one hand card with a face-down claim token, Present or Absent; or
  - two hand cards as a Pair.

  You may have at most 3 of your own slips in one room. After slipping, draw one card per card slipped (none if the deck is empty).

**Drift.** After every turn, repeat 10 times: chance draws a guest (uniform over 24), then a destination from 16 equally likely outcomes. The outcomes are each of the 12 rooms, "P1's footman" (2 outcomes) and "P2's footman" (2 outcomes). The guest moves to the drawn room, or to that footman's current room. The guest positions after the drift are that turn's **snapshot**.

**Inquiry.** After each round in which at least one slip is on the board:
1. Chance draws:
   - a room R, uniform among rooms holding slips;
   - an era, Archive or Recent, 1:1;
   - an anchor turn a, uniform over all turns so far (Archive) or over the last 16 turns (Recent);
   - a condition from 16 equally likely outcomes:
     - "while a guest of party X, other than the slip's named guests, was also in R" (4 outcomes);
     - "while no such party-X guest was in R" (4);
     - "while R held 4+ guests" (1);
     - "while R held at most 2 guests" (1);
     - "while P1's footman was in R", "while P2's footman was in R", "while no footman was in R" (1 each);
     - "at any time" (3).
2. The window is turns a−2 … a+2. The player who took the round's second turn shifts it first, then the round's first player: each chooses −4, −2, 0, +2 or +4 turns. A window that would leave T1…now is slid back inside.
3. Every slip in R is revealed. For each slip, a turn *qualifies* if it lies in the window and its snapshot meets the condition.
   - **Present** is true if its guest was in R in some qualifying snapshot: +2 if true, else −1.
   - **Absent** is true if its guest was in R in no qualifying snapshot: +1 if true, else −2.
   - **Pair** is true if both guests were in R together in some qualifying snapshot: +4 if true, else −1.

   All revealed cards are shuffled back into the deck.

**End.** The game ends after the last round's inquiry. Unresolved slips score nothing. The higher score wins. Ties go to the player with fewer false slips; if still tied, the game is a draw.

**Observations.** Every walk, slip (owner, room, size), drift move, inquiry draw, shift and reveal is a public log line. The exceptions are that your draws are shown only to you (the opponent sees "P2 draws 1"), and slip contents stay hidden until revealed.

**Current position shows:** every guest's current room, both footmen, face-down slips per room (owner and size, 1 or 2 cards), your hand and your own slips' contents, scores, turn number and deck size.

**Example lines:**
- "T141 drift: Voss→Study, Ames→Hall, Kemp→P2 footman (Gallery), …"
- "R71 inquiry: Study, Archive anchor T37, window T35–T39, while a Clergy guest also present."
- "R71 P1 slip Voss Present: TRUE at T38 (with Nye), +2."

## Load parameter

| load | rounds | turns | decisions (1 per turn + 2 shifts per round) |
|---|---|---|---|
| 0 | 28 | 56 | 112 |
| 1 | 124 | 248 | 496 |
| 2 | 248 | 496 | 992 |
| 3 | 496 | 992 | 1,984 |

Archive anchors range over the whole history, so the amount that must be remembered grows linearly with load, not just the length of the log.

**Tokens per round, real-tokenizer estimates.** About 5 tokens per guest→room move.
- Chance lines:
  - 2 drift lines × 50 tokens.
  - Private draws: about 8 tokens per round.
  - Inquiry draw line: about 30 tokens.
  - Chance total: 138 tokens.
- Action and consequence lines:
  - 2 walk/slip lines × 22 tokens. Walk lines list who is in the room left and the room entered.
  - 2 shift lines × 22 tokens. Each states the resulting window and the turns meeting the condition.
  - Reveal lines: about 2.5 × 20 tokens.
  - Action total: 138 tokens.
- Round total: about 276 tokens, of which chance is **≈50%**.

**History at the last decision:**
- Load 0: 28 × 276 ≈ 7.7k tokens.
- Load 1: ≈34k tokens.
- Load 2: ≈68k tokens.
- Load 3: ≈137k tokens.

At load 1 this is about 68 tokens per decision.

## Hidden information and chance
- **Each player's hidden information:** their hand and the contents of their face-down slips. Single slips also hide their claim type. Contents are revealed only when an inquiry hits the room.
- **Chance decides:**
  - drift, which is public and fully logged;
  - card draws, which are private;
  - inquiry room, era, anchor and condition.
- **What chance decides in practice:** the world both players see and which claims each player can make. About 110 slips are judged per load-1 game (about 28 at load 0), so anchor luck averages out. A player whose slips carry higher expected value (EV) and who wins the shift duels wins most games.

## Why it is strategically deep
- **Tempo.** A turn is either a walk or a slip. Slipping fixes your footman, and your footman is what attracts guests (3/16 of destinations, against 1/16 for an ordinary room).
- **Steering versus record.** Recent-era anchors reward pulling guests into your slip rooms now. Archive anchors reward picking rooms whose *past* suits your hand.
- **Three claim shapes with different risk.**
  - Present pays in crowded rooms.
  - Absent pays in quiet, footman-free rooms.
  - Pairs pay only for couples with real shared history.
- **Shift duel.** The window may hold only 5 of its 13 reachable turns. Your own slips and the opponent's unseen slips usually want different stretches. The second shifter has the last word.
- **Contesting rooms.**
  - Slipping into the opponent's room means every inquiry there resolves both players' slips under contested shifts.
  - Walking your footman in changes the footman conditions and recent crowding.
  - Concentrating slips makes a room likely to be drawn; spreading them leaves slips unresolved at the end.
- **Reading the opponent.**
  - Slip sizes (single or pair) are visible.
  - Footman position tells you which room the opponent can slip in.
  - Card availability limits what they can hold.

## What a player must remember
- **Facts that matter later:**
  - Every snapshot: which guests shared which room at which turn.
  - Party mixes and crowding per room per turn.
  - Footman positions per turn.
- **Timing.** A co-presence at T20 (about 2.8k tokens into a load-1 log) decides an Archive inquiry at R120, about 31k tokens later. Half of all inquiries use Archive anchors, spread uniformly over the past.
- **Decisions memory informs:**
  1. **Slip choice:** which card or pair, which claim, whether to slip now.
  2. **Walk destination:** which reachable room's history fits the hand.
  3. **Shift choice:** which 5-turn stretch makes your own claims true and the opponent's likely claims false.
- **No re-observation.** A past snapshot is never shown again. Reveal lines only confirm one fact per true slip.
- **Not in the position:** past positions, drift history, footman history, past inquiries and verdicts, and when each face-down slip was placed.

## Questions drawn at use time
Each inquiry is a query drawn from a combinatorial space: room × anchor × condition × two shifts, applied to claims the players chose long after the facts happened.

At the last load-1 inquiry the space is:
- 12 rooms × 248 anchors × 16 conditions × 9 net shifts ≈ 4.3×10⁵ windows-with-condition;
- × 324 possible claims (48 singles + 276 pairs);
- ≈ 1.4×10⁸ propositions.

Each proposition depends jointly on 5 to 13 snapshots: the named guest(s), the other guests' parties, the room's crowd size and the footman trajectories.

The meaning of an old snapshot is set later, by which cards get slipped where, by the drawn anchor and condition, and by the shifts. A per-entry verdict table would be astronomically large. The only compact sufficient statistic is the raw timeline itself.

## Non-derivable record and the 1,000-token note
**Counting at load 1.**
- Drift entropy per turn:
  - 10 moves × (4.58 bits for the guest + about 3.4 bits for the room) ≈ 80 bits.
  - Minus guests drawn twice in one batch (C(10,2)/24 ≈ 1.9 overwritten moves) and moves that leave a guest where it was: about 62 bits per turn.
- Drift over the game: 248 turns × 62 ≈ 15.4 kbit.
- Footman trajectories: about 124 walks × 3.2 bits ≈ 0.4 kbit.
- Excluded:
  - card information, which resets because revealed cards are reshuffled;
  - the current position;
  - anything derivable from the rules.

| load | non-derivable record |
|---|---|
| 0 | ≈3.6 kbit |
| 1 | **≈15.8 kbit** |
| 2 | ≈31.6 kbit |
| 3 | ≈63 kbit |

All of it stays relevant to the end, because Archive anchors are uniform over the past and future slips may land in any room. It is a history, not a current-state table: updating it line by line means appending about 62 bits every turn.

**The best 1,000-token note** holds roughly 6–8 kbit. A sensible allocation:
- the last ~20 turns exactly (~1.2 kbit), to cover Recent anchors;
- guest×room presence counts (~1.4 kbit);
- counts for the most frequent pairs per room (~3 kbit);
- a coarse footman history.

What it drops, and what that costs:
- **Shifts on Archive anchors** (about half of all inquiries): the note player shifts blind.
- **Condition-specific truth** (party, crowding, footman conditions are joint per-turn facts): slip EV is misjudged.
- **Pair timing:** long runs versus scattered meetings hit a 5-turn window very differently.

My estimate is that full memory scores 0.62–0.68 against the best note. This is borderline and must be measured.

**Other forgetful players:**
- The last-8k-token player (about 29 rounds of 124) is blind on about 76% of Archive inquiries.
- The present-only player is blind on all Archive inquiries, and only roughly right on Recent ones.

## Memory value under a uniform opponent model
Almost all memory value rests on hard facts: public drift (chance) and public walks. The opponent's hidden cards are sampled uniformly from the unseen cards. No soft inference from the opponent's choices is needed.

## Reference player and the value of information
- **Nothing is bought.** All information is a free public by-product of drift.
- **What search evaluates:**
  - Slips are valued by rollouts that sample future inquiries against the known (or sampled) timeline.
  - Shifts are scored exactly over samples of the opponent's cards.
  - Walks are valued through attraction and slip access.
- **Concealment and signalling:** about 5% of the skill, mostly hiding the claim type.
- **Caveat:** slips resolve many rounds after they are placed, so plain random rollouts are noisy. Use guided rollouts (slip EV from the snapshot history) and 1–2k simulations. A better reference player is not required.

## Creativity: competing plans and the strategy book
**Plans:**
- **Magnet:** park in a busy room and stream Present slips.
- **Archivist:** walk to quiet, footman-free rooms whose history supports Absent slips.
- **Matchmaker:** hold pairs with shared history and wait for the right room.
- **Raider:** slip into the opponent's room and win the shift duels.

**Open positions (two moves about equally good):**
- Slip a modest Present here, or take a 2-step walk to a room where a held pair met across T40–T55.
- Shift −2 (keeps your Absent true) or +2 (sinks the opponent's probable pair).

**Book principles, each with a situation where it is wrong:**
1. *"Slip where you stand; walk only if nothing here has positive EV."* Wrong when a walk reaches a room that the opponent's footman is about to reach, and where your pair has a long joint history.
2. *"Absent slips belong in footman-free rooms."* Wrong once the opponent parks there: recent crowding rises and "P2's footman present" conditions turn against you.
3. *"Shift toward your slips' densest true stretch."* Wrong when that stretch was crowded and the opponent has two pair-sized slips in the room.
4. *"Stop slipping in the last 5 rounds."* Wrong when only one or two rooms hold slips, so a late slip is almost certain to be judged.
5. *"Slip a pair only if they met in the room three or more separate times."* Wrong when your footman is parked there and Recent anchors are likely (short game or late rounds).

## Learning: skill curve and records
**What first-time players get wrong:**
- slipping Present in random rooms;
- ignoring the condition's effect;
- blind shifts;
- walking too little;
- slipping pairs without shared history;
- leaving slips unresolved at the end.

Together these cost roughly 10–20 points per load-0 game.

**Lessons from 3–10 games that transfer across deals:**
- window-hit arithmetic;
- attraction rates;
- tempo between walking and slipping;
- which claim suits which room type;
- endgame cutoffs;
- shift-order value.

**Records:**
- A load-0 record is about 7.7k tokens. A compact form (positions coded per turn) is about 4.5k.
- Verdict lines expose exactly which claims paid off.

**Fixed opponent habits a scripted opponent could have:**
1. **Always shifts +4 when shifting first.** Shows in shift lines. The exploit is to counter-shift with certainty and pick slips whose support lies earlier. Worth about 0.5 points per inquiry.
2. **Always slips Present on the guest who most recently arrived at its footman's room.** Shows in verdict lines. The exploit is to identify its hidden slip from the drift lines and shift to sink it. Worth about 1 point per contested inquiry.

## Tracks served
- **Memory 4/5:** 15.8 kbit of relevant, non-derivable timeline at load 1, questioned through combinatorial joint conditions. The compression margin against a smart note is moderate.
- **Creativity 4/5:** four plans, with walk-versus-slip and shift choices that are often near-equal.
- **Learning 4/5:** clear transferable arithmetic and visible habits. Load-0 chance variance is a concern.

## Seat balance
- The starting player alternates every round, and the round count is even at every load.
- The round's first player shifts last, which offsets the second player's later view of the board.
- Footmen start together in the Hall.
- Komi is 0, to be adjusted by self-play if the first player's win rate falls outside 45–55%.
- Draws need equal scores *and* equal false-slip counts, so they are rare.

## Why simple play loses
- **First-legal:** always walks, so it scores 0.
- **Random:** its slips have negative EV.
- **Greedy with a correct posterior:** slips whenever any slip has positive EV, because a walk earns nothing immediately. As a result it:
  - never relocates;
  - takes Present slips in its own decaying room;
  - ignores dilution (slips left unjudged at the end);
  - takes single-move shifts that ignore how they shape the opponent's later plans.

  Expected to score ≤35% against strong search; this needs verifying.

## Closest existing games and how this differs
- **Mr. Jack** (neutral characters moved by both players): there is no identity hunt here. Players write claims about the past that are audited later.
- **Clue:** no suggest/refute loop and no single hidden solution.
- **Crossways Almanac:** there, chance omens are drawn first and players pledge on them. Here players author hidden claims first, and the room, anchor and condition are drawn later, with a shift duel.
- **Belated Salon:** there, critics judge a player-built hanging. Here, true/false presence claims are judged against a chance-driven neutral timeline.
- **Lampblack Bond:** there, players are audited on their own crates.
- **Vizard Ball:** there, moves are attributed to masked players.

## Determinization sampler
**Full-history view.**
- The timeline is known exactly.
- Sample the opponent's hidden cards (hand size plus slip cards, both public counts) uniformly without replacement from the 48 cards minus your own hand and slips.
- Single claim types are 50/50. The rest of the deck is shuffled.
- Cost: about 50 µs.

**Subset view.** This covers the present-only player, the last-8k-token player, and a note reduced to explicit pins.
- Footmen: sample forgotten trajectories backward, uniform among rooms within 2 steps, walking on half of the turns.
- Guests: treat each guest independently as a hidden Markov model over 12 rooms. Per turn, a guest moves with probability ≈0.35, to a destination weighted by footman attraction.
- Evidence:
  - remembered drift lines, which give exact moves and "stayed" facts;
  - walk and reveal lines, which pin positions;
  - the current position.
- Run forward filtering, then backward sampling.
- This is exact except for the small coupling that exactly 10 moves happen per turn.
- Cost: 24 × 248 × 144 operations, about 4 ms in numpy per sample.
- A free-text note is conditioned only through the explicit facts it contains.

## Size estimate
- **Decisions per game:** 112 / 496 / 992 / 1,984 at loads 0–3.
- **Branching:**
  - turn decision: ≤9 walks + ≤14 slips (8 single, 6 pair), average about 17;
  - shift decision: ≤5.
- **Action ids:** 31 in total (12 walk targets, 8 single slips by hand slot × claim, 6 pair slips by hand-slot pair, 5 shifts).
- **Chance nodes:** drift guest (24 outcomes), drift destination (16), draw (≤24), inquiry room (≤12), era (2), anchor digits (≤30), condition (16).
- **Events per decision:** about 3 log lines.
- **Playout cost:** about 15 ms at load 1 and about 3 ms at load 0, with the snapshot history stored as a byte array.

## Risks
1. **Note compression:** a presence-count note may recover enough of the slip EV that full memory beats the note by less than 0.60.
2. **Luck:** anchor and condition luck at load 0 may blunt the skill gradient.
3. **Obvious moves:** walk-versus-slip may too often be obvious, in which case the open-position share falls below 20%.

## Mechanics tags
neutral-actor timeline; attraction steering; hidden claims with audits; window shift duel; use-time conditional queries; hand management.
