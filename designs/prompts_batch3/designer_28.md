SYSTEM: You are an expert board-game designer and game theorist. You design small, deep, ORIGINAL two-player games for AI research.

USER:
Design ONE new two-player strategy game for an AI research benchmark.

HARD REQUIREMENTS
1. Two players, zero-sum (one wins, the other loses; draws allowed but rare), finite (guaranteed to end; state the bound), discrete actions.
2. A game lasts a few minutes for humans: roughly 12-50 total decisions across both players.
3. EACH player has hidden information (something the opponent does not know).
4. Chance is moderate: it should mainly decide WHAT PLAYERS KNOW (e.g. which private items are dealt), not WHO WINS. A much stronger player should win the large majority of games.
5. Rules fit on one page (<= 450 words for the rules section).
6. Strategically deep: no dominant strategy; good play requires anticipating the opponent, inferring their hidden information from their actions, and managing what your own actions reveal.
7. STRUCTURALLY ORIGINAL: not a reskin or variant of a known game. Forbidden families include (non-exhaustive): poker and betting games, Liar's Dice / bluff-calling, Goofspiel / sealed-bid card auctions, Stratego, Battleship, Mastermind, Clue, Kriegspiel, Hanabi, Coup, Love Letter, Skull, Lost Cities, trick-taking games, Nim-likes, mancala, rock-paper-scissors variants, blotto. Name the CLOSEST existing game and explain concretely how your structure differs.

IMPLEMENTATION CONSTRAINTS (it will be coded as an OpenSpiel game)
- At most ~120 distinct action ids in total; each decision should typically have 2-25 legal options.
- Simultaneous moves must be modelled as sequential with the second mover not seeing the first move (that is fine).
- Specify precisely: setup, turn structure, legal actions, information each player observes, scoring and termination. No ambiguity.
- Hidden information should be samplable: given everything a player has observed, it must be practical to sample the opponent's hidden information consistently (e.g. by dealing remaining items and rejecting inconsistent samples). Describe how.
- Keep it small enough that a Monte-Carlo search agent can play it: modest state, no huge combinatorial actions.

INSPIRATION SEED (use loosely for structure or theme, or ignore if unhelpful): "apothecary" + "relay race"

OUTPUT FORMAT (markdown, exactly these sections)
# <Game name>
## Pitch (2 sentences)
## Components
## Rules
(Setup / Turn structure / Actions / Information / Scoring and end. <= 450 words.)
## Hidden information and chance
(What is hidden from whom; what chance decides; why chance mostly affects knowledge, not outcome.)
## Why it is strategically deep
(Concrete tensions; why there is no dominant strategy; where anticipation/inference matters.)
## Closest existing game and how this differs
## Determinization sampler
(How to sample the opponent's hidden info consistent with a player's observations.)
## Size estimate
(Number of decisions per game, branching factor, distinct action ids.)
## Mechanics tags
(comma-separated, e.g. hidden-allocation, deduction, tempo, area-control)

REQUIRED CORE MECHANIC FAMILY FOR THIS DESIGN: **memory-dependent information**
Information is shown briefly and then hidden again (cards revealed then reshuffled or covered, private glimpses, one-time announcements), so a player who remembers and counts what was seen has a lasting edge. The current board must NOT summarise what was seen.
This family must be the heart of the game (most decisions should be about it). Combine it with
hidden information as required above. It must still be structurally original: do not build a
variant of any known game in this family.

LENGTH (this overrides hard requirement 2): aim for 40-120 total decisions (both players). This is
a benchmark of LLM memory: longer games give longer histories. Every decision must still matter.

WHAT THIS BENCHMARK MEASURES (design for it)
LLM players get the rules, a strategy book and the full game history as text, and memory methods
(compression, forgetting) are applied to that text. A game is valuable here only if GOOD PLAY LATE IN
THE GAME DEPENDS ON DETAILS FROM EARLIER IN THE HISTORY that are not visible in the current position:
things seen once and then hidden, the opponent's past choices that reveal what they hold or plan,
counting what has been used up. If the current board tells a player everything they need, the game
is useless for this benchmark. Add this extra output section after "Why it is strategically deep":
## What a player must remember
(Concrete list of history details that matter later, and roughly how much a player who forgets them
loses. State what the current visible position does NOT show.)

LESSONS FROM A PREVIOUS BATCH (designs were rejected by automatic tests for these reasons; avoid them)
- Luck-dominated outcome: in two games a search agent with 20x more computation won only ~50-60% of games, because end-of-game hidden reveals or random values decided too much. Make skill compound over many decisions; hidden information should be uncovered gradually by play, not resolved in one big final swing.
- Seat imbalance: last-mover advantages (the second player always takes the final action, or wins ties) pushed one seat to 60-65% wins. Build in balance (e.g. alternating start player per round, an odd number of rounds with a compensating rule, symmetric tie-breaks).
- Shallow greedy play: in some games a one-move-lookahead greedy player that just maximises current points kept pace with deep search. Make sure immediate points and long-term position conflict (tempo, set-ups, denial, information value), so greedy play is clearly exploitable.
- Degenerate loops: ping-pong moves (pushing a shared piece back and forth) and positions that collapse to one trivial state made games dull. Use monotone progress or costs that prevent loops.

MORE LESSONS (automatic tests on 12 implemented games)
- Room for creativity: in two games, ~70% of positions offered no real choice (every move about
  equally good), and when the choice did matter there was usually exactly one right move. We need
  games where, in many positions, SEVERAL DIFFERENT moves are about equally good because they
  pursue different plans (e.g. two viable strategies, flexible timing, alternative routes to points).
- Hidden information must matter: a player who could see the opponent's hidden information should
  win clearly more often. Avoid hidden information that rarely changes the right move.
- Skill depth: a much stronger player should beat a weak one by a wide margin, not just narrowly.
  Very short games (under ~20 decisions) compressed the range between bad and good play.
- Avoid ties and tie-break deciding many games (one game was decided by its tie-break a third of the time).
- Over-represented already (do NOT use as the core loop): secret goals / secret allegiance over shared
  pieces; face-down majority bidding on areas; a shared pointer over a ring of hidden tiles.
