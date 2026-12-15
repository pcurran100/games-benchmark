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

# ---------------- batch 3 (13 Dec 2026) ----------------
# Batch 3 targets mechanics missing from the kept games (docs/GAMES.md §5). Each designer gets
# one REQUIRED core mechanic family (below) as well as an inspiration seed. Families name a
# mechanic, not a game: the "structurally original" requirement still applies.
INSPIRATION_SEEDS += [
    ("foundry", "ledger of debts"),
    ("lantern festival", "cartographer"),
    ("tannery", "solstice"),
    ("beekeeper", "tollgate"),
    ("shipwreck", "almanac"),
    ("vineyard", "eclipse"),
    ("ropewalk", "monsoon"),
    ("apothecary", "relay race"),
    ("quarry", "carnival"),
    ("dovecote", "border crossing"),
    ("printing guild", "drought"),
    ("ice road", "pawnshop"),
    ("lighthouse keeper's log", "smuggled spices"),
    ("clockmaker", "flood ledger"),
    ("caravanserai", "eclipse calendar"),
    ("ferry crossing", "counterfeit coin"),
    ("mapmakers' guild", "fog bank"),
    ("silk road", "tax collector"),
    ("observatory", "wager book"),
    ("salt marsh", "pilgrim"),
    ("tea auction", "monsoon"),
    ("mine shaft", "canary"),
    ("orchard", "frost warning"),
    ("river delta", "toll ledger"),
    ("printing house", "censor"),
    ("harbour pilot", "sandbar"),
    ("glacier", "survey team"),
    ("night market", "lantern"),
    ("dam", "drought"),
    ("archive", "forger"),
    ("telegraph line", "storm"),
    ("seed bank", "blight"),
]

MECHANIC_FAMILIES = [
    ("engine building",
     "Players invest in things that produce more resources or options later; early investment "
     "competes with scoring now, and the opponent can disrupt or race your engine."),
    ("deduction race",
     "A hidden world state (not just the opponent's goal) that both players narrow down by taking "
     "actions; what you learn, and what your actions reveal to the opponent, decides the game."),
    ("staking and challenges",
     "Players commit resources to claims or positions that the opponent can challenge or exploit; "
     "being wrong is costly. Not a poker or bluff-calling variant: no hand ranking, no dice claims."),
    ("price discovery",
     "Prices or exchange rates emerge from what players do (offers, purchases, a shared market that "
     "moves). Not a sealed-bid card auction."),
    ("drafting from a shared pool",
     "Players take items from a shared, changing pool; every pick also denies the opponent. Some "
     "picks are hidden."),
    ("network territory",
     "Control of nodes and connections on a small graph; connectivity matters more than individual "
     "nodes."),
    ("race with interference",
     "Both players race towards goals; they can slow each other down, at a cost to their own speed."),
    ("commitments and contracts",
     "Players publicly or secretly commit early to obligations or targets that are only settled "
     "later, and must then fulfil them while the opponent interferes."),
    ("action programming",
     "Players secretly plan a short sequence of actions that is then executed in interleaved order "
     "with the opponent's plan; anticipating the opponent's plan is the core skill."),
    ("asymmetric roles",
     "The two players have different goals and abilities (e.g. one builds, one raids), balanced so "
     "that both seats win about equally often."),
    ("spatial packing",
     "Players place shapes or pieces into a shared limited space; fitting, blocking and leaving room "
     "for your own future pieces matter."),
    ("hidden-income economy",
     "Each player has a private economy (hidden stock, hidden income) and spends it on public "
     "actions; inferring the opponent's resources from their spending is key."),
    ("memory-dependent information",
     "Information is shown briefly and then hidden again (cards revealed then reshuffled or "
     "covered, private glimpses, one-time announcements), so a player who remembers and counts "
     "what was seen has a lasting edge. The current board must NOT summarise what was seen."),
    ("multi-round campaign",
     "A match of several short rounds (3-6) between the same two players, where some state, "
     "resources or knowledge carry over between rounds, and what the opponent did in earlier "
     "rounds is evidence about what they hold or plan now."),
]

# Batch 3 is a large run (13 Dec 2026): families weighted towards the biggest gaps.
# Each entry is an index into MECHANIC_FAMILIES; designer i gets BATCH3_ASSIGNMENT[i].
BATCH3_ASSIGNMENT = [
    0, 0, 0,        # engine building x3
    1, 1, 1,        # deduction race x3
    12, 12, 12,     # memory-dependent information x3
    13, 13, 13,     # multi-round campaign x3
    2, 2, 2,        # staking and challenges x3
    3, 3, 3,        # price discovery x3
    11, 11,         # hidden-income economy x2
    7, 7,           # commitments and contracts x2
    8, 8,           # action programming x2
    4, 4,           # drafting x2
    5,              # network territory
    6,              # race with interference
    9,              # asymmetric roles
    10,             # spatial packing
]

BATCH3_LESSONS = BATCH2_LESSONS + """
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
"""

BATCH3_MECHANIC_BRIEF = """
REQUIRED CORE MECHANIC FAMILY FOR THIS DESIGN: **{family}**
{family_desc}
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
"""


def batch3_prompt(i: int) -> str:
    """Full designer prompt for batch-3 designer i (0-based)."""
    a, b = INSPIRATION_SEEDS[22 + i]
    fam, desc = MECHANIC_FAMILIES[BATCH3_ASSIGNMENT[i]]
    return (DESIGNER_USER.format(seed_a=a, seed_b=b) + BATCH3_MECHANIC_BRIEF.format(family=fam, family_desc=desc)
            + BATCH3_LESSONS)

JUDGE_USER_BATCH3 = """Below are {n} candidate game designs produced independently for an AI benchmark
that measures how LLM MEMORY METHODS (prompt compression, KV-cache eviction) affect creative play.
LLM players get rules + a strategy book + the full game history as text. Each designer was assigned a
core mechanic family (named in their design's tags/pitch) chosen to fill gaps in the existing set.

ALREADY IN THE BENCHMARK (do not select designs whose core loop duplicates these):
{existing}

For EACH candidate decide:
- originality (1-5): 5 = structurally new; 1 = reskin/variant of a known game. Name the closest known
  game(s) yourself; do not trust the designer's claim.
- depth (1-5): plausibility of no dominant strategy + need to anticipate the opponent.
- creativity_room (1-5): how often several DIFFERENT moves are about equally good because they pursue
  different plans (1 = usually one right move or no real choice).
- memory_relevance (1-5): how much good late-game play depends on history details NOT visible in the
  current position (things seen once then hidden, opponent's past choices, counting). 1 = the current
  board tells you everything.
- chance_ok (yes/no): chance mainly shapes knowledge, not outcome.
- implementable (1-5): clear, finite, unambiguous, samplable hidden info, small enough for MCTS
  (state size, branching <= ~25, <= ~120 action ids), length 40-120 decisions.
- gap_filled: which mechanic family it really delivers (it may differ from the one assigned).
- verdict: REJECT if originality <= 2, implementable <= 2, chance_ok = no, or memory_relevance <= 2.
Then choose a DIVERSE subset of {k_min}-{k_max} accepted games to implement. Maximise (in order):
coverage of different mechanic families (at most 2 per family, and never two with the same core loop),
memory_relevance, creativity_room, depth. Rank them.

Return a markdown report and finish with a JSON block:
```json
{{"candidates": [{{"id": "...", "name": "...", "closest_known": "...", "originality": 0, "depth": 0,
"creativity_room": 0, "memory_relevance": 0, "chance_ok": "yes", "implementable": 0,
"gap_filled": "...", "verdict": "ACCEPT|REJECT", "core_mechanic": "...", "reason": "..."}}],
"selected_ranked": ["id", "..."], "diversity_notes": "..."}}
```

CANDIDATES:
{candidates}
"""
