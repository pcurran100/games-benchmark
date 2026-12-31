# Bellpit Firing

## Pitch (2 sentences)
Two rival founders pour bells into shared kilns. Each kiln cools on a hidden, cyclic firing schedule that both players secretly re-order. Every bell is a hidden countdown whose expiry depends on when it was poured, its secret cure, and every tending of the schedule since then, so timing a strike well needs the whole history of the foundry.

## Components
- **K kilns**, each with **N pits** and a face-down **ring of P firing cards**: exactly P/2 *Banked* and P/2 *Fired*. Card *j* applies in every round *r* with *r mod P = j*.
- **Two private alloy decks.** Each deck holds *n* tiles with cures 3, 3+s, 3+2s, … The decks are identical in composition and the composition is public.
- Score track, round marker.

## Rules
**Setup.** Chance deals each kiln ring card by card, so each ring is a uniform arrangement with exactly half its cards Banked. Each player shuffles their deck and draws one **crucible tile**, which is private. Player 2 starts with 0.5 points.

**Rounds r = 1…R.** Player 1 starts odd rounds and Player 2 starts even rounds. Each player in turn takes exactly one action:

1. **Pour X** (X is an empty pit; you must hold a crucible tile). Your crucible tile goes face-down into X with accumulation 0. Draw a new crucible tile. If your deck is empty, first shuffle your slag into your deck (this is announced). If both are empty, you hold none.
2. **Strike X** (X is an occupied pit). The bell is *ready* if its accumulation is at least its cure.
   - Your own bell, ready: **lift** it and score its cure.
   - Your own bell, not ready: it **cracks** and scores 0.
   - Opponent's bell, ready: **capture** it and score its cure.
   - Opponent's bell, not ready: **dull**. You lose 2 points and the bell stays.
   - Lift, crack and capture each reveal the tile publicly. The tile then goes face-down to its owner's slag.
3. **Bank k / Fire k.** Privately look at kiln k's cards for rounds r and r+1. If they differ, place the Banked (or, for Fire, the Fired) card in round r's position. The change is permanent and recurs in every later cycle. Your opponent learns only that you tended kiln k.

**End of round.**
- Every bell in kiln k gains 2 accumulation if round r's card is Banked, and 1 if it is Fired.
- The apprentice then visits each kiln that has an occupied pit. Chance picks one occupied pit there uniformly.
  - If that bell is ready, the apprentice lifts it. Its owner scores ⌊cure/2⌋ and the tile is revealed and goes to slag.
  - Otherwise "dull" is announced.

**Observations.** Each event is one log line. Examples:
- "R40: P2 strikes C1 (P1's bell): capture, cure 21."
- "R40: apprentice taps A2 (P2's bell): dull."
- "R40: P1 tends kiln B."
- Private lines: "R40: you see kiln B cards R40–41: Fired, Banked; you Bank." and "R40: you draw cure 15."

Nobody ever sees accumulations or played firing cards.

**Position shown.**
- Round number.
- Each pit: empty, P1's or P2's.
- The cures of your own bells in pits, and your crucible tile.
- Deck and slag *sizes* for both players.
- Scores.

**Position NOT shown:**
- Pour rounds.
- Accumulations.
- Any firing card ever seen.
- Tend history (who, when, where).
- Strike, crack and tap results.
- Contents of either slag (which tiles were revealed).
- Reshuffle times.

**End.** The game ends after round R. Bells still in pits score nothing. The higher score wins. The half point rules out draws.

## Load parameter

| load | K kilns | N pits | P | deck n | step s | max cure | R rounds | decisions |
|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 3 | 8 | 12 | 2 | 25 | 60 | 120 |
| 1 | 4 | 3 | 10 | 16 | 2 | 33 | 250 | 500 |
| 2 | 5 | 3 | 12 | 20 | 3 | 60 | 470 | 940 |
| 3 | 6 | 2 | 14 | 24 | 3 | 72 | 840 | 1,680 |

Load scales four things, which together roughly double what must be remembered:
- more kilns (more independent hidden schedules);
- a longer ring (more hidden positions; cycles recur over longer spans);
- a bigger deck (longer reshuffle cycles, more tiles to count);
- longer cures (pour round used up to ~48 rounds later);
- plus more rounds on the same hidden rings.

**Arithmetic.**
- Each round produces 2 action lines, about 0.9 K apprentice lines, about 0.4 private draw lines and about 0.3 private tend lines.
- At load 1 that is about 7 lines. At ~17 tokens each, that is ~120 tokens per round, or ~60 tokens per decision.
- Load 0: 60 × ~100 ≈ 6k tokens.
- Load 1: 250 × 120 ≈ 30k tokens, plus ~2k for rules and position ≈ 32k.
- Load 2: ~8 lines ≈ 136 tokens per round; 470 × 136 ≈ 64k.
- Load 3: ~9 lines ≈ 153 tokens per round; 840 × 153 ≈ 128.5k.

Every line is a move, a reveal, a tap result, a draw or a tend view. All of them feed timing inference.

## Hidden information and chance
- **Hidden from both players:** the firing rings, and therefore every bell's accumulation.
- **Hidden from the opponent:**
  - your crucible tile;
  - the cures of your pending bells;
  - your draws;
  - what you saw when tending, and whether you Banked or Fired.
- **Uncovered gradually:**
  - tends (private, 2 cards each);
  - strike, crack and tap outcomes (public inequalities on accumulation);
  - tile reveals (public cures, which turn old inequalities into schedule constraints).
- **Chance nodes:**
  - ring deals (2 outcomes per card);
  - draws (≤24 outcomes);
  - apprentice targets (≤3 outcomes per kiln).

Chance decides what is known, not who wins:
- The two decks have identical composition.
- Points per pit-round are about equal for all cures (a cure-c bell earns c points over roughly c/1.5 rounds).
- The apprentice only half-lifts.

## Why it is strategically deep
- **Several viable plans.**
  - *Small-bell mill:* short cures, low exposure, many pours, steady points.
  - *Great bells:* worth 30–72, but each sits for 20–48 rounds as a capture target and a crack risk.
  - *Kiln keeper:* spends early actions tending one or two kilns to learn them, then pours only there.
  - *Predator:* counts the opponent's deck, fishes for captures, and uses Fire tends to push the opponent's bells one round past the moment they will strike (they crack).
- **Concrete tensions.**
  - Every tend costs your only action of the round and announces interest in a kiln.
  - Lifting early risks a crack. Waiting risks a capture or an apprentice half-lift.
  - Fishing costs 2 per dull.
  - Occupying pits blocks the opponent's well-phased pits.
  - Pouring a great bell late gives a high payoff only if the ring is well known.
- **Reading the opponent.**
  - A tend on kiln C two rounds before your bell there should be ready is probably a Fire.
  - An opponent leaving a bell untouched for three extra rounds holds a larger cure, or knows that kiln badly.
  - Pouring into the kiln you just tended suggests they saw Banked cards.

  All of these are meaningful only together with which bells were pending and their probable state at that moment.

## What a player must remember
Token distances are for load 1 (~120 tokens per round). Load 3 figures are in parentheses.

1. **Pour round of every pending bell (both owners).**
   - Appears at the pour.
   - Used at every strike decision on that bell, up to 22 rounds / ~2.6k tokens later (48 rounds / ~7k).
   - Forgetting it: your own great bells crack or get captured; you cannot fish safely. This is a swing of tens of points.
2. **Your tend views** (kiln, positions, cards, round).
   - Valid for every later cycle until an opponent tend touches those positions.
   - Used hundreds of rounds later (10–100k tokens).
   - Forgetting them loses the cheapest timing information you bought.
3. **Opponent tend events** (kiln, round, so positions).
   - Determine which of your known positions became uncertain.
   - *Order relative to your own views* matters: a view taken before their tend is stale, one taken after is fresh.
4. **Every dull** (strike or apprentice) on each still-unrevealed bell, with its round.
   - When the cure is revealed (possibly 30+ rounds later), each dull becomes a schedule constraint: "the window from pour to that round gave less than c."
   - This is retroactive reinterpretation.
5. **Lift rounds and cures of resolved bells.**
   - Give window constraints of the form "at least c" over ring positions under the tend epochs that held then.
   - Used for the rest of the game.
6. **The opponent's slag contents since their last reshuffle, and which of their pending bells predate that reshuffle.**
   - Together these give the candidate cures for their crucible and pending bells.
   - Cycles span ~50 rounds (load 3: ~100 rounds, ~14k tokens).
7. **Opponent choices in context:** tends, waits, pour placements. Each was evidence only given the pending bells at that moment.

A last-8k-token player (~65 rounds at load 1) keeps items 1 and 4 for short bells only. It loses most of items 2, 3, 5 and 6, so it times strikes with ~±2-round uncertainty against an opponent who knows the rings.

## Why it is hard to summarise
**Best short note** (≤1,500 tokens, updated each turn):
- Per kiln, a per-position belief: B, F, "?", or linked pairs such as "positions 3–4: one of each".
- A pending-bell table: pit, owner, pour round, own cure or lower bound on the opponent's cure, latest dull.
- The opponent's slag set.
- Scores.

This costs about 700 tokens at load 1 and about 1,300 at load 3.

**What it loses:**
- **Joint window constraints.** A resolved bell constrains the *sum* over a window of positions *as they were ordered during that window*. Hidden opponent tends inside the window mean these constraints link many positions across several tend epochs. Per-position marginals drop the correlations. At load 3 (6 rings × 14 positions, ~100 live constraints across epochs) the exact set does not fit.
- **Correlated accumulations.** Two pending bells in the same kiln share rounds, so their readiness is correlated. A note that stores an interval per bell loses this.
- **Re-interpretation.** A note writer must decide which old dulls and tend-epoch boundaries to keep before knowing which cures will be revealed.
- **Contextual opponent evidence.** "P2 tended B at R118" means Fire only given the bells pending at R118. A note keeps at most a verdict, and that verdict may be wrong.

**Memory-aid table.** It would list:
- pending bells with pour rounds and dull rounds;
- the opponent's slag since reshuffle;
- own tend views with rounds;
- opponent tend rounds;
- all resolved bells as (kiln, pour round, lift round, cure).

Honest assessment:
- The full version of this table is essentially the hard-fact content of the history. With it, a strong solver loses only the soft behavioural evidence. I estimate it recovers ~70% of the full-memory advantage.
- A table limited to current-state facts (pending bells, slag, the latest beliefs) loses the schedule evidence. That is where most of the edge lies at loads 2–3.

## Seat balance
- The start player alternates each round. R is even, so each player starts half the rounds.
- Player 1 makes the first pour of the game. Player 2 makes the last decision of the game (R is even, so Player 1 starts round R and Player 2 replies).
- Strike races on newly tapped "ready" information alternate fairly.
- Komi of 0.5 to Player 2 is a tie-breaker. Self-play should tune it within 0–3, because the first-pour edge is small (pits are plentiful at the start).

## Why simple play loses
- **Greedy one-move lookahead** strikes whenever the immediate expected value is positive. It never tends (tending scores 0 now) and pours without regard to phase. It cracks its own bells, pays dulls, and is the victim of Fire tends.
- **Random play** strikes blindly: about −2 per opponent strike and frequent cracks.
- **First-legal-move** (pour into pit A1 repeatedly, or strike A1) cracks or dulls constantly.

Deep search values information that pays off later: a tend now enables a cure-60 pour safely 40 rounds on. That conflicts with points now. All three simple players should score well under 35%.

## Closest existing games and how this differs
- **Tzolk'in.** Cyclic gears set the timing. Its timers are public and deterministic. Here the cycle is hidden, rearranged secretly by both players, and learned only through inequality evidence.
- **Viticulture and Vinhos (wine aging).** These have public aging tracks. Here each "aging" is a private cure under a hidden, shared, tamperable rate.
- **Space Alert.** Threats arrive on hidden schedules, but it is cooperative and the schedules are fixed.
- **Homing Season.** Returns happen after fixed seasons. Here expiry depends on start time × cure × schedule × tend history, and capture is a timed strike race with a crack/dull risk, not a fishing draw.
- No betting, bluff-calling, auctions, tricks or forced reveals. Reveals happen only through strikes or the apprentice.

## Determinization sampler
Each player maintains, incrementally and per kiln, a hypothesis set H_k. Each hypothesis is a tuple:
- the current ring ordering π;
- the accumulation a_b of every pending bell in kiln k;
- for each opponent bell, d_b = its accumulation at its latest dull.

**Updates:**
- **Round end:** apply π's card to every a_b.
- **Opponent tend:** branch into both orders wherever the two cards differ.
- **Own tend:** filter on the seen cards, then apply the chosen order.
- **Own-bell outcome:** filter (ready means a ≥ c, crack means a < c).
- **Opponent-bell dull or tap:** set d_b.
- **Reveal of cure c:** filter d_b < c ≤ a_b, or a_b < c for a crack.

Identical tuples merge. Set sizes are bounded by C(P, P/2) × small accumulation spreads, typically 10²–10³. A cap of 4,096 with uniform thinning makes the sampler near-exact in rare cases.

**Sampling:**
1. Draw one hypothesis per kiln.
2. Let U be the opponent's full deck minus its known slag. Assign tiles to the opponent's pending bells with the thresholds c > d_b, in decreasing-threshold order, choosing uniformly among the valid remaining tiles. With nested threshold sets this gives exactly uniform matchings.
3. Weight by the matching count and importance-resample among 8 candidate kiln draws.
4. Put the remaining tiles of U into the crucible and a random deck order.

Cost: under 1 ms per sample; per-round updates cost about |H| × bells.

**Compatibility with forgetting:** the sampler consumes only the event lines it is given. Forgotten events simply impose fewer filters. All chance is explicit at chance nodes (ring deals, draws, apprentice targets), so forgotten outcomes can be redrawn and replayed.

## Size estimate
- **Decisions per game:** 120 / 500 / 940 / 1,680 for loads 0–3.
- **Branching:** pits + 2K kilns, which is 15 / 20 / 25 / 24 for loads 0–3 (each pit is either a pour or a strike option).
- **Distinct action ids:** at most 18 pour + 18 strike + 12 Bank + 12 Fire = 60.
- **Events per decision:** about 3.5.
- **Playout:** load 1 is 250 rounds × (2 actions + 4 taps + ≤12 accumulation updates), about 10⁴ elementary operations, ≈ 5–10 ms in Python.

## Risks
1. **Fact tables may suffice at load 1.** With 4 short rings, a careful note may nearly pin the schedules. Mitigation: raise P, or tend more often (two hidden cards per tend), if tests show a small gap between note and full history.
2. **Strike races may be tempo-luck.** Apprentice "dull/ready" information could hand easy captures to whoever moves next. Mitigation: the apprentice half-lift, and tuning the dull penalty (2) and komi.
3. **The hypothesis set could blow up** when many opponent tends land on uncertain cards, forcing thinning. That makes determinization approximate and weakens search exactly where reading matters.

## Mechanics tags
many hidden timers; cyclic hidden schedule; secret schedule tampering; inequality inference; retroactive reinterpretation; deck counting with reshuffle cycles; timed capture race; push-your-luck strike; shared-board blocking
