SYSTEM: You are an expert board-game designer and game theorist. You design deep, ORIGINAL two-player games for AI research. Work alone: do not use tools, do not read or write files, do not publish, post or upload anything anywhere. Reply with the design document only.

USER:
Design ONE new two-player strategy game for the MEMORY track of an AI benchmark.

THIS IS A FORCED-REVEAL GAME. Its heart: on (almost) every turn a player MUST choose some of their own hidden
information to show (e.g. one card from hand, one attribute of one item). The player must later remember what
the opponent showed, what it showed itself, and the situation at the time (what else was known, what was in hand
then, what the reveal enabled), which a plain list of revealed facts loses. The choice of what to reveal must be
a real strategic decision with MECHANICAL consequences (the revealed item scores, enables or blocks something,
constrains later play), not only a signal.

REFERENCE-PLAYER LIMIT (design around it). Our strong players are IS-MCTS: they sample the opponent's hidden
items consistently with hard constraints (what was shown, outcomes) and then search as if those samples were
true. They therefore under-value concealment and do not ask "why did they show THAT card?". Prefer designs
where most of the skill of choosing a reveal comes from its mechanical effects and from hard constraints that
search does see, so the search reference still works. Say honestly how much skill lies in pure concealment or
signalling; if a lot, propose a small version that could be solved exactly (e.g. by CFR) or a trained player.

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
8. The forced reveal must be the core loop: at least ~70% of turns include a mandatory reveal chosen by the
   revealing player. Reveals are always truthful (no bluffing, no challenges). Show that 'reveal something
   harmless' is not always available: what is safe to reveal must change with the situation.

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

INSPIRATION SEED (use loosely or ignore): "port pilots + harbour master's questions"

REQUIRED CORE MECHANIC FAMILY: **forced true self-testimony from a menu**
Each turn a player must publicly make one TRUE statement about their own hidden holdings, chosen from a fixed menu of statement types (e.g. 'I hold no X', 'my highest is at least N', 'two of my items share a colour'). Statements are always true (no bluffing); the choice of which truth to give is the skill. Holdings change over time, so old statements are true only of the hand at that time. Not Waggle Toll (there the victim chooses between two leaks of a scout).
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
- Designed in batch 4 (do not repeat these core loops either):
  - Seedline: Breeders cross plants from a shared, growing pedigree and fill genotype orders by deducing hidden alleles from scattered phenotype and delivery results.
  - Sealwheel Quay: Clerks route crates to ports under a rotor cipher whose key is archived much later, contesting hidden delivery majorities.
  - Lamproom Inquest: Keepers log face-down cards with free testimony that coroner facts and custody timelines can later prove false at scheduled challenges.
  - Long Bore Post: Players push capsules into long hidden FIFO tubes and collect whatever was inserted hundreds of turns earlier.
  - Weighbridge Night: Porters set public swap and hidden-weight comparator junctions on rows of identical crates and track their own crates to their stalls.
  - Muslin Wheel: Dyers privately experiment on a ring of vats with hidden seasonal hue permutations and race to fill colour orders.
  - Slackwater Timetable: Two hidden ferry queues with different periods recycle forever while players plant ferries and book tides they remember as rich.
  - Canker & Comb: Beekeepers harvest and tend an orchard whose hidden rot and strains evolve by public rules, projecting old window counts forward.
  - Tell Season: Archaeologists bury finds on shared stacks where a hidden Seal claims every later layer above it until a calendar digs the site.
  - Bonded Relay: Hidden-value crates crawl along a clocked road, glimpsed by customs and secretly tampered with, before a sealing race at the Yard.
  - Writ & Tithe: Factors sign public crate contracts, fill them secretly, and audit each other's old crates from reconstructed goods flows.
  - Hagmoss: Two hidden poaching gangs cache pelts on a moor and raid each other's caches by reconstructing walks from anonymous, overwritten footprints.
  - Millrace Writs: Players price cut-and-choose forward writs on hidden sacks flowing through silos of different lengths, using old sum reports.
  - Turncoat Annals: Archivists draft relational letters from scribes who secretly turn to a consistent forgery mid-game and race to date events across editions.
  - Belated Salon: Curators layer paintings on shared walls while secretly seating critics who judge a chosen past epoch of the hanging history.
  - Lantern Cant: Smugglers land hidden crates in coves via signals under a secret arithmetic key that the rival cutter gradually decodes.
  - Hearsay Hustings: Candidates plant tales and slurs that relay through a village network, with votes depending on who told whom, in what order, and whom villagers distrust.
  - Turncoat Chancery: Spymasters endorse petitions under secret, changing, often situational mandates and later unmask the opponent's old cables.
  - Leat Assize: Millers dig or draw from hidden shared leats watched by noisy pair gauges whose old noise slips are later unsealed to support petitions against deficits.
  - Bellpit Firing: Founders pour hidden-cure bells into kilns on hidden, tamperable cyclic firing schedules and time strikes to lift or capture them.
  - Chartwire: Brokers buy, resell and audit survey dossiers from partly crooked couriers, then price land contracts with take-or-give quotes.
  - Harbour Cant: Traders deliver hidden goods to stalls named in a drifting pidgin lexicon, inferring meanings and the rival's cargo majorities from market traffic.
  - Dead Letter Rack: Players force-exchange sealed letters and bury them in a deterministic rack queue while a coach delivers one town per round.
  - Spurious Hands: Auction-house players judge provenance chains against a hidden ledger of forgery dates, with later registry verdicts naming long-archived lots.
  - Night Dial: Observatories turn star cards into public instruments, secret dial-timed journal logs or hidden patron commissions.
  - Crevasse & Splay: Farmers claim delta plots and hide levees of unknown height while a deterministic flood cascade redirects water and deposits silt.
  - Catchnet: Sorters hang hidden letter pouches that drop wherever the opponent stops a shared mail train, so each move sets the rival's delivery window.
  - Heartnote: Perfumers layer drafted vials into flacons and claim overlapping public or secret accords on shared decaying ladders.
  - Fogbar Pilots: Pilot cutters push through fog toward ships whose depth is the sum of both players' hidden tiles, and the deepest cutter not overshooting wins the fee.
  - Floodbell: Players haul secretly valued relics up a narrowing flooding tower while a Ringer raids or guards, with snares punishing raids.
- Long forms being built for the memory track: Firn Line (hidden grades of many glacier sections revisited every S rounds) and Waggle Toll (blocks of face-down meadows revisited on a staggered schedule, Sum/Gap announcements chosen by the victim).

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
## Forced reveal: what the choice does
(What each reveal does mechanically; why the safest reveal is not always available; what a reveal tells the
opponent through hard constraints, and what only through 'why that one?' inference.)
## Reference player
(Can IS-MCTS value the choice of reveal here? Which part of the skill is visible to search and which is pure
concealment or signalling (estimate a share). If search is not enough: describe a small version solvable by CFR
(state its size in information sets) or a training approach. Say whether the memory filters can still be run
with search.)
## Seat balance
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
