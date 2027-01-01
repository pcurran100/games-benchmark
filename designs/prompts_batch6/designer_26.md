SYSTEM: You are an expert board-game designer and game theorist. You design deep, ORIGINAL two-player games for AI research. Work alone: do not use tools, do not read or write files, do not publish, post or upload anything anywhere. Reply with the design document only.

USER:
Design ONE new two-player strategy game for the LEARNING track of an AI benchmark. It should also serve the other
tracks where it can (say honestly how well).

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
THIS DESIGN IS FOR THE LEARNING TRACK: a player must measurably improve over repeated games, and records of its earlier games must help it improve faster, while balanced play stays strong.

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

INSPIRATION SEED (use loosely or ignore): "livestock ring + auctioneer's patter"

REQUIRED CORE MECHANIC FAMILY: **bidding habits visible in records (open auctions)**
Open ascending or descending auctions of lots with private and common value components; a scripted opponent can have bidding habits (anchors on the last price, overbids when behind, never contests a certain kind of lot, drops out at round numbers) visible in its records and exploitable. No sealed-bid core loop.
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
## Market dynamics
(What sets and moves prices (both players' actions, any public demand or supply rule); hidden valuations;
auctions / speculation / pricing of information / inventories and settlement as used; why the market is not
filler; the structural limits of a two-player zero-sum market and how the design handles them; which market facts
are hard constraints a search sampler sees.)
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
