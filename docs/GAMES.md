# scbench game catalogue

## v0.1 game set (15 Dec 2026)

Results with the guided reference player: `results/SUMMARY.md` §3. Each game has a strategy book in
`books/<game>/default.md` and one-page rules in `scbench/games/rules/<game>.md`.

| game | idea | decisions | status |
|---|---|---|---|
| Turning Point | face-down bids; a jointly steered pendulum decides which ground scores | 24 | passes all |
| Mirror Locks | shared barges in a canal of mirror-coupled water levels; secret charters | 24 | passes all (many draws) |
| Lamplight Ledger | swap tiles from a shared rotating ring into a secret ledger | 40 | passes all |
| Gaffer's Frontier | 5×5 tile laying, open or hidden; colour groups scored by majority | 40 | passes all |
| Silt & Stargazers | farm fields that flood in a hidden order | 28 | passes all |
| **Slag Ledger** (new) | engine building: cast ingots at falling prices onto shared slag heaps that feed everyone's furnaces; forced loans probe the rival's hidden hand | ~65 | passes all |
| Ferryman's Assay | trade five goods whose prices move; hidden assay seals (−4 to +3) decide each good's final value | 58 | passes all |
| Meridian Ledger | buy sky cards from a sliding market; secretly file each as income or points; rival's payments are the evidence | ~36 | passes all |
| Monsoon Ropewalk | hang hidden-value coils in five sheds; a partly-seen cloud deck decides which sheds get rained on | ~95 | passes all |
| **Saros Seals** (v2) | claim, back or challenge predictions about face-down sky cards dawning one per round; scout and secretly swap cards | 48 | passes all |
| Tidepress | hidden number tiles ahead of a reveal press; rising/falling runs | 20 | kept, flagged (skill depth 306 Elo) |

### Slag Ledger
**Pitch.** Two foundries cast ingots of four metals. Each cast sells at a price that falls as more of that
metal is sold, and every cast ingot goes onto a shared slag heap that feeds whoever has built furnaces for that
metal, the rival included. A player can force a loan of a metal out of the rival's hidden hand.
**A turn.** Mine (market or blind draws), Build a furnace, Cast a set, Borrow, Repay, or Discard down to the hand
limit. 44 turns.
**Hidden.** Hands; what was drawn blind. Every card going in or out of a hand is a log event, so tracking the
rival's hand is a memory task (the status shows only hand sizes).
**What makes it interesting.** Early furnaces compound (engine building), but every cast feeds the rival's
furnaces too; selling first beats falling prices; loans both gain cards and reveal information.
**Measured.** Skill 1.00, greedy 0.00, seat balance 0.43 (n=160), open positions 0.44, seer 0.69, Elo gap 918.
**Closest known games.** Jaipur (falling set prices), Splendor (engine), Go Fish (forced asks).

### Saros Seals (v2)
**Pitch.** Twelve face-down sky cards dawn one per round. Players stake Seals on predictions (a colour, or a
number) about cards that will dawn later, back or challenge each other's claims, privately scout cards, and
secretly swap adjacent cards with Veils.
**A turn.** Claim, Back, Challenge, Scout, Veil or Rest; 12 rounds × 4 turns = 48 decisions. Player 0 starts
with 2 points (v2 change; v1 seat balance was 0.33).
**Hidden.** Each player's three Season looks, Scout results and whether a Veil swapped. Dawned cards are shown
once and then go to a face-down Past pile, so **card counting is a memory task** (the status shows only the
current table).
**What makes it interesting.** Bluff claims on cards you have seen, deduce from what the rival claims, scouts and
veils, and count the cards already dawned to narrow what is left.
**Measured.** Skill 1.00, greedy/random/first 0.00, seat balance 0.46 (n=160), open positions 0.30, seer 1.00,
Elo gap 916. Strongest memory dependence in membench phase A (full vs forgetful search 0.90).
**Closest known games.** Liar's-dice-style claim/challenge; card counting.

---

*The sections below describe the original 12 games as of 13 Dec 2026 (results there are from the old reference
player).*

*13 Dec 2026. Full one-page rules: `scbench/games/rules/<game>.md`. Original design documents:
`designs/candidates/`. Filter numbers: `results/SUMMARY.md` §3.*

All games are two-player, zero-sum, turn-based, with hidden information and a fixed length
(20–40 decisions). Every game was invented for this benchmark, so no model has seen it.

## 1. Overview

| game | status | one-line idea | decisions | hidden information | book |
|---|---|---|---|---|---|
| Turning Point | ✅ passes all | Bid face-down flocks on grounds; a decaying pendulum decides which ground scores | 24 | secret goal, face-down bids, simultaneous secret gusts | ✅ |
| Silt & Stargazers | ✅ passes all | Farm a river whose fields flood in a secret order; infer the order | 28 | hidden world state (flood order), partial private knowledge | ✅ |
| Mirror Locks | ✅ passes all | Move shared barges through a canal where every pump changes both ends | 24 | secret goals over shared pieces | ✅ |
| Lamplight Ledger | 🚩 kept, flagged (d) | Swap tiles from a shared rotating ring into a secret ledger; win colours | 40 | secret hand, secret goal, private peeks | ✅ |
| Tidepress | 🚩 kept, flagged (f) | Set hidden number tiles ahead of a press; rising/falling runs score | 20 | hidden hand, hidden placed tiles | ✅ |
| Gaffer's Frontier | 🔄 passes (a)–(e), ladder running | Lay glass tiles on a 5×5 grid face-up or hidden; same-colour groups score by majority | 40 | hidden hand, temporarily hidden placements | ❌ needed |
| Switchyard Harvest | 🔄 passes (a)–(c), (d)/(e) running | Route hidden wagons through a switch tree into silos; flip switches | 38 | hidden hand, hidden payloads in transit | ❌ needed |
| Index Fossil | ❌ fails (d) | Stack fossil tiles in shared columns to form a secret lineage | 39 | secret goal, hidden hand, blind draws | – |
| Fogbound Peal | ❌ fails (d) | Rearrange a shared row of bells to match secret targets; no row may repeat | ~35 | secret target cards, hidden draws | – |
| Calving Season | ❌ fails (a) | Auction ice blocks whose value is split between two players' private halves | 20 | split private valuations | – |
| Rumour Rose | ❌ fails (a) | Steer a compass needle to your secret bearing; face-down rumours move it at the end | 19 | secret goal, face-down cards, guessing | – |
| Cinder Stacks | ❌ fails (c) | Spread a shared fire through an archive grid; salvage your secret rooms | 17 | secret goals over a shared board | – |

Filter key: (a) skill matters, (b) simple play loses, (c) seat balance, (d) room for creativity,
(e) hidden information matters, (f) skill depth. See `results/SUMMARY.md` §3.

## 2. The kept games in detail

### Turning Point ✅
**Pitch.** A pendulum swings six times across seven grounds worth 1–5 points. Before each swing both
players land a face-down "flock" (value 0–5) on the side it is heading to, then each secretly
pushes, brakes or passes with gust cards. Only the ground where the pendulum *turns* is scored, by
flock majority.
**A turn.** Land one flock (6 to choose from) on one of 4 destination grounds → choose a gust
(pass / +1 / −1, simultaneous and secret) → the pendulum turns, and the ground scores.
**Hidden.** Your secret Nest ground (wins there count double), your remaining flock values, and
gusts until revealed.
**Chance.** Only the deal of Nests. Everything else is player choice.
**What makes it interesting.** You bid on *where the pendulum might stop*, and both players steer
it. Spending a big flock on a ground that never scores wastes it. Bluffing with 0-value flocks,
reading the opponent's Nest from their placements, and timing gust cards (2 each per sign) are the
core skills.
**Measured.** Skill 0.78 · open positions 0.29 · seeing hidden info wins 0.94 (strongest of all
games) · 632 Elo depth · 0% draws.
**Closest known game.** El Grande's Castillo / area majorities. The difference: the scored region is
set by a shared, decaying, jointly steered pendulum.

### Silt & Stargazers ✅
**Pitch.** Eight river fields hide elevations 1–8; each round the next-lowest field floods. Players
sow farms, let them grow, and must harvest before their field floods, without knowing the flood
order exactly.
**A turn.** One action: sow a farm, harvest a farm (score its growth + silt), survey a field
(privately learn its elevation), or pass. 7 rounds of 4 actions in snake order.
**Hidden.** Each player is privately shown 3 elevations at the start; surveys reveal more privately.
Survey *choices* are public, so the opponent knows what you looked at but not what you saw.
**Chance.** The elevation permutation and who sees which field.
**What makes it interesting.** A timing game against a hidden clock: sow early for growth, but risk
losing the farm. Information has a price (a survey costs an action). The opponent's sowing reveals
what they know.
**Measured.** Skill 0.72 · open positions 0.30 · choice matters in 75% of positions · hidden info
0.76 · 630 Elo · 7% draws. Rule tweak during implementation: komi (+1 point) moved to Player 0.
**Closest known game.** Minesweeper-style deduction mixed with worker placement.

### Mirror Locks ✅
**Pitch.** Seven canal chambers with water levels, four shared barges. Pumping chamber *i* raises it
and lowers its mirror chamber 6−*i*; a barge can only pass between chambers of equal level. Each
player secretly holds two "barge + direction" charters.
**A turn.** One action: pump, sluice (equalise two neighbours), move any barge one chamber, or moor.
24 actions in total.
**Hidden.** Only the charters (2 each; 4 never dealt).
**Chance.** Only the deal of charters.
**What makes it interesting.** Everything you do helps the opponent too: every gate you open is
open for them, and every pump moves water at both ends. Good play is about creating moves only you
want to use and hiding which barges you care about. Almost a perfect-information puzzle with a
secret-goal layer.
**Measured.** Skill 0.96 (highest) · open positions 0.42 · hidden info 0.74 · 825 Elo · **25% draws**
(costs statistical power). Greedy players got closest here (0.35).
**Closest known game.** Heimlich & Co. (secret allegiance to shared pawns), but with no dice and
movement gated by water levels.

### Lamplight Ledger 🚩 (flag: little room for creativity)
**Pitch.** Seven face-down cargo tiles sit in a ring around a lighthouse. Each turn you sweep the
shared beam 1–3 slots, privately peek at the lit tile, then keep it or swap it into your secret
4-tile ledger. The swapped-out tile goes back into the ring **face-up**, for the opponent to take.
**A turn.** Sweep (3 choices) + Log (hold or swap into one of 4 positions). 10 turns each.
**Hidden.** Your ledger, your secret charter colour (counts double), and tiles you have peeked at.
**Chance.** The deal only.
**What makes it interesting.** The shared beam limits what either player can reach next turn.
Discards feed the opponent, and peeks are private knowledge that goes stale. The book's advice is
concrete ("hold course is the default", "aim for two colours, not three").
**Measured.** Skill 0.91 · deepest skill range (951 Elo) · hidden info 0.68 · **open positions 0.19**:
the choice matters in only 40% of positions, because many sweeps and holds are interchangeable.
**Flag.** Fewer positions where novelty can be measured, so it needs more games per condition for
the same precision.
**Closest known game.** Cabo / Golf, but with a shared pointer and no draw pile.

### Tidepress 🚩 (flag: compressed skill range, many draws)
**Pitch.** Players place hidden number tiles (1–12) into a 4-slot window just ahead of a press that
reveals one slot per turn. Revealed tiles extend a run while they follow the tide (rising, then
falling, …). When a run breaks, the owner of its last tile scores its length.
**A turn.** Place one tile from your hand into one of the 4 open slots (up to 40 options). 20 turns
in snake order.
**Hidden.** Your hand and the values of your face-down tiles in the window.
**Chance.** The deal (4 tiles unused, unseen).
**What makes it interesting.** You're trying to be the last tile of a long run, so you plan two or
three reveals ahead with tiles the opponent can't see. Many open positions (0.47).
**Measured.** Skill 0.78 · open positions 0.47 (most of any game) · hidden info 0.78 · **351 Elo** ·
**24% draws**.
**Flag.** Short game with a narrow gap between good and bad play, so differences between memory
methods may be hard to see here. Useful as a fast, cheap game.
**Closest known game.** Higher/lower chain games (*The Game*, Hi-Lo), but adversarial.

### Gaffer's Frontier 🔄 (needs a book if it passes)
**Pitch.** A 5×5 grid. Players place glass tiles (3 colours × values 1–4) either **blown**
(face-down, only next to your own tiles, revealed after two opponent turns) or **cast** (face-up,
anywhere adjacent). Same-colour groups fuse into vessels, and each vessel goes to whoever put more
value into it.
**A turn.** Pick a tile from your hand, then a cell and a mode. 20 placements in a fixed irregular
order.
**Hidden.** Your hand and your recently blown tiles.
**What makes it interesting.** Spatial: vessels mix both players' tiles, so the scoring regions
appear as you play. You trade secrecy (blow) against reach (cast). Bonus for reaching the
opponent's home row.
**Measured.** Skill 0.86 · open positions 0.40 · hidden info 0.62 (weakest that passes) · ladder
running.
**Closest known game.** Samurai / Tigris & Euphrates plus Stratego-like hidden units.

### Switchyard Harvest 🔄 (needs a book if it passes)
**Pitch.** A binary tree of 7 track switches routes wagons into 8 silos. Each player dispatches
face-down wagons of four crop types and may spend lever tokens to flip switches. A wagon that
reaches a silo of its crop scores, and silo majorities score at the end.
**A turn.** Optional switch flip (spend a token) → all wagons advance → dispatch one wagon. Two
harvests of 11 turns.
**Hidden.** Your hand and the crops of your own wagons in transit.
**What makes it interesting.** Planning three steps ahead through a network the opponent can
re-route, and inferring what they sent from their switch flips. Mechanically unlike every other
game in the set.
**Measured.** Skill 0.95 · greedy 0.28 · seat balance 0.55 · (d)/(e) running.
**Closest known game.** Marble-routing toys (Turing Tumble, Digi-Comp II) plus El Grande majorities.

## 3. Failed games: why, and can they be fixed?

| game | failed | diagnosis | fixable by editing? |
|---|---|---|---|
| Index Fossil | (d) 0.08 | The relay token allows only 3 columns and hands are small, so most moves are near-equivalent, and the few that matter have one right answer | Maybe: widen the relay (±2), give more ways to score (e.g. partial runs for any 2-step order). Moderate redesign. |
| Fogbound Peal | (d) 0.09 | 7 changes, most equivalent; scoring hinges on rare satisfied cards | Maybe: more target cards in hand, partial credit for "near" bells. Moderate redesign. |
| Calving Season | (a) 0.61 | Hidden half-values make outcomes mostly luck | Hard: the luck is the core idea. Not recommended. |
| Rumour Rose | (a) 0.57 | The final rumour resolution and the guess dominate; little skill | Hard. Not recommended. |
| Cinder Stacks | (c) 0.68 | About 1/3 of games are decided by the tie-break; flipping it overshot | Yes, probably: replace the tie-break with fractional room values so ties become rare. Small edit. |

## 4. Not-yet-implemented designs (already judged acceptable)

The judge accepted all 20 designs; these 8 were left out only for **overlap** with chosen games, or
a predicted filter risk. They are the cheapest source of more games.

| design | core idea | why not picked |
|---|---|---|
| Umbra Orchard | Hidden ownership of shared counters harvested by a steered clock | Overlaps Mirror Locks (Heimlich family) |
| Tideloom | Hidden-colour lane majorities with a sliding lock window | Overlaps Turning Point |
| Combcipher | Hidden-glyph area control with arrival priority and scouting | Overlaps the two above |
| Rungs & Wires | Row of locations with partly known hidden values and paid surveys | Same loop as Silt & Stargazers (first alternate) |
| Caldera Census | Face-down tokens allocated to areas, hidden scoring schedule | Overlaps Turning Point (second alternate) |
| Vane & Vein | Shared rondel pointer over a ring of stacks, colour majorities | Near-duplicate of Lamplight Ledger |
| Notch & Foil | Simultaneous hidden market landings, scarcity pricing | Simultaneous moves may flatten the skill gradient |
| Heirloom Strings | Lane stacks with one hidden top card, captures, round carry-over | Deal luck and length risk |

## 5. Coverage: what kinds of game we have, and what is missing

| dimension | covered by | missing or thin |
|---|---|---|
| Secret goal over shared pieces | Turning Point, Mirror Locks, Lamplight, Index Fossil, Fogbound | Over-represented (5 of 12) |
| Hidden world state / deduction | Silt & Stargazers | Only one. No pure deduction game (Mastermind / Clue style) |
| Hidden hand, hidden placements | Tidepress, Gaffer's, Switchyard | – |
| Bluffing / betting with a cost | Turning Point (0-value flocks) | No poker-like betting or calling game |
| Auctions / pricing | (Calving Season failed) | None among the kept games |
| Spatial / board geometry | Gaffer's (grid), Mirror Locks (line) | No territory-control on a graph |
| Networks / planning ahead | Switchyard | – |
| Resource / engine building (long-term plans) | – | **None**: no game where early investment compounds |
| Simultaneous moves | Turning Point (gusts only) | Mostly sequential |
| Opponent modelling across games | – | **None**: every game is a one-off |
| Game length | 17–40 decisions, ~3k-token prompts | **No long games.** This matters for a memory benchmark (see below) |

**The most important gap for a memory benchmark is length.** Memory methods (compression, KV
eviction) matter when the context is long. Our prompts are about 3,000 tokens (rules + book +
history), which is short. Options: longer games (60–150 decisions), richer books (several thousand
words, with variants), or **match play**: several games against the same opponent, where the
history of earlier games is in context and remembering the opponent's habits pays off.
