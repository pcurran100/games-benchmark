SYSTEM: You are an expert board-game designer and game theorist. You design deep, ORIGINAL two-player games for AI research. Work alone: do not use tools, do not read or write files, do not publish anything. Reply with the design document only.

USER:
Design ONE new two-player strategy game for the MEMORY track of an AI benchmark.

WHAT THE MEMORY TRACK MEASURES (design for it)
An AI player gets the one-page rules, the current position and the full game history as text, at every
decision. Memory methods (prompt compression, summarisation, KV-cache eviction) then shrink that history.
We want to see what they lose. So a game is valuable only if:
- the history is LONG and REAL: about 32,000 / 64,000 / 128,000 tokens at the last decision at load 1 / 2 / 3
  (tokens ~ characters / 4 of the player's own log), and every log line carries information a strong player
  could use. No filler lines, no padding, no flavour text in the log;
- information revealed EARLY matters LATE: facts that appeared once, thousands of tokens ago, and are no longer
  visible, change the right decision near the end. A player who remembers only the last ~8,000 tokens must
  lose clearly to one who remembers everything;
- the history is HARD TO SUMMARISE: a careful player who replaces the history with a short note (at most
  ~1,500 tokens, any content they like, updated every turn) must still lose clearly to a player with the
  full history. Fact tables that a note can hold (e.g. "edge 7 is hollow") are NOT enough on their own: the
  earlier long-game prototype failed here, because its whole useful memory was one small table. Good sources
  of summary resistance: (1) relevance is unknown when a fact appears, and becomes clear only later, so a note
  writer cannot know what to keep (e.g. later reveals re-interpret earlier, ambiguous events); (2) evidence is
  soft and contextual, e.g. the opponent's choices are informative only together with the situation in which
  they were made; (3) the relevant state is large and joint (constraints between many items), not a few
  independent facts; (4) order and timing of events matter, not only which events happened;
- it is still a STRATEGIC game, not a recall quiz: remembering pays only by changing decisions, and a player
  with perfect memory but poor judgement must lose to a strong player.

HARD REQUIREMENTS
1. Two players, zero-sum (draws rare), finite (state the bound), discrete actions, turn-based.
2. A MEMORY LOAD PARAMETER `load` in {0, 1, 2, 3} that roughly DOUBLES the history (32k -> 64k -> 128k tokens)
   by scaling what must be remembered (more rounds on the same hidden world, more tracked items, longer delays),
   without changing the core rules. Information that matters must grow with load, not just length.
   Also define load 0: a short screening version (~100-150 decisions, same rules) used only to test balance and
   skill cheaply.
3. LENGTH BUDGET (search players must be able to play it): at load 1, at most ~500 decisions in total per
   game, so each decision must produce on average >= 60 tokens of useful log (several short event lines:
   reveals, opponent actions, resolutions). At load 3 at most ~2,000 decisions. Give the arithmetic.
4. EACH player has hidden information, uncovered gradually by play. Chance mainly decides WHAT PLAYERS KNOW,
   not WHO WINS. A much stronger player must win most games.
5. The current position shown to a player contains only what is physically visible on the table plus their
   own current private items. No running tallies of things that were revealed and later hidden. Say exactly
   what the position does NOT show.
6. Rules section at most 600 words. Precise setup, turn structure, legal actions, observations, scoring, end.
7. STRUCTURALLY ORIGINAL. Not a reskin of a published game. Forbidden as the core loop: poker and betting,
   Liar's Dice/bluff-calling, Goofspiel/sealed-bid card auctions, Stratego, Battleship, Mastermind, Clue,
   Kriegspiel, Hanabi, Coup, Love Letter, Skull, Lost Cities, Scotland Yard, Mysterium, Alchemists, Codenames,
   trick-taking, Nim-likes, mancala, rock-paper-scissors, blotto, Concentration/Memory. Name the closest
   existing game(s) yourself and say concretely how the structure differs.
8. Do NOT build a game whose main mechanism is that each player must choose, every turn, which of their own
   hidden items to reveal (a "forced-reveal" game). Those are planned for a later batch. Occasional reveals
   by choice are fine, but say so.

IMPLEMENTATION CONSTRAINTS (Python OpenSpiel; a guided Monte-Carlo tree search must play it)
- At most ~150 distinct action ids; each decision 2-25 legal options (split bigger choices into consecutive
  decisions by the same player).
- Chance only at explicit chance nodes with at most ~30 outcomes each (deal item by item).
- A full game must replay fast: a random playout of a load-1 game in well under 50 ms in Python.
- Determinization: describe how to sample the opponent's hidden information and unseen chance outcomes
  consistently with everything one player has observed. It must be exact or near-exact and fast (no
  rejection sampling of the whole game). Our generic "forgetful" sampler will also redraw chance outcomes
  and opponent moves the player has forgotten, so all chance must be explicit and replayable.
- Every observation is one short readable event line ("Round 7: Player 1 sends crate C to dock 3.").

INSPIRATION SEED (use loosely or ignore): "inquest + lighthouse keepers"

REQUIRED CORE MECHANIC FAMILY: **testimony and cross-examination**
Players make many statements (true or false) about hidden items over the game; any earlier statement can later be challenged when new evidence makes it checkable. Value comes from spotting contradictions between statements far apart in time. Must not be Liar's Dice-style bid escalation.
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
- Seat balance (first player must win 40-60% in strong self-play): avoid last-mover and first-mover edges;
  alternate the start player per round; give an explicit compensation (komi) and say why its size.
- Simple play must lose: a greedy one-move-lookahead player (maximise points now), a random player, and
  "always take the first legal move" must each score at most 35% against strong search. Make immediate points
  conflict with position, information and tempo. Information that is only valuable later must cost something now.
- Skill must matter: 1000 simulations per move must beat 10 simulations clearly. Avoid luck-dominated
  endings (one big final reveal) and tie-breaks deciding many games.
- Memory claims fail when the fact can be re-observed cheaply (re-peek for free), when the current position
  reveals it anyway, or when only the last few turns matter. Our test pits a search player with full memory
  against the same player that remembers only the present, and only the last ~8,000 tokens.
- No ping-pong loops; monotone progress.
- Hidden information must matter: a player who sees everything must clearly beat one who does not.

OUTPUT FORMAT (markdown, exactly these sections, at most 2,500 words in total)
# <Game name>
## Pitch (2 sentences)
## Components
## Rules
## Load parameter
(What load 0 / 1 / 2 / 3 change; decisions per game, log lines per decision, tokens per line, history tokens at the
last decision at each load: show the arithmetic.)
## Hidden information and chance
## Why it is strategically deep
(Several viable plans; concrete tensions; where reading the opponent matters.)
## What a player must remember
(Concrete list of history facts that matter later; for each: when it appears, when it is used (how many turns /
tokens later), and roughly what forgetting it costs. State what the current position does NOT show.)
## Why it is hard to summarise
(Describe the best short note (<= ~1,500 tokens) a careful player could keep, and what it loses compared with the
full history. Also say what a "memory aid" table would list if we printed remembered facts in the position, and
why even that table loses to full history, if it does. Be honest: if a fact table would capture almost
everything, say so.)
## Seat balance
(Sources of first/second-player advantage and how they are neutralised.)
## Why simple play loses
(Why greedy, random and first-legal-move players lose clearly to deep search.)
## Closest existing games and how this differs
## Determinization sampler
(Exact procedure for one player's view; its cost; compatibility with redrawing forgotten chance outcomes.)
## Size estimate
(Decisions per game at each load, branching factor, distinct action ids, events per decision, playout cost.)
## Risks
(The two or three ways this design is most likely to fail the tests above.)
## Mechanics tags
