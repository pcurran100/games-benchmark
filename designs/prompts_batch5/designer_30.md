SYSTEM: You are an expert board-game designer and game theorist. You design deep, ORIGINAL two-player games for AI research. Work alone: do not use tools, do not read or write files, do not publish, post or upload anything anywhere. Reply with the design document only.

USER:
Design ONE new two-player strategy game for the LEARNING track of an AI benchmark.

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
  transfer from one game to the next (not facts about one deal), and evidence of those lessons that is visible
  in game records. One part of the track is exploiting a fixed opponent: an opponent with a findable habit (bluffs
  too often, never gives up a lane, always saves its strongest piece, panics when behind) can be exploited for a
  clear gain once the habit is noticed in its records.
THIS DESIGN IS FOR THE LEARNING TRACK: a player must measurably improve over repeated games, and records of its earlier games must help it improve faster, while balanced play stays strong.

HARD REQUIREMENTS
1. Two players, zero-sum (draws rare), finite (state the bound), discrete actions, turn-based.
2. 40-150 total decisions per game. Every decision must matter.
3. EACH player has hidden information, uncovered gradually by play. Chance mainly decides WHAT PLAYERS KNOW, not
   WHO WINS. A much stronger player must win most games.
4. Rules section at most 500 words. Precise setup, turn structure, legal actions, observations, scoring, end.
5. STRUCTURALLY ORIGINAL. Not a reskin or recreation of a published game. Forbidden as the core loop: poker and
   betting, Liar's Dice/bluff-calling, Goofspiel/sealed-bid card auctions, Stratego, Battleship, Mastermind,
   Clue, Kriegspiel, Hanabi, Coup, Love Letter, Skull, Lost Cities, Scotland Yard, Codenames, trick-taking,
   Nim-likes, mancala, rock-paper-scissors, blotto, Concentration/Memory. Name the closest existing game(s)
   yourself and say concretely how the structure differs; also check your core loop against the list of games
   already designed for this benchmark (below).
6. The current position shown to a player contains only what is physically visible plus their own private items.

IMPLEMENTATION CONSTRAINTS (Python OpenSpiel; a guided Monte-Carlo tree search must play it)
- At most ~120 distinct action ids; each decision 2-25 legal options (split bigger choices into consecutive decisions).
- Chance only at explicit chance nodes with small outcome sets; hidden information samplable consistently with one
  player's observations (describe an exact or near-exact sampler; no whole-game rejection sampling).
- A random playout well under 10 ms in Python. Every observation is one short readable event line.

INSPIRATION SEED (use loosely or ignore): "chess clubs of two rival towns, one tournament per year"

REQUIRED CORE MECHANIC FAMILY: **escalating opponents across a match**
The game must support a ladder of opponents that change style or strength across a match (e.g. a habit that switches after game 3, or an opponent that adapts to the player's last game), so learning means noticing changes, not only fixed habits. Design the game so that such shifts are visible in records and matter.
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
- Opponent exploitation: only 3 of 11 earlier games let a player gain clearly (+0.13 to +0.17 in score) from knowing
  a fixed opponent habit; in the others every habit was either invisible in records or not worth exploiting.
- No ping-pong loops; avoid tie-breaks deciding many games.

OUTPUT FORMAT (markdown, exactly these sections, at most 2,400 words in total)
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
## Learnable structure and skill curve
(What a first-time player typically gets wrong and what it costs; the lessons 3-10 games teach; why they transfer from one deal to the next; what one record of a past game shows that teaches them, and the record's size in tokens (aim for at most ~4,000 tokens per game so several fit in a prompt); why the rules alone do not give the lessons away; how improvement would be measured (score per game against a fixed opponent, games to reach a level).)
## Exploitable opponent styles
(At least four plausible fixed habits a simple scripted opponent could have; for each: how it shows in game records, how a player who has noticed it exploits it, and roughly how much that gains. Also say why a balanced style is not itself exploitable by a fixed counter-strategy.)
## Seat balance
## Why simple play loses
## Closest existing games and how this differs
## Determinization sampler
## Size estimate
(Decisions per game, branching factor, distinct action ids, playout cost, tokens of one full game record.)
## Risks
## Mechanics tags
