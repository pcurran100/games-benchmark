# Brackwater Almanac

## Pitch
Two fishers set nets on the same six-reach estuary for a whole season of games. Every species runs to the same secret landings game after game, so the logs of earlier tides gradually become an almanac worth more than any net.

## Components
- A track of six reaches, numbered 1 (sea) to 6 (river).
- Three nets per player.
- Four species, with these values per fish: Salmon 3, Eel 2, Flounder 2, Smelt 1.
- A 16-card run deck, one species per card.
- 8 Order cards.
- A screened creel and a catch log for each player.
- The Almanac: a hidden match card that neither player ever sees.

## Rules
**Match setup (once per match, secret from both players).**
- For each species, draw a flood landing F, uniform over reaches 1–6.
- For each species, draw an ebb landing E, uniform over the reaches within 2 of F (inclusive).
- Draw the run counts: a random assignment of 6, 4, 3 and 3 cards to the four species.
- The Almanac never changes during the match.
- Seats are Opener and Follower; they swap every game.

**Game setup.**
- Build the 16-card run deck from the counts and shuffle it. Only the top 12 cards will run.
- Privately deal each player 3 of the 8 Orders:
  - Salmon ≥4
  - Eel ≥5
  - Flounder ≥5
  - Smelt ≥6
  - at least one fish of every species
  - ≥8 fish taken on ebb tides
  - ≥8 fish taken at reaches 1–2
  - ≥8 fish taken at reaches 5–6
- A completed kept Order scores 5.

1. The Opener, then the Follower, secretly discards one Order.
2. Starting with the Opener, players alternately place their three nets (6 placements in total). A net may go on any reach holding fewer than two nets. Nets on a reach are ranked by arrival; the first to arrive is **senior**.

**Tides.** There are twelve tides. Odd tides are flood; even tides are ebb. The Follower leads odd tides and the Opener leads even tides. Actions go lead, other, lead, other; each action is one of:
- **Shift:** move one of your nets one reach up or down onto a reach holding fewer than two nets. It arrives as junior.
- **Peek:** privately look at the top run card. Each player may peek at most once per tide.
- **Wait.**

Then the top run card is revealed, making its species public. A run of 3 fish starts at that species' F on a flood tide, or its E on an ebb tide.
- **Reach holds nets:** the senior net takes up to 2 fish. Any remaining fish go to the junior net, or to the senior net if it is alone. The run ends.
- **Reach is empty:** the run drifts one reach (toward 6 on flood, toward 1 on ebb) and loses one fish. It ends at 0 fish or when it leaves the estuary.

Catches go into the owner's screened creel. Each player privately learns what each of their own nets took, including zero. The opponent learns nothing about those catches.

**End.**
- After tide 12, both catch logs (tide, net, reach, species, count) and both kept Orders are revealed.
- Score = fish × species value + 5 per completed kept Order.
- The higher score wins; a tie goes to the Follower.

**Observations.**
- Public: placements, shifts, "X peeks", "X waits", each revealed species, and the end logs.
- Private: your Orders, your discard, cards you peeked at, and your catches.

**Bound.** Every game has exactly 2 + 6 + 48 = 56 decisions.

## Hidden information and chance
**Match-persistent (hidden from both players):**
- 8 landing reaches (F and E for each species).
- Which species is common (6 cards) and which are scarce.

**Per game (fresh):**
- The run order, of which only 12 of 16 cards run.
- Each player's Orders.
- Peek results.
- Catches. These are private until the end, and they are the only in-game evidence of where runs land.

Drift makes evidence graded rather than binary. A lone net catching 3 sits on the landing, a catch of 2 means one drift-step past it, and a catch of 1 means two steps past. Since net positions are public, the opponent knows exactly which questions you asked the estuary but not the answers. Your later moves leak those answers.

Chance decides what is learnable and when, not who wins. Twelve tides average out run order, and landings are identical for both players.

## Why it is strategically deep
- **Mobility vs seniority.** A senior net on a known landing takes 3 fish alone or 2 when contested. Shifting resets seniority, so a net that chases the flood/ebb alternation keeps arriving junior.
- **Locks vs coverage.** Two of your nets on one reach lock it: you take all 3 fish and the opponent cannot enter, but you lose a whole reach of coverage. With 6 nets and up to 8 landings, coverage is always short.
- **Information economy.** A peek costs one of your two actions, and its value depends on whether a net can still react. Moving after a peek reveals the species to the opponent, who may still have an action to answer it.
- **Reading the opponent.** A net that stays put for four tides marks a landing, and a net that retreats after a run marks a miss. Deliberately sitting one drift-step past a landing yields 2 instead of 3 but misleads a copier: a junior net on a drift reach takes 0.
- **Match horizon.** Exploration in game 1 pays off in games 2–10. Games are scored singly, so over-exploring loses the current game.

## Competing plans and room for creativity
1. **Anchor:** take senior positions early on the flood and ebb landings of the common species, then hold.
2. **Lock-and-chase:** lock one rich reach with two nets and let the third shuttle on peeks.
3. **Order chase:** pursue private Orders (reaches 5–6, ebb fish, one of each species), which pull nets toward otherwise mediocre reaches.
4. **Shadow:** hold back, read the opponent's anchors, then contest with seniority won in setup or by locking.
5. **Survey (early in a match):** spread nets onto unexplored reaches to buy almanac knowledge for later games.

**Typical open positions:**
- Leading tide 5 with nets near Eel-F and Salmon-E, a strong player can choose to:
  - peek, then reposition;
  - shift toward Salmon-E now to claim seniority before the opponent does;
  - double onto Eel-F to lock it.
  These are close in value, and the right choice depends on the remaining deck and which Order the opponent appears to be chasing.
- In setup, taking the second-best landing uncontested is often worth about as much as being junior on the best one.

**Deviations from principle:**
- Leave a senior net when the remaining run cards of that species are nearly exhausted.
- Peek as the second actor, when the opponent's first move has already told you half the story.
- Sit beside a landing rather than on it when you know the opponent copies you.

## What a strategy book would say
1. **"Never surrender seniority on the common species' landing."** It is wrong once that species' count has been seen in full, because the net is dead weight.
2. **"Flood and ebb landings differ; place one net for each phase."** It is wrong for a species whose E equals F: double that reach instead.
3. **"Peek only when a net is within two reaches of every plausible landing."** It is wrong when you act after the opponent's revealing move, because then a peek confirms rather than discovers.
4. **"Lock your best reach early."** It is wrong when the opponent already holds senior on two other landings; you then need coverage, not denial.
5. **"Choose Orders from the almanac, not the deal."** Early in a match the almanac is unknown, so keep broad Orders ("one of each species") over location bets.
6. **"Follow the opponent's still nets."** It is wrong against a player who sits on drift reaches. Check the end logs of earlier games before trusting stillness.
7. **"Explore in game 1."** It is wrong if the opponent explores for you, because its stays and retreats are free evidence.

## Learnable structure and skill curve
**First-time mistakes and their cost:**
- Treating a species' landing as identical on both tides, which leaves half the tides idle.
- Shifting nets constantly and arriving junior everywhere, which costs about 1 fish per contest.
- Peeking and then moving straight toward the landing, which hands the opponent the species.
- Picking Orders by gut.
- Ignoring catch counts as distance evidence.

Together these typically cost 8–15 points per game against a competent search opponent.

**Lessons that 3–10 games teach:**
- Within a match: the actual landings and the common species. These transfer from deal to deal, because the Almanac is fixed while run order and Orders change.
- Across matches: how much seniority is worth, when to lock, the tempo of peeking, deceptive drift-sitting, and the exploration budget.

**What a record shows:**
- Each catch line ("tide 6 ebb, net 2 at reach 3: 3 Eel") pins a landing.
- End logs expose the opponent's catches too.
- Species counts across games reveal the run counts.
- One record is about 90 lines, roughly 1,600 tokens.

**Why the rules don't give it away:** the rules state the mechanism but not the Almanac, and they do not tell you how valuable seniority, locks and peek discipline are.

**Measurement:**
- Points margin per game against a fixed MCTS opponent across a 10-game match. The opponent infers only from in-game observations, so a learner should overtake it by games 3–5.
- Games needed to reach a 60% win rate.
- The same curves with and without carried records, notes or a compressed almanac summary.

## Exploitable opponent styles
- **Peek-and-chase.** On tides it leads, this opponent peeks with its first action and then shifts its nearest net toward the landing.
  - In records: "peeks" followed by a shift that matches the revealed species almost every time.
  - Exploit: on those tides you act after it, so you know the species. Take a drift reach or lock its target. Estimated gain is about +0.15 score.
- **Anchor-holder.** This opponent never moves a net that has caught.
  - In records: nets frozen after their first catch.
  - Exploit: read the landings for free in game 1, avoid contesting it, and take the other landings. Its frozen nets idle on off-phase tides.

## Seat balance
- The Opener gets the first placement, which is the first choice of seniority.
- The Follower leads tide 1, places the last net, and wins ties.
- Leads alternate across tides (6 each), and seats swap each game of the match.
- Tuning levers if self-play leaves 40–60%: who places first, or the tie rule.
- Ties should be rare because scores spread over roughly 30 points.

## Why simple play loses
- **Random play** strips its own seniority, wastes actions on peeks, and drifts nets off landings.
- **First-legal play** stacks nets at reach 1.
- **Greedy one-move lookahead** chases each tide's expected catch. It arrives junior everywhere, leaks every peek, and never locks or explores. Search that values tempo and seniority should score above 70% against it.
- The skill ladder is wide: deeper search learns the almanac faster within a game, plans flood/ebb alternation, and exploits the opponent's leaks.

## Closest existing games and how this differs
- **Firn Line / Glacier March:** these also replay persistent hidden terrain. Here the hidden structure is a mapping from (species, tide phase) to a landing that is probed through graded drift catches, and the payoff comes from contesting arrival-order seniority rather than from claiming edges.
- **Silt & Stargazers:** that game uses a hidden flood order with paid surveys. Here nothing is surveyed directly; evidence comes only from your own fishing and from reading the opponent's.
- **Battleship-style location search:** here targets recur, are shared, and are worth contesting, and there is no elimination.
- **Homing Season:** that game is about cards returning over time. Here the only memory is the estuary itself.
- **Multi-armed bandits:** this adds an adversary, private outcomes and a match horizon.

## Determinization sampler
The sampler is exact and factorised. For a given player:
1. **Run counts:** enumerate the 12 distinct count assignments. Discard any with fewer cards of a species than have been seen (including your own peek). Weight each by the hypergeometric probability of the observed revealed sequence.
2. **Landings:** for each species independently, enumerate the 24 valid (F, E) pairs with prior (1/6)·(1/n(F)). For every past run of that species, replay the drift against the public net positions and keep the pair only if it reproduces your own nets' catches. If records are carried, also use the full end logs of earlier games. Sample a pair proportional to its prior among the survivors.
3. **Deck order:** shuffle the unseen cards, with any card you peeked fixed on top.
4. **Opponent's Orders:** the opponent was dealt 3 of the 5 Orders not in your hand, uniformly, and discarded 1 uniformly.

The opponent's catches are then determined by the sampled state.

## Size estimate
- **Decisions:** exactly 56 per game.
- **Branching:** 2–8 options per decision (up to 6 shifts, peek, wait); 6 in setup; 3 for the discard.
- **Distinct action ids:** 22 (6 placements, 6 shifts, peek, wait, 8 discards).
- **Chance nodes:** a deck shuffle and the Order deal per game. The Almanac is a match-fixed chance outcome, passed as a parameter.
- **Playout cost:** a random playout is about 0.3 ms.
- **Record size:** about 1,600 tokens per game.

## Risks
- **Late-match collapse:** once the Almanac is known, play may reduce to seniority grabs. Locks, Orders, run-count exhaustion and phase alternation should keep at least 20% of positions open; verify this in testing.
- **Peek strength:** peeking may be too strong or too weak. Tune with a peek limit or by revealing the species before actions.
- **Order luck:** Orders worth 5 may swing games; drop to 4 if needed.
- **Degenerate almanacs:** in some deals, several species may share landings. Optionally redraw when more than 3 landings coincide.

## Mechanics tags
match-persistent hidden map; graded drift evidence; seniority queues; reach locking; private peeks; inference from opponent movement; private orders; explore/exploit across games
