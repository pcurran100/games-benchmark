SYSTEM: You are an expert board-game designer and game theorist. You design deep, ORIGINAL two-player games for AI research. Work alone: do not use tools, do not read or write files, do not publish, post or upload anything anywhere. Reply with the design document only.

USER:
Design ONE new two-player strategy game for the MEMORY track of an AI benchmark.
{FR_INTRO}
WHAT THE MEMORY TRACK MEASURES (design for it)
An AI player gets the one-page rules, the current position and the full game history as text, at every
decision. Memory methods (prompt compression, summarisation, KV-cache eviction) then shrink that history.
We want to see what they lose. So a game is valuable only if:
- the history is LONG and REAL: about 32,000 / 64,000 / 128,000 tokens at the last decision at load 1 / 2 / 3
  (tokens of a real tokenizer; chars/4 UNDER-counts digit-heavy logs by up to ~1.8x, so plan for words, not
  digit strings), and every log line carries information a strong player could use. No filler lines, no
  padding, no flavour text in the log;
- information revealed EARLY matters LATE: facts that appeared once, thousands of tokens ago, and are no longer
  visible, change the right decision near the end. A player who remembers only the last ~8,000 tokens must
  lose clearly to one who remembers everything;
- the history is HARD TO SUMMARISE ALREADY AT LOAD 1 (32k tokens): a careful player who replaces the history
  with the best possible note of ~1,000 tokens (any content, updated every turn, written by a perfect
  summariser that knows the rules and the public schedule) must still lose clearly to a player with the full
  history. Not only at loads 2-3: in the previous batch the reviewer judged almost every design note-compressible
  at load 1, and 9 of 10 rejected designs failed because "a small fact table replaces the history" (queue
  contents, recipe tables, residual sums, counts). Our earlier long prototype failed the same way.
- the facts that matter must be MANY, INTERACTING and LONG-LIVED: many distinct items whose facts stay relevant
  for most of the game, and whose meaning depends on each other (constraints between items, events that
  re-interpret earlier events, order and timing), so the decision-sufficient summary is large and is NOT a
  current-state table that can be updated incrementally line by line;
- it is still a STRATEGIC game, not a recall quiz: remembering pays only by changing decisions, and a player
  with perfect memory but poor judgement must lose to a strong player.

WHAT MADE THE BEST PREVIOUS DESIGNS WORK (follow these)
- A LATE-REFERENCE MECHANISM: chance or the rules later refer to an ARBITRARY OLD RAW EVENT that could not be
  known to matter when it was logged (e.g. a registry draws a random old lot and rules on it; a sealed noise
  slip from a random old season is unsealed and decides a petition). The note writer cannot know which raw
  details to keep, so it must keep everything or lose.
- Joint hidden state where each observation constrains several hidden items at once (a pedigree, a constraint
  network), so later observations change the meaning of earlier ones.
WHAT MADE THEM FAIL (avoid)
- Memory value that exists only through "soft evidence" in the opponent's choices. Our reference players
  sample the opponent's hidden information with a UNIFORM opponent-policy model, so they cannot see this
  evidence. Memory value must show even when the opponent's past choices are treated as uninformative about
  their hidden items (hard constraints from reveals, outcomes and chance are fine).
- Concealment-only skill: if an honest or no-hiding strategy makes the remembered evidence irrelevant, search
  players will play that way and memory stops mattering.
- Cheap re-observation: persistent hidden state that is publicly re-shown every turn or two lets the last few
  turns rebuild it. Cap re-observation (say how rarely each hidden item can be seen again).
- Heavy samplers (particle filters, loopy Gibbs, whole-game MCMC) that blow the time budget.
- Core loops that repeat an existing or batch-4 game (list below), including Homing Season-style recycling,
  Monsoon Forwards-style public contracts with hidden fulfilment and Wreck Almanac-style permutation deduction.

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
7. STRUCTURALLY ORIGINAL. Not a reskin or recreation of a published game. Forbidden as the core loop: poker and
   betting, Liar's Dice/bluff-calling, Goofspiel/sealed-bid card auctions, Stratego, Battleship, Mastermind,
   Clue/Cluedo (including "show one matching card to a suggestion"), Kriegspiel, Hanabi, Coup, Love Letter,
   Skull, Lost Cities, Scotland Yard, Mysterium, Alchemists, Codenames, trick-taking, Nim-likes, mancala,
   rock-paper-scissors, blotto, Concentration/Memory, Go Fish. Name the closest existing game(s) yourself and
   say concretely how the structure differs. Also check your core loop explicitly against the list of games
   already designed for this benchmark (below) and say why it is not a repeat.
8. {RULE8}

IMPLEMENTATION CONSTRAINTS (Python OpenSpiel; a guided Monte-Carlo tree search must play it)
- At most ~150 distinct action ids; each decision 2-25 legal options (split bigger choices into consecutive
  decisions by the same player).
- Chance only at explicit chance nodes with at most ~30 outcomes each (deal item by item).
- A full game must replay fast: a random playout of a load-1 game in well under 50 ms in Python.
- Determinization: describe how to sample the opponent's hidden information and unseen chance outcomes
  consistently with everything one player has observed. It must be exact, forward-filtering or factorised,
  and fast (no rejection sampling of the whole game, no whole-history MCMC); estimate its cost per sample.
  A "forgetful" player variant will also sample worlds consistent with only part of the history (only the
  present; only the last 8,000 tokens; only a 1,000-token summary), so all chance must be explicit and
  replayable and the sampler must work from a subset of the observations.
- Every observation is one short readable event line ("Round 7: Player 1 sends crate C to dock 3.").

INSPIRATION SEED (use loosely or ignore): "{SEED}"

REQUIRED CORE MECHANIC FAMILY: **{FAMILY}**
{FAMILY_DESC}
This family must be the heart of the game. It must still be original: no variant of a known game in this family.

{EXISTING}

LESSONS FROM 28 IMPLEMENTED GAMES (turned into rules; designs that broke them failed automatic tests)
- Seat balance (first player must win 40-60% in strong self-play): avoid last-mover and first-mover edges;
  alternate the start player per round; give an explicit compensation (komi) and say why its size.
- Simple play must lose: a greedy one-move-lookahead player (maximise points now), a random player, and
  "always take the first legal move" must each score at most 35% against strong search. Make immediate points
  conflict with position, information and tempo. Information that is only valuable later must cost something now.
- Skill must matter: 1000 simulations per move must beat 10 simulations clearly. Avoid luck-dominated
  endings (one big final reveal) and tie-breaks deciding many games.
- Memory claims fail when the fact can be re-observed cheaply, when the current position reveals it anyway,
  or when only the last few turns matter. Our tests pit a search player with full memory against the same
  player remembering only the present (>= 0.65 needed), only the last ~8,000 tokens (>= 0.60), and only the
  best 1,000-token summary (>= 0.60), all at load 1.
- No ping-pong loops; monotone progress.
- Hidden information must matter: a player who sees everything must clearly beat one who does not.

OUTPUT FORMAT (markdown, exactly these sections, at most 2,800 words in total)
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
tokens later), and roughly what forgetting it costs. State what the current position does NOT show. Say how
rarely each hidden item can be re-observed.)
## Late-reference mechanism
(How chance or the rules later refer to arbitrary old raw events; why their relevance cannot be known when logged.)
## Sufficient statistic and the 1,000-token note
(State the minimal decision-sufficient summary of the history at load 1 / 2 / 3 in tokens, and argue it exceeds
~3,000 tokens at load 1 and is not a current-state table maintainable incrementally. Describe the best ~1,000-token
note a perfect summariser would keep at load 1 (e.g. keeping the facts needed soonest), what it must drop, and how
much that costs in play. Say what a printed "memory aids" fact table would list and how it compares. Be honest: if
a table captures almost everything, say so.)
## Memory value under a uniform opponent model
(Why remembering pays even when the opponent's past choices are treated as uninformative about their hidden items;
which hard constraints carry the memory value.)
{FR_SECTIONS}## Seat balance
(Sources of first/second-player advantage and how they are neutralised.)
## Why simple play loses
(Why greedy, random and first-legal-move players lose clearly to deep search.)
## Closest existing games and how this differs
(Published games, and the games already designed for this benchmark.)
## Determinization sampler
(Exact procedure for one player's view and for a view from a subset of the history; cost per sample.)
## Size estimate
(Decisions per game at each load, branching factor, distinct action ids, events per decision, playout cost.)
## Risks
(The two or three ways this design is most likely to fail the tests above.)
## Mechanics tags
