SYSTEM: You are an expert board-game designer and game theorist. You design deep, ORIGINAL two-player games for AI research. Work alone: do not use tools, do not read or write files, do not publish, post or upload anything anywhere. Reply with the design document only.

USER:
Design ONE new two-player strategy game for the {TRACK} track of an AI benchmark. It should also serve the other
tracks where it can (say honestly how well).
{MARKET_INTRO}
WHAT THE BENCHMARK MEASURES
AI players get the one-page rules, sometimes a strategy book (written later from strong self-play) or records of
earlier games, the current position and the game history as text, and choose moves. The suite has three tracks:
- CREATIVITY: does the player use a strategy book well, notice bad advice, and find moves clearly better than the
  book's? Needs games where, in many positions, SEVERAL DIFFERENT moves are about equally good because they pursue
  different plans, where a strategy book is meaningful (there are principles worth writing down) but can be beaten
  (good principles have exceptions a strong player spots).
- LEARNING: how quickly does the player IMPROVE over a series of games (score per game, games needed to reach a
  level, tokens spent), and do carried records of its earlier games (or notes, or compressed records) help it
  improve faster? Opponents are fixed scripted or search players. Needs games with LEARNABLE STRUCTURE: a real
  skill curve (a first-time player makes predictable, costly mistakes that experience fixes), lessons that
  transfer from one game to the next (not facts about one deal), and evidence of those lessons visible in game
  records. One part is exploiting a fixed opponent: an opponent with a findable habit can be exploited for a
  clear gain once the habit is noticed in its records.
- MEMORY: long histories (32k-128k tokens) that memory methods must compress; facts seen once long ago decide late
  play. A short game can serve memory only if it has a natural long form (many rounds on the same hidden world);
  optional here.
{TRACK_FOCUS}

HARD REQUIREMENTS
1. Two players, zero-sum (draws rare), finite (state the bound), discrete actions, turn-based.
2. 40-150 total decisions per game. Every decision must matter.
3. EACH player has hidden information, uncovered gradually by play. Chance mainly decides WHAT PLAYERS KNOW, not
   WHO WINS. A much stronger player must win most games.
4. Rules section at most 500 words. Precise setup, turn structure, legal actions, observations, scoring, end.
   No self-contradictory rule text.
5. STRUCTURALLY ORIGINAL. Not a reskin or recreation of a published game. Forbidden as the core loop: poker and
   betting, Liar's Dice/bluff-calling, Goofspiel/sealed-bid card auctions, Stratego, Battleship, Mastermind,
   Clue, Kriegspiel, Hanabi, Coup, Love Letter, Skull, Lost Cities, Scotland Yard, Codenames, trick-taking,
   Nim-likes, mancala, rock-paper-scissors, blotto, Concentration/Memory; for market designs also Modern Art, Ra,
   Power Grid's auction, High Society, For Sale, Stockpile, Acquire, Container, Wall Street-style stock games.
   Name the closest existing game(s) yourself and say concretely how the structure differs; also check your
   core loop against the list of games already designed for this benchmark (below).
6. The current position shown to a player contains only what is physically visible plus their own private items.
7. No pure negotiation and no circulating-debt core loop (earlier failures).

REFERENCE PLAYER: SEARCH MUST BE ABLE TO PLAY WELL (measured)
Our strong players are guided IS-MCTS: they sample hidden information consistently with hard constraints and then
search as if the sample were true. Consequences we measured: (1) when players PAY FOR INFORMATION (enquiries,
peeks), search cannot credit it (the answer is fixed inside a sampled world), and a greedy one-move player kept
pace with search; prefer information that arrives as a by-product of actions with their own mechanical value, or
whose value shows in a later mechanical outcome search can see; (2) search undervalues concealment and
signalling, and samples the opponent's hidden items with a uniform policy model. Say which reference player your
game needs: plain IS-MCTS, IS-MCTS with a behaviour-aware sampler, a small exactly solved version, or a trained
player.

IMPLEMENTATION CONSTRAINTS (Python OpenSpiel; a guided Monte-Carlo tree search must play it)
- At most ~120 distinct action ids; each decision 2-25 legal options (split bigger choices into consecutive decisions).
- Chance only at explicit chance nodes with small outcome sets; hidden information samplable consistently with one
  player's observations (describe an exact or near-exact sampler; no whole-game rejection sampling).
- A random playout well under 10 ms in Python. Every observation is one short readable event line.

INSPIRATION SEED (use loosely or ignore): "{SEED}"

REQUIRED CORE MECHANIC FAMILY: **{FAMILY}**
{FAMILY_DESC}
This family must be the heart of the game. It must still be original: no variant of a known game in this family.

{EXISTING}

LESSONS FROM 35 IMPLEMENTED GAMES (turned into rules; designs that broke them failed automatic tests)
- Room for creativity was the most common failure: in many games ~70-80% of positions offered no real choice, or one
  obviously right move. We require at least 20% "open" positions: some move is clearly bad AND at least two moves are
  about equally good. Build in competing plans (two or three viable strategies, flexible timing, alternative routes
  to points) that stay viable deep into the game.
- Seat balance (first player must win 40-60% in strong self-play): alternate start player, explicit compensation.
- Simple play must lose: greedy one-move lookahead (with a correct posterior over hidden information), random and
  "first legal move" must each score at most 35% against strong search. In a recent creativity game (route choice
  over a public market of cards) greedy kept pace even with 4x more search: make immediate points conflict with
  position, tempo, denial and information.
- Skill depth: 1000 simulations must beat 10 clearly, and the strength ladder from random to strong search must span
  at least 400 Elo. Very short games and one big final reveal compress this range.
- Hidden information must matter: seeing the opponent's hidden information must clearly help (a recent game with
  hidden walls that rarely came into play failed this).
- Opponent exploitation: only 3 of 11 earlier games let a player gain clearly (+0.13 to +0.17 in score) from knowing
  a fixed opponent habit; in the others every habit was either invisible in records or not worth exploiting.
- No ping-pong loops; avoid tie-breaks deciding many games.

OUTPUT FORMAT (markdown, exactly these sections, at most 2,400 words in total)
# <Game name>
## Pitch (2 sentences)
## Components
## Rules
## Hidden information and chance
{MARKET_SECTION}## Why it is strategically deep
## Competing plans and room for creativity
(Name at least three distinct viable plans; describe typical positions where two different moves are about equally
good; where a strong player would deviate from an obvious principle.)
## What a strategy book would say
(Five to eight principles a book written from strong play would contain, and for each a situation where it is wrong.)
{EXTRA_SECTION}
## Reference player and the value of information
(Which reference player the filters need and why; how the value of any information gained shows up for search.)
## Tracks served
(One line per track - creativity, learning, memory - with your honest rating 1-5 and the main reason; for memory,
say whether a long form exists.)
## Seat balance
## Why simple play loses
## Closest existing games and how this differs
## Determinization sampler
## Size estimate
(Decisions per game, branching factor, distinct action ids, playout cost, tokens of one full game record.)
## Risks
## Mechanics tags
