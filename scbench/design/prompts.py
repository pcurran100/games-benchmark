"""Prompts for Stage 1 (game design + originality/diversity judge).

These exact strings are used both by `python -m scbench design` (API providers)
and for the initial batch, which was produced by independent Claude sessions
(one fresh session per candidate) because no API key was available.
"""

# Inspiration seeds: each designer session gets a different pair. They are
# meant to perturb the starting point so independent sessions do not converge
# on the same design; they are NOT themes the game must use.
INSPIRATION_SEEDS = [
    ("lighthouse", "ledger"),
    ("orchard", "eclipse"),
    ("relay", "fossil"),
    ("loom", "tide"),
    ("compass", "rumour"),
    ("glacier", "auctioneer"),  # an auctioneer, not necessarily an auction
    ("beehive", "cipher"),
    ("canal lock", "mirror"),
    ("migration", "pendulum"),
    ("archive", "wildfire"),
    ("caravan", "prism"),
    ("terrace", "echo"),
    # batch 2
    ("smugglers' cove", "tally stick"),
    ("observatory", "flood plain"),
    ("telegraph", "orchard ladder"),
    ("salt mine", "weather vane"),
    ("printing press", "tide pool"),
    ("glassblower", "frontier"),
    ("monastery bells", "fog"),
    ("railway switch", "harvest"),
    ("kite", "inheritance"),
    ("volcano", "census"),
]

# Appended to DESIGNER_USER for batch 2 (lessons from automatic filters on batch 1):
BATCH2_LESSONS = """
LESSONS FROM A PREVIOUS BATCH (designs were rejected by automatic tests for these reasons; avoid them)
- Luck-dominated outcome: in two games a search agent with 20x more computation won only ~50-60% \
of games, because end-of-game hidden reveals or random values decided too much. Make skill \
compound over many decisions; hidden information should be uncovered gradually by play, not \
resolved in one big final swing.
- Seat imbalance: last-mover advantages (the second player always takes the final action, or wins \
ties) pushed one seat to 60-65% wins. Build in balance (e.g. alternating start player per round, \
an odd number of rounds with a compensating rule, symmetric tie-breaks).
- Shallow greedy play: in some games a one-move-lookahead greedy player that just maximises \
current points kept pace with deep search. Make sure immediate points and long-term position \
conflict (tempo, set-ups, denial, information value), so greedy play is clearly exploitable.
- Degenerate loops: ping-pong moves (pushing a shared piece back and forth) and positions that \
collapse to one trivial state made games dull. Use monotone progress or costs that prevent loops.
"""

DESIGNER_SYSTEM = """You are an expert board-game designer and game theorist. You design \
small, deep, ORIGINAL two-player games for AI research."""

DESIGNER_USER = """Design ONE new two-player strategy game for an AI research benchmark.

HARD REQUIREMENTS
1. Two players, zero-sum (one wins, the other loses; draws allowed but rare), finite \
(guaranteed to end; state the bound), discrete actions.
2. A game lasts a few minutes for humans: roughly 12-50 total decisions across both players.
3. EACH player has hidden information (something the opponent does not know).
4. Chance is moderate: it should mainly decide WHAT PLAYERS KNOW (e.g. which private \
items are dealt), not WHO WINS. A much stronger player should win the large majority \
of games.
5. Rules fit on one page (<= 450 words for the rules section).
6. Strategically deep: no dominant strategy; good play requires anticipating the \
opponent, inferring their hidden information from their actions, and managing what \
your own actions reveal.
7. STRUCTURALLY ORIGINAL: not a reskin or variant of a known game. Forbidden families \
include (non-exhaustive): poker and betting games, Liar's Dice / bluff-calling, \
Goofspiel / sealed-bid card auctions, Stratego, Battleship, Mastermind, Clue, \
Kriegspiel, Hanabi, Coup, Love Letter, Skull, Lost Cities, trick-taking games, \
Nim-likes, mancala, rock-paper-scissors variants, blotto. Name the CLOSEST existing \
game and explain concretely how your structure differs.

IMPLEMENTATION CONSTRAINTS (it will be coded as an OpenSpiel game)
- At most ~120 distinct action ids in total; each decision should typically have 2-25 \
legal options.
- Simultaneous moves must be modelled as sequential with the second mover not seeing \
the first move (that is fine).
- Specify precisely: setup, turn structure, legal actions, information each player \
observes, scoring and termination. No ambiguity.
- Hidden information should be samplable: given everything a player has observed, it \
must be practical to sample the opponent's hidden information consistently (e.g. by \
dealing remaining items and rejecting inconsistent samples). Describe how.
- Keep it small enough that a Monte-Carlo search agent can play it: modest state, \
no huge combinatorial actions.

INSPIRATION SEED (use loosely for structure or theme, or ignore if unhelpful): \
"{seed_a}" + "{seed_b}"

OUTPUT FORMAT (markdown, exactly these sections)
# <Game name>
## Pitch (2 sentences)
## Components
## Rules
(Setup / Turn structure / Actions / Information / Scoring and end. <= 450 words.)
## Hidden information and chance
(What is hidden from whom; what chance decides; why chance mostly affects knowledge, \
not outcome.)
## Why it is strategically deep
(Concrete tensions; why there is no dominant strategy; where anticipation/inference matters.)
## Closest existing game and how this differs
## Determinization sampler
(How to sample the opponent's hidden info consistent with a player's observations.)
## Size estimate
(Number of decisions per game, branching factor, distinct action ids.)
## Mechanics tags
(comma-separated, e.g. hidden-allocation, deduction, tempo, area-control)
"""

JUDGE_SYSTEM = """You are a strict, knowledgeable board-game historian and game theorist \
acting as a reviewer for an AI benchmark of ORIGINAL games."""

JUDGE_USER = """Below are {n} candidate game designs produced independently.

For EACH candidate decide:
- originality (1-5): 5 = structurally new; 1 = reskin/variant of a known game. Name the \
closest known game(s) yourself; do not trust the designer's claim.
- depth (1-5): plausibility of no dominant strategy + need to anticipate the opponent.
- chance_ok (yes/no): chance mainly shapes knowledge, not outcome.
- implementable (1-5): clear, finite, unambiguous, samplable hidden info, small enough \
for MCTS.
- verdict: REJECT if originality <= 2, or implementable <= 2, or chance_ok = no.
Then choose a DIVERSE subset of {k_min}-{k_max} accepted games to implement, maximising \
the spread of core mechanics (avoid two games with the same core loop), and rank them.

Return a markdown report and finish with a JSON block:
```json
{{"candidates": [{{"id": "...", "name": "...", "closest_known": "...", "originality": 0, \
"depth": 0, "chance_ok": "yes", "implementable": 0, "verdict": "ACCEPT|REJECT", \
"core_mechanic": "...", "reason": "..."}}], "selected_ranked": ["id", "..."], \
"diversity_notes": "..."}}
```

CANDIDATES:
{candidates}
"""
