SYSTEM: You are an expert board-game designer and game theorist. You design deep, ORIGINAL two-player games for AI research. Work alone: do not use tools, do not read or write files, do not publish, post or upload anything anywhere. Reply with the design document only.

USER:
Design ONE new two-player strategy game for an AI benchmark. It must serve SEVERAL tracks at once: it is led by
the MEMORY track, but the same rules must also make a good CREATIVITY game and a good LEARNING game.

THIS DESIGN MUST HAVE MARKET DYNAMICS AT ITS HEART: prices moved by both players' actions, auctions or bidding
against hidden valuations, speculation on future prices, pricing of information, inventories and settlement
(use those that fit). Be honest about the structural limits of a two-player zero-sum market: there are no gains
from trade between the two players, so every trade between them is a transfer that one side expects to win
(it needs private information or different positions); a third side can only be simulated non-player supply or
demand driven by PUBLIC rules (allowed, but it must create decisions and memory, not filler log lines); prices
must not collapse into one obvious equilibrium. IMPORTANT for our reference players: they treat the opponent's
past choices (including its bids) as uninformative about its hidden items, so memory value must come from HARD
constraints a market produces mechanically (fills against hidden orders, prices set by public rules from hidden
states, settlements, drop-out points that the rules make binding), not from reading the opponent's bids. A
market history (prices, fills, positions, settlements) can be a rich, hard-to-summarise log if many facts in it
stay relevant and are re-interpreted later.

THE BENCHMARK'S THREE TRACKS
AI players get the one-page rules, the current position and the game history as text, at every decision.
- MEMORY: memory methods (prompt compression, summarisation, KV-cache eviction) shrink the history; we measure
  what they lose. Needs long, real, hard-to-summarise histories.
- CREATIVITY: does the player use a strategy book (written later from strong self-play) well, notice bad advice
  and find moves clearly better than the book's? Needs many positions where SEVERAL DIFFERENT moves are about
  equally good because they pursue different plans, and a book that is meaningful but beatable.
- LEARNING: how quickly does the player IMPROVE over a series of games (score per game, games to reach a level,
  tokens spent), and do carried records of its earlier games (or notes, or compressed records) help it improve
  faster? Needs a real skill curve, lessons that transfer from one deal to the next and evidence of those lessons
  visible in game records; one part is exploiting a fixed opponent habit visible in its records.
Your game is played at memory loads 1-3 (long) for the memory track and at load 0 (short, ~100-150 decisions,
same rules) for the creativity and learning tracks. Load 0 must therefore be a complete, deep game in its own
right, not just a screening toy.

WHAT THE MEMORY TRACK NEEDS (the lead requirement)
- the history is LONG and REAL: about 32,000 / 64,000 / 128,000 tokens at the last decision at load 1 / 2 / 3
  (tokens of a real tokenizer; chars/4 UNDER-counts digit-heavy logs by ~1.7-2.2x in our measured games, so plan
  in words, not digit strings), and every log line carries information a strong player could use. No filler, no
  padding, no flavour text in the log. CHANCE-GENERATED LOG LINES (draws, arrivals, weather, simulated demand)
  MUST BE AT MOST ~50% OF THE LOG'S TOKENS; the rest records the players' own actions and their consequences.
- information revealed EARLY matters LATE: facts that appeared once, thousands of tokens ago, and are no longer
  visible, change the right decision near the end. A player who remembers only the last ~8,000 tokens must lose
  clearly to one who remembers everything.
- HARD TO SUMMARISE ALREADY AT LOAD 1 (32k): a player holding the best possible ~1,000-token note (updated every
  turn by a perfect summariser that knows the rules and the public schedule) must still lose clearly to a player
  with the full history. Measured lesson: in our first two long games a LOSSLESS decision-sufficient summary was
  only ~3% of the history (~1k tokens at 32k), so they were easy to summarise. In earlier batches almost every
  design was judged note-compressible at load 1, because its useful memory was a small current-state table
  (queue contents, recipe tables, residual sums, counts) or a per-entry verdict table.
- REQUIRED: a BITS-BASED estimate of the NON-DERIVABLE record at load 1: the number of bits of history that a
  perfect player still needs at the end and that cannot be recomputed from the current position or public rules.
  Target >= ~15 kbit at load 1 (and growing with load). Count it honestly (items x facts per item x bits per fact,
  minus everything derivable or irrelevant); compare it with the ~1,000-token note (~5-8 kbit at best with dense
  coding).
- REQUIRED: QUESTIONS DRAWN AT THE TIME THEY ARE ASKED from a COMBINATORIAL space, or depending on state written
  later. "A writ cites entry #n" is NOT enough: a per-entry verdict table answers it. Good: a late chance event
  draws a predicate over several attributes of the raw log (who, what, where, when, at what price, in what
  order) whose combination could not be anticipated, so no precomputed table of answers is small; or the meaning
  of an old event depends on later actions. Show why the number of possible questions is too large to pre-answer.
- REQUIRED: memory informs AT LEAST TWO DIFFERENT KINDS OF DECISION (e.g. what to bid AND where to move; which
  claim to file AND which item to keep), not one cheap binary call.
- it is still a STRATEGIC game, not a recall quiz: a player with perfect memory but poor judgement loses to a
  strong player.

WHAT MADE PREVIOUS DESIGNS WORK / FAIL
- Worked: late reference to ARBITRARY OLD RAW events whose relevance was unknown when logged; joint hidden state
  where each observation constrains several hidden items at once, so later observations re-interpret earlier ones.
- Failed: memory value only through "soft evidence" in the opponent's choices (our reference players sample the
  opponent's hidden information with a UNIFORM opponent-policy model and cannot see it; hard constraints from
  reveals, outcomes, prices paid and chance are fine); concealment-only skill (an honest strategy makes memory
  irrelevant); cheap re-observation (cap it); heavy samplers; size-only summary defences ("the ledger is 3x the
  note"); one homogeneous "chance writ cites entry #n" device.

REFERENCE PLAYER: SEARCH MUST BE ABLE TO PLAY WELL (important, measured)
Our strong players are guided IS-MCTS: they sample the hidden information consistently with hard constraints
and then search as if the sample were true. Measured consequence: in games where players PAY FOR INFORMATION
(enquiries, surveys, peeks), the search cannot credit the information (inside a sampled world the answer is
already fixed), so a greedy one-move player kept pace with it and filter (b) failed in three of four built
memory games. Therefore: prefer designs where information arrives as a BY-PRODUCT of actions that have their own
mechanical value (a trade that also reveals, a move that also observes), or where knowing something changes a
LATER MECHANICAL OUTCOME the search does see (denial of the opponent, a position that only a well-informed player
can occupy). If information-buying moves are central, say exactly how their value appears within one game so a
search can see it, and if it cannot, flag that the design needs a better reference player. Concealment and
signalling skill is also invisible to search; say how much of the skill lies there.

HARD REQUIREMENTS
1. Two players, zero-sum (draws rare), finite (state the bound), discrete actions, turn-based.
2. A MEMORY LOAD PARAMETER `load` in {0, 1, 2, 3}; loads 1-3 roughly double the history (32k -> 64k -> 128k
   tokens) by scaling what must be remembered (more rounds on the same hidden world, more tracked items, longer
   delays) without changing the core rules. Information that matters must grow with load, not just length.
   Load 0 (~100-150 decisions) is the creativity/learning game.
3. LENGTH BUDGET: at load 1 at most ~500 decisions per game, so each decision produces on average >= 60 tokens of
   useful log; at load 3 at most ~2,000 decisions. Give the arithmetic, and the share of chance-generated tokens.
4. EACH player has hidden information, uncovered gradually by play. Chance mainly decides WHAT PLAYERS KNOW, not
   WHO WINS. A much stronger player must win most games.
5. The current position shown to a player contains only what is physically visible on the table plus their own
   current private items. No running tallies of things revealed and later hidden. Say what it does NOT show.
6. Rules section at most 650 words. Precise setup, turn structure, legal actions, observations, scoring, end.
   No self-contradictory rule text.
7. STRUCTURALLY ORIGINAL. Not a reskin or recreation of a published game. Forbidden as the core loop: poker and
   betting, Liar's Dice/bluff-calling, Goofspiel/sealed-bid card auctions, Stratego, Battleship, Mastermind,
   Clue/Cluedo, Kriegspiel, Hanabi, Coup, Love Letter, Skull, Lost Cities, Scotland Yard, Mysterium,
   Alchemists, Codenames, trick-taking, Nim-likes, mancala, rock-paper-scissors, blotto, Concentration/Memory,
   Go Fish; for market designs also Modern Art, Ra, Power Grid's auction, High Society, For Sale, Stockpile,
   Acquire, Container, Wall Street-style stock games. Name the closest existing game(s) yourself and say
   concretely how the structure differs. Check your core loop against the games already designed for this
   benchmark (below) and say why it is not a repeat.
8. Do not build a pure negotiation game or a circulating-debt game (earlier failures). Occasional reveals by
   choice are fine; a game whose main loop is "every turn choose which of your own hidden items to reveal" is
   not wanted here (designed in batch 5).

IMPLEMENTATION CONSTRAINTS (Python OpenSpiel; a guided Monte-Carlo tree search must play it)
- At most ~150 distinct action ids; each decision 2-25 legal options (split bigger choices, e.g. a price, into
  consecutive decisions by the same player).
- Chance only at explicit chance nodes with at most ~30 outcomes each (deal item by item).
- A random playout of a load-1 game well under 50 ms in Python; a load-0 game under 10 ms.
- Determinization: describe how to sample the opponent's hidden information and unseen chance outcomes
  consistently with everything one player has observed: exact, forward-filtering or factorised, and fast (no
  whole-game rejection sampling, no whole-history MCMC); estimate the cost per sample. A "forgetful" variant
  samples worlds consistent with only part of the history (only the present; only the last 8,000 tokens; only
  a 1,000-token summary), so all chance must be explicit and replayable and the sampler must work from a subset.
- Every observation is one short readable event line ("Round 7: Player 1 buys 2 salt at 9 from the quay.").

INSPIRATION SEED (use loosely or ignore): "salt roads + toll towns"

REQUIRED CORE MECHANIC FAMILY: **price footprints that spread and decay slowly across a network of linked markets**
Every trade shifts the local price, and the shift spreads to linked towns and decays over many rounds by public rules, so current prices are the sum of many old footprints, some made by hidden trades (only partly observed). Players hold hidden inventories along the network and need the old footprint history to predict where prices will be. Must not repeat Ferryman's Assay (price impact with hidden assay seals).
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
- Designed in batch 5 (do not repeat these core loops either):
  - Wickmark Muster: Players show a hand card each round that constrains sealed post plays, and random musters re-score an old round's sealed records against its forgotten targets.
  - Hoardwrit: Merchants pay for wares by showing coins they keep, feed the rival change, and face random writs proving they hoarded bigger coins on old turns.
  - Quillwort Hearings: Botanists must certify one trait of a held packet each turn, and hearings recall an old certification to strip implicated packets from vaults.
  - Lampblack Bond: Smugglers must open one of their crates each turn to move it toward the docks while customs audits who stood in a lantern's light on old turns.
  - Quill & Docket: Each shown card moves a quill around a ring of parcels, nudges a price and files a registry entry that random hearings later rule on against today's price.
  - Pilot's Oath: Pilots must swear a true statement about their hold each turn, moving a shared tariff, and later face recalls on old holds and sealed crates.
  - Bellman's Backlog: Printers queue notices that are cried four turns later into wards, and random dockets let players indict or vouch for old cries judged against secret truths.
  - Waystone Vigil: Pilgrim bands walk dealt itineraries and must reveal one step per turn, as a future vow or as testimony about a random old round.
  - Ransom Assize: Houses swap hooded hostage blocks, must unhood one received hostage, and random writs score old crossings by who holds most of their members now.
  - Tradewind Signal Book: Merchants act only by hoisting flag cards whose suit, port and value set the action, and Customs re-flies arbitrary old hoists as echoes.
  - Gatherline: Glassblowers must extend one chain with a piece sharing counted attributes, while random Recalls of old links score answerers and discredit makers.
  - Stackroom Slips: Librarians show one attribute of a book each turn and shelve it at a chosen depth, while slips ask attributes of books shown, drawn or adjacent on old turns.
  - Brinebill: Salt factors trade face-down slabs, receipts and bills whose values settle later through a hidden dryness chain, assays and a court.
  - Tallyford Moot: Kingdoms alternate raider and warden roles while a growing ledger of tallies, sworn on by random oaths, is fought over at periodic Moots.
  - Stainwater: Survey guilds place stations over a hidden drainage forest probed by dye and rain, with a court re-running random old water events.
  - Reprise Cellar: Perfumers blend owner-known stocks in shared seeping vats and submit flacons to salons that often reprise an arbitrary old vat state.
  - Moot Roll: Reeves rule on grievances that join a hidden roll of precedents, and random appeals re-hear old cases under today's law with citation cascades.
  - Tallyrot: Clerks lay notched sticks on a torus, readings report old time-slice line sums, and chosen rot deletes whole old slices.
  - Plumbline Chapter: Masons build stepped walls of stones whose hidden faces were glimpsed once, and warrants named by lay turn can collapse cones.
  - Touchbook: Composers append bell leaves to a shared peal and score when new stretches echo old ones, with muffled leaves and chance citations.
  - Usance Fair: Moneylenders trade notes with hidden shortfalls whose numbered endorsement chains decide recourse and random rescission writs.
  - Grudgesong: Chieftains court clans with open or cloaked deeds while a Bard sings random old verses judged by order-dependent rules of betrayal and forgiveness.
  - Vizard Ball: Masked players act anonymously among footmen at a ball, fighting rose majorities while a guest book attributes random old moves.
  - Scionwood Fair: Orchardists plant hidden scions in shared rows, and Fairs crop or levy trees by what a random old season's bee flights produced.
  - Stewards' Reel: Stables station hidden-aptitude runners at courses whose going they work, while stewards re-run random old heats under current going and owners.
  - Crossways Almanac: Augurs pledge on chance omens comparing traffic in an old anchor frost and steer pilgrims through a crossing to make omens hold or break.
  - Brackwater Almanac: Fishers set nets on an estuary whose hidden species landings stay fixed across a match, so earlier games' logs become an almanac.
  - Strikework: Clockmakers hang face-down hammers on a dial whose hidden jumps drive escalating strike chains.
  - Gangplank Marks: Card sharps contest face-down purses with chip majorities, where glances, sits and retreats leak exploitable tells.
  - Pairing Night: Club captains field hidden-strength members through a defender/challenger pairing protocol over six years of escalating stakes.
  - Robbing Moon: Beekeepers fill face-down hives with nectar and hidden Stings, then harvest or rob across a calendar of Flow, Mild and Dearth months.
  - Hutbook Season: Mountain guides race rope teams to summit flags under a split, privately known weather schedule across graded difficulty levels.
  - Provine: Winegrowers share a terraced hillside, building climbable walls, planting hidden cuttings and layering vines across three generations.
  - Wrecklight Watch: Keepers place face-down typed lamps on a 4x4 archipelago whose propagated light scores coasts at scheduled Watches and powers captures.
  - Kilnwharf: Works-masters feed cubes through three hidden linked conversion chains and race goods onto barges with descending slot values.
  - Borrowed Guides: Expeditions claim hidden relic objectives by gathering combinations of four shared, stamina-limited guides on map sites.
- Long forms being built for the memory track: Firn Line (hidden grades of many glacier sections revisited every S rounds) and Waggle Toll (blocks of face-down meadows revisited on a staggered schedule, Sum/Gap announcements chosen by the victim).

LESSONS FROM 35 IMPLEMENTED GAMES
- Seat balance (first player wins 40-60% in strong self-play): alternate the start player per round; explicit
  compensation (komi) with its size argued; no fixed last mover.
- Simple play must lose: a greedy one-move-lookahead player (maximise points now, using the posterior over hidden
  information), a random player and "always first legal move" must each score <= 35% against strong search. Make
  immediate points conflict with position, information and tempo.
- Skill must matter: 1000 simulations per move must beat 10 clearly; strength ladder random -> strong >= 400 Elo.
  Avoid luck-dominated endings, one big final reveal, tie-breaks deciding many games.
- Room for creativity was the most common failure: in many games 70-80% of positions offered one obvious move.
  We need >= 20% "open" positions (some move clearly bad AND >= 2 moves about equally good). Build in two or
  three viable plans that stay viable late.
- Memory claims fail when the fact can be re-observed cheaply, when the position reveals it, or when only the
  last few turns matter. Tests at load 1: full memory vs present-only >= 0.65, vs last ~8k tokens >= 0.60, vs
  the best 1,000-token summary >= 0.60.
- Hidden information must matter (seeing it must clearly help). No ping-pong loops; monotone progress.

OUTPUT FORMAT (markdown, exactly these sections, at most 3,000 words in total)
# <Game name>
## Pitch (2 sentences)
## Components
## Rules
## Load parameter
(What loads 0 / 1 / 2 / 3 change; decisions per game, log lines per decision, tokens per line, history tokens at
the last decision at each load, share of chance-generated tokens: show the arithmetic.)
## Hidden information and chance
## Market dynamics
(What sets and moves prices (both players' actions, any public demand or supply rule); hidden valuations;
auctions / speculation / pricing of information / inventories and settlement as used; why the market is not
filler; the structural limits of a two-player zero-sum market and how the design handles them; which market facts
are hard constraints a search sampler sees.)
## Why it is strategically deep
(Several viable plans; concrete tensions; where reading the opponent matters.)
## What a player must remember
(Concrete facts that matter later; when each appears and is used (how many tokens later); what forgetting costs;
the AT LEAST TWO kinds of decision memory informs; how rarely each hidden item can be re-observed; what the
current position does NOT show.)
## Questions drawn at use time
(How chance or the rules later ask questions about old raw events; the combinatorial space they are drawn from
and its size; why no precomputed table of answers or per-entry verdicts is small.)
## Non-derivable record and the 1,000-token note
(Bits estimate of the non-derivable record at loads 1 / 2 / 3, with the counting; why it is not a current-state
table maintainable line by line; the best ~1,000-token note at load 1, what it must drop and what that costs in
play. Be honest: if a table captures almost everything, say so.)
## Memory value under a uniform opponent model
(Which hard constraints carry the memory value when the opponent's past choices are treated as uninformative.)
## Reference player and the value of information
(Can guided IS-MCTS play this well? Where information is gained, and how its value shows up inside one game so
search sees it; share of skill in concealment/signalling; whether a better reference player is needed.)
## Creativity: competing plans and the strategy book
(At least three viable plans; typical positions where two different moves are about equally good; five
principles a strategy book would contain, each with a situation where it is wrong.)
## Learning: skill curve and records
(What a first-time player gets wrong and what it costs; the lessons 3-10 games teach and why they transfer across
deals; what a record of one load-0 game shows and its size in tokens (aim <= ~5,000); two fixed opponent habits
a scripted opponent could have, how they show in records and what exploiting them gains.)
## Tracks served
(One line per track - memory, creativity, learning - with your honest rating 1-5 and the main reason.)
## Seat balance
## Why simple play loses
(Including greedy with a correct posterior.)
## Closest existing games and how this differs
(Published games, and the games already designed for this benchmark.)
## Determinization sampler
(Exact procedure for one player's view and for a view from a subset of the history; cost per sample.)
## Size estimate
(Decisions per game at each load, branching factor, distinct action ids, events per decision, playout cost.)
## Risks
(The two or three ways this design is most likely to fail.)
## Mechanics tags
