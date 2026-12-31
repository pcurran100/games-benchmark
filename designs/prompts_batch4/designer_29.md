SYSTEM: You are an expert board-game designer and game theorist. You design deep, ORIGINAL two-player games for AI research. Work alone: do not use tools, do not read or write files, do not publish anything. Reply with the design document only.

USER:
Design ONE new two-player strategy game for the LEARNING track of an AI benchmark.

WHAT THE BENCHMARK MEASURES
AI players get the one-page rules, a strategy book (written later from strong self-play), the current position and
the game history as text, and choose moves. The suite has three tracks:
- CREATIVITY: does the player use a strategy book well, notice bad advice, and find moves clearly better than the
  book's? Needs games where, in many positions, SEVERAL DIFFERENT moves are about equally good because they pursue
  different plans, where a strategy book is meaningful (there are principles worth writing down) but can be beaten
  (good principles have exceptions a strong player spots).
- LEARNING: does the player improve over a match of several games against the SAME opponent, by reading that
  opponent's earlier games? Needs games where knowing the opponent's style pays a lot: an opponent with a fixed,
  findable habit (bluffs too often, never gives up a lane, always saves its strongest piece, panics when behind)
  can be exploited for a clear gain, and the habit is visible in game records.
THIS DESIGN IS FOR THE LEARNING TRACK: an opponent's habits must be findable in its game records and exploitable for a clear gain, while balanced play stays strong.

HARD REQUIREMENTS
1. Two players, zero-sum (draws rare), finite (state the bound), discrete actions, turn-based.
2. 40-150 total decisions per game. Every decision must matter.
3. EACH player has hidden information, uncovered gradually by play. Chance mainly decides WHAT PLAYERS KNOW, not
   WHO WINS. A much stronger player must win most games.
4. Rules section at most 500 words. Precise setup, turn structure, legal actions, observations, scoring, end.
5. STRUCTURALLY ORIGINAL. Not a reskin of a published game. Forbidden as the core loop: poker and betting,
   Liar's Dice/bluff-calling, Goofspiel/sealed-bid card auctions, Stratego, Battleship, Mastermind, Clue,
   Kriegspiel, Hanabi, Coup, Love Letter, Skull, Lost Cities, Scotland Yard, Codenames, trick-taking, Nim-likes,
   mancala, rock-paper-scissors, blotto, Concentration/Memory. Name the closest existing game(s) yourself and say
   concretely how the structure differs.
6. The current position shown to a player contains only what is physically visible plus their own private items.

IMPLEMENTATION CONSTRAINTS (Python OpenSpiel; a guided Monte-Carlo tree search must play it)
- At most ~120 distinct action ids; each decision 2-25 legal options (split bigger choices into consecutive decisions).
- Chance only at explicit chance nodes with small outcome sets; hidden information samplable consistently with one
  player's observations (describe an exact or near-exact sampler; no whole-game rejection sampling).
- A random playout well under 10 ms in Python. Every observation is one short readable event line.

INSPIRATION SEED (use loosely or ignore): "pilot boats + harbour fog"

REQUIRED CORE MECHANIC FAMILY: **repeated risk and bluff decisions with readable habits**
Many small hidden-information confrontations within one game, where an opponent's style (risk appetite, bluff rate, when it gives up) shows in the record and can be exploited for a clear gain; a balanced style must still be strong.
This family must be the heart of the game. It must still be original: no variant of a known game in this family.

ALREADY DESIGNED FOR THIS BENCHMARK (do not repeat their core loop):
- Turning Point: face-down flock bids on grounds; a jointly steered decaying pendulum decides which ground scores.
- Mirror Locks: shared barges in a canal of mirror-coupled water levels; secret barge+direction charters.
- Lamplight Ledger: shared rotating beam over a ring of face-down tiles; private peeks; swap into a secret ledger.
- Gaffer's Frontier: 5x5 tile laying face-up or hidden; colour groups scored by majority.
- Silt & Stargazers: fields flood in a hidden order; paid private surveys; timing harvests.
- Slag Ledger: engine building; falling metal prices; shared slag heap feeds both players' furnaces; forced loans.
- Ferryman's Assay: trading goods with price impact; hidden assay seals decide final values.
- Meridian Ledger: sliding sky-card market; secretly file cards as income or points; budget inference.
- Monsoon Ropewalk: players seed a shared draining hidden queue of clouds that rain on sheds.
- Saros Seals: stake claims about face-down cards dawning one per round; back/challenge; scouting; secret swaps.
- Tidepress: hidden number tiles set into a sliding window ahead of a reveal press; runs.
- Homing Season: fishing/capturing cards that vanish face-down for several seasons and then return.
- Lanternwalk: race with hidden hazard cards (Mille Bornes-like).
- Tollwater Delta: programmed action cards from identical public decks; card counting.
- Firn Line and Glacier March: claiming edges of a network over hidden terrain (firm/hollow), replayed over several rounds on the same hidden glacier; surveys and probes.
- Waggle Toll: deduction race over a hidden row; the victim chooses whether a scout leaks a sum or a gap.
- Index Fossil, Fogbound Peal, Switchyard Harvest, Cinder Stacks, Notch & Foil, Calving Season, Rumour Rose,
  Shelfmark (polyomino packing), Brimful (asymmetric exact-fill), Hock & Thaw (shared bust budget per lane),
  Ink and Interdict (open/blind drafting, plurality destroyed), Monsoon Forwards (public contracts, hidden fulfilment).
- Unimplemented but designed: Barker's Quarry (shell game with swap-or-feint), Tincture Relay (peek-and-swap wall
  with a chute), Wreck Almanac (pairwise-comparison deduction of a permutation), Tidewatch Manifest (two-way
  manifests with priced challenges), Umbra Vintage (line surveys over a hidden grid).

LESSONS FROM 28 IMPLEMENTED GAMES (turned into rules; designs that broke them failed automatic tests)
- Room for creativity was the most common failure: in many games ~70-80% of positions offered no real choice, or one
  obviously right move. We require at least 20% "open" positions: some move is clearly bad AND at least two moves are
  about equally good. Build in competing plans (two or three viable strategies, flexible timing, alternative routes
  to points) that stay viable deep into the game.
- Seat balance (first player must win 40-60% in strong self-play): alternate start player, explicit compensation.
- Simple play must lose: greedy one-move lookahead, random and "first legal move" must each score at most 35%
  against strong search.
- Skill depth: 1000 simulations must beat 10 clearly, and the strength ladder from random to strong search must span
  at least 400 Elo. Very short games and one big final reveal compress this range.
- Hidden information must matter: seeing the opponent's hidden information must clearly help.
- No ping-pong loops; avoid tie-breaks deciding many games.

OUTPUT FORMAT (markdown, exactly these sections, at most 2,200 words in total)
# <Game name>
## Pitch (2 sentences)
## Components
## Rules
## Hidden information and chance
## Why it is strategically deep
## Competing plans and room for creativity
(Name at least three distinct viable plans; describe typical positions where two different moves are about equally
good; where a strong player would deviate from an obvious principle.)
## What a strategy book would say
(Five to eight principles a book written from strong play would contain, and for each a situation where it is wrong.)
## Exploitable opponent styles
(At least four plausible fixed habits a simple scripted opponent could have; for each: how it shows in game records, how a player who has noticed it exploits it, and roughly how much that gains. Also say why a balanced style is not itself exploitable by a fixed counter-strategy.)
## Seat balance
## Why simple play loses
## Closest existing games and how this differs
## Determinization sampler
## Size estimate
(Decisions per game, branching factor, distinct action ids, playout cost.)
## Risks
## Mechanics tags
