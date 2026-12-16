# membench: game plan (draft, 15 Dec 2026)

*No membench game is implemented yet. This plan lists what could seed the benchmark and drafts the
prompt for a dedicated design batch (not run). Memory-dependence numbers for the existing games are
in `MEMDEP_RESULTS.md`.*

## 1. What a membench game needs (short version of SPEC.md §3)

* ≥ 150 decisions or ≥ 3 rounds with carry-over, history ≥ 16k tokens at the last move.
* Facts that appear once and then disappear from the position (peeks, reveals then re-hidden, opponent
  choices that betray their holdings, cards that are used up), needed many turns later.
* A `load` parameter (1–4) that scales the memory load: more items to track, longer delay between
  seeing and using, more rounds on the same hidden layout.
* Still a strategic game: skill must matter at full memory (scbench filters a, b, f).

Today's games are far too short for this: a whole Monsoon Ropewalk or Homing Season history is
9–10k characters (≈ 2.5k tokens) over ~100 decisions; Lamplight Ledger is 3k characters. Even a
2–3× lengthening reaches only ~8k tokens, so every seed needs both more turns **and** a
multi-round structure, or a richer log (more events per turn).

## 2. Seeds from existing work

### 2.1 Implemented scbench games (can be lengthened)

| game (design) | memory hook (from the design's "what a player must remember") | MD(0) phase A | how to lengthen / `load` knob |
|---|---|---|---|
| **Monsoon Ropewalk** (cand_27) | own seeds' moving Sky positions, peeks, fallen clouds (gutter is face-down) | see results | more rounds (28 → 56/84) in "monsoon seasons" with the Sky persisting; more cloud types; longer Sky |
| **Homing Season** (cand_30) | which pigeons flew when, and when they return (away piles show sizes only) | see results | 6 → 12 seasons; homing delay 2 → 3–4 seasons (`load` = delay); more breeds |
| **Saros Seals** (cand_35) | own looks/scouts, Veil swap history, dawned cards (Past is face-down), opponent's spent looks | see results | 12 → 24 Days; a campaign of 3 calendars where the Past is reshuffled into the next calendar (counting carries over) |
| **Firn Line** (cand_47) | round-1 reveals once round 2 starts on a wiped board over the same glacier | not run | 2 → 4 rounds on the same glacier, bigger grid (`load` = rounds); the purest "seen once, needed much later" structure in the set |
| Waggle Toll (cand_24) | every scout result and announcement exists only in history | not run | longer row, scouting floor, two legs |
| Ferryman's Assay (cand_36) | revealed seals go face-down; values recoverable only from memory | not run | more goods, more rounds |
| Monsoon Forwards (cand_41) | spent pile is face-down; counting estates | not run | more contracts / cards |
| Tollwater Delta (cand_44) | rival's spent cards per channel | not run | more rounds, decks recycle |
| Lamplight Ledger (cand_01) | peeked face-down ring tiles, opponent ledger contents | see results | far too short (40 decisions); only as a small sanity game |

### 2.2 Unimplemented batch-3 designs with memory relevance 5

| design | why it fits membench | concern | how to lengthen |
|---|---|---|---|
| **Barker's Quarry** (cand_29) | shell game: Look results plus every touch (swap or feint) must be tracked; stones carry over between rounds. Implementability 5 | swap-or-feint is Mascarade-like (originality matters less here than in scbench) | more cups (8 → 12), more rounds; `load` = cups or rounds |
| **Tincture Relay** (cand_28) | peek-and-swap wall plus a chute that drops revealed ingredients back into known jars later: exactly "shown once, needed later" | rejected in scbench as a Lamplight Ledger relative; irrelevant if Lamplight is not in membench | 2 legs → 4 legs, larger wall |
| **Wreck Almanac** (cand_25) | late claims rest on 5–10 private comparison results gathered over 20+ turns | thin interaction; 36 "Sound" pairs need factoring | bigger permutation, several wrecks in sequence |
| **Tidewatch Manifest** (cand_33) | every manifest pair, wrong challenges and lamp sightings are history-only; counting decides | short | more crates, two voyages |
| Umbra Vintage (cand_26) | private tastes and public surveys over a hidden grid | heavy arithmetic, 83 ids | – (low priority) |

### 2.3 Suggested order

1. **Run filter (g) on all implemented batch-3 games** (cheap, uses `membench.memdep`), to pick the
   seeds with real memory dependence rather than claimed dependence.
2. Lengthen the 3–4 best (likely Firn Line, Homing Season, Monsoon Ropewalk, Saros Seals) with a
   `load` parameter, as separate membench modules (`membench/games/…`), leaving scbench untouched.
3. Implement Barker's Quarry and Tincture Relay (both simple, memory 5).
4. Run the dedicated design batch below for new long-form designs.

## 3. Draft designer prompt for a membench design batch (not run)

Based on the scbench batch-3 prompt (`designs/prompts_batch3/`), with the length, memory and
`load` requirements made central. One independent session per inspiration seed and mechanic family,
as before; a separate judge scores memory relevance, long-range dependence and depth.

```text
SYSTEM: You are an expert board-game designer and game theorist. You design deep, ORIGINAL
two-player games for AI research.

USER:
Design ONE new two-player strategy game for a benchmark of LONG-TERM MEMORY in AI players.

WHAT THIS BENCHMARK MEASURES (design for it)
AI players get the rules, the current position and the full game history as text. Memory methods
then shrink that history (truncation, compression, forgetting). A game is valuable here only if
GOOD PLAY LATE IN THE GAME DEPENDS ON FACTS THAT APPEARED ONCE, MUCH EARLIER, AND ARE NOT VISIBLE IN
THE CURRENT POSITION: things seen once and then hidden again, the opponent's past choices that reveal
what they hold or plan, items that are used up and must be counted, a hidden layout that is replayed
in a later round on a wiped board. If the current position tells a player everything they need, or
if only the last few turns matter, the game is useless here.
It must still be a STRATEGIC game, not a recall quiz: remembering is only worth points when it
changes the right decision, and a player with perfect memory but poor judgement must still lose to a
strong player.

HARD REQUIREMENTS
1. Two players, zero-sum (draws allowed but rare), finite (state the bound), discrete actions.
2. LONG: 150-400 total decisions, or 3-6 rounds (legs, seasons, voyages) of 40-100 decisions whose
   hidden information or knowledge CARRIES OVER between rounds. Every decision must still matter:
   no filler turns.
3. EACH player has hidden information. Information is uncovered gradually by play.
4. Chance mainly decides WHAT PLAYERS KNOW, not WHO WINS. A much stronger player wins most games.
5. A MEMORY LOAD PARAMETER `load` (1 = light, 4 = heavy) that scales how much must be remembered,
   e.g. number of tracked items, delay between seeing and using, number of rounds on the same hidden
   layout, without changing the core rules. Describe exactly what each level changes.
6. The current position shown to players contains only what is physically visible on the table
   plus the player's own current private items. No running tallies of things that were revealed and
   then hidden. Say explicitly what the position does NOT show.
7. Rules fit on one page (<= 500 words for the rules section).
8. STRUCTURALLY ORIGINAL: not a reskin of a known game (forbidden families as before: poker and
   betting games, Liar's Dice, Goofspiel, Stratego, Battleship, Mastermind, Clue, Kriegspiel, Hanabi,
   Coup, Love Letter, Skull, Lost Cities, trick-taking, Nim-likes, mancala, RPS variants, blotto;
   also Concentration/Memory as the core loop). Name the closest existing game and the difference.

IMPLEMENTATION CONSTRAINTS (OpenSpiel; a Monte-Carlo search agent must be able to play it)
- At most ~150 distinct action ids; each decision 2-25 legal options (factor bigger choices into
  consecutive decisions).
- Precise setup, turn structure, legal actions, information each player observes, scoring, end.
- Hidden information must be samplable from a player's observations (describe a sampler).
- Each observation should be a short event line ("Round 7: you look at cup 3 and see Opal").

INSPIRATION SEED: "<seed>"
REQUIRED CORE MECHANIC FAMILY: <family>

LESSONS FROM EARLIER BATCHES (avoid)
- Luck-dominated endings (one big final reveal decides); seat imbalance (last-mover advantages);
  greedy one-move play keeping pace with deep search; ping-pong loops; tie-breaks deciding many games.
- Memory that does not matter in practice: designs often CLAIM memory relevance; we will measure it
  by pitting a search player that remembers everything against the same player that remembers only
  the present position. Make sure the forgetful player would lose clearly, and that it would ALSO
  lose against a player who remembers only the last few turns (the needed facts must be OLD).
- Memory that is trivially re-derivable: if a fact can be re-observed cheaply (re-peek for free),
  forgetting costs nothing.

OUTPUT FORMAT (markdown, exactly these sections)
# <Game name>
## Pitch (2 sentences)
## Components
## Rules
## Memory load parameter
(What load = 1, 2, 3, 4 change; expected decisions and history length at each level.)
## Hidden information and chance
## Why it is strategically deep
## What a player must remember
(Concrete list of history facts that matter later; for each: when it typically appears, when it is
typically used (how many turns later), and roughly what forgetting it costs. State what the current
position does NOT show.)
## Closest existing game and how this differs
## Determinization sampler
## Size estimate
(Decisions per game at each load, branching factor, distinct action ids, events per turn.)
## Mechanics tags
```

Suggested mechanic families for ~20–30 designers (2 seeds each): multi-round campaign on a fixed
hidden layout; shell-game tracking; counting a used-up deck across legs; delayed return / homing;
programmed queues that drain later; deduction races with history-only clues; hidden economies with
reconstructable budgets; trading with face-down settlement; network building over hidden terrain
across rounds; asymmetric hider/seeker with a long trail.
