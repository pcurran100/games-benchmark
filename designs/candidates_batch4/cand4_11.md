# Writ & Tithe

## Pitch (2 sentences)
Two guild factors sign public charters, each promising a sealed crate holding at least *m* tiles of one colour, and then fill those crates in secret. Honesty is checked only much later, when a writ may be served on a crate sealed long ago. Choosing which old crate to audit means reconstructing the opponent's entire flow of goods, because a failed audit returns the writ while a clean audit wastes it.

## Components
- **Bag:** goods tiles in 4 colours: Amber, Blue, Cinder, Dove. There are N of each (N = 50 / 150 / 300 / 600 at load 0–3).
- **Market:** a row of up to 5 face-up tiles, ordered oldest to newest.
- **Order board:** holds 3 order cards. Each card shows a colour X, a quota m ∈ {2,3}, a window w ∈ {4,6,8} rounds, and a reward r = m + (8−w)/2, which ranges from 2 to 5.
- **Crates:** cardboard crates numbered K1, K2, …, each holding 0 or 3 face-down tiles.
- **Writs:** W writs per player (2 / 5 / 8 / 12 at load 0–3).
- **Other:** score track, discard pile.

## Rules
**Setup.** Each player secretly draws 4 tiles and takes W writs. Draw 5 tiles into the market. Post 3 orders. Player 1 starts. Turns alternate; a *round* is one turn of P1 followed by one turn of P2. The game lasts R rounds.

**Each turn**
1. **Post.** A new order is drawn and posted. If the board now holds 4 orders, the oldest lapses.
2. **Slide.** The top bag tile enters the market on the right. If the market now holds 6 tiles, the leftmost is discarded.
3. **Action.** The active player takes exactly one action:
   - **Take** one market tile into hand.
   - **Draw** two tiles from the bag secretly.
   - **Sign** a board order. It becomes your crate K⟨id⟩ and you gain +r immediately. The crate seals at the end of round (current + w). You may have at most 4 unsealed crates.
   - **Fill** one of your unsealed empty crates with exactly 3 tiles from your hand, face-down. This is two decisions: first the crate, then the colour multiset. The tile count and your remaining hand size are public; the colours are not. You may fill a crate with any colours, so you can break the promise.
   - **Inspect** one of the opponent's sealed crates. You privately see one of its 3 tiles, chosen uniformly at random. The opponent learns which crate you inspected, but not which tile you saw.
   - **Audit** an unaudited opponent crate that was sealed at least L rounds ago, by spending a writ. Its 3 tiles are revealed publicly.
     - If it holds fewer than m tiles of X, the signer loses 3r and the auditor's writ is returned.
     - Otherwise the auditor loses 2 points and the writ is spent.
     - Either way, the tiles go to the discard and the crate is removed.
4. **Hand limit 9.** If you hold more than 9 tiles, discard the excess face-up, one tile at a time, colours of your choice.

**End of each round.** Crates whose seal round has arrived are sealed. A sealed crate that is still empty is forfeited: its owner loses 2r and the crate is removed.

**End of game.** After round R comes the **Closing Assize**. Starting with P1, players alternate between auditing one opponent sealed crate (the L restriction does not apply) and passing. A player who passes is finished with the Assize.

Then score hand majorities: for each colour, the player holding strictly more tiles of it scores 7. The higher score wins. P2 receives +0.5 komi, so the game cannot end in a draw.

**Finiteness.** There are exactly 2R turns. The Assize is bounded because every audit removes a crate.

**Observations**
- Every public event is logged to both players as one line. For example:
  - "R41a: order O82 posted: Blue ≥2 of 3, reward 4, window 4; O79 lapses."
  - "R41a: Cinder enters market; Amber slides off."
  - "R41a P1 fills K77 (Dove≥3) with 3 tiles; hand now 5."
- Private lines are logged only to their owner: your own draws, your own fill colours, and your own inspect results.

**Position shows:** round; scores; writs held by both players; the market; the order board; your own hand; the opponent's hand *size*; and every unaudited crate (id, owner, X, m, r, seal round, filled or not). It also shows your own crates' contents.

## Load parameter
| load | rounds R | turns | L (audit delay) | writs W | bag per colour |
|---|---|---|---|---|---|
| 0 | 56 | 112 | 12 | 2 | 50 |
| 1 | 188 | 376 | 40 | 5 | 150 |
| 2 | 376 | 752 | 80 | 8 | 300 |
| 3 | 752 | 1,504 | 160 | 12 | 600 |

**Decisions per turn.** Each turn has 1 main decision. On top of that come:
- the fill composition, about 0.22 per turn;
- the two-step audit or inspect target, about 0.04 × 2;
- discards, about 0.02.

That gives about **1.3 decisions per turn**.

**Log lines per turn.** Each turn produces the order line, the slide line and the action line. Some turns add a private draw or fill line (~0.4), a seal line (~0.25), and occasionally an audit or forfeit line. That is about **4.5 lines at ~19 tokens, or ~85 tokens per turn, ~65 per decision.**

**Totals**
- Load 0: 112 × 1.3 ≈ **146 decisions**, ≈ 9.5k tokens.
- Load 1: 376 × 1.3 ≈ **490 decisions**; 376 × 85 ≈ **32k tokens**.
- Load 2: ≈ **980 decisions**, ≈ **64k tokens**.
- Load 3: ≈ **1,955 decisions**, ≈ **128k tokens**.

**What grows with load, besides length**
- **L doubles.** Every routine audit decision rests on events at least L rounds old: 40 rounds ≈ 6.8k tokens at load 1, and 160 rounds ≈ 27k tokens at load 3. The goods-flow evidence behind a crate reaches back further still.
- **More crates.** The number of crates per player grows (about 45 / 90 / 180), so the joint flow problem grows with them.
- **More writs.** Writs grow, which raises the value of accurate chains of audits.

## Hidden information and chance
**Hidden from the opponent**
- each player's hand colours;
- the colours of their blind draws;
- the contents of every unaudited crate;
- their inspect results.

**Chance nodes**
| node | outcomes |
|---|---|
| order card | 4 colours × 2 quotas × 3 windows = 24 |
| bag tile, drawn one at a time | 4, weighted by remaining counts |
| inspected tile | 3 |

Chance shapes what each player can *know* (blind versus visible acquisition, which tile an inspection shows). Scoring rests on chosen signings, fills and audits.

## Why it is strategically deep
**Viable plans**
1. **Honest guild:** fill truthfully and sign heavily. Every clean audit costs the opponent a writ and 2 points.
2. **Hoarder:** fill with junk and keep the needed colours for hand majorities. Lies are made plausible with blind draws.
3. **Prosecutor:** spend turns inspecting and run writ chains, since each failed audit returns its writ.
4. **Market denial:** take the colour the opponent needs to fill or to win a majority.

**Tensions**
- Every action costs the whole turn, so information, acquisition and points compete directly.
- Lying saves tempo and preserves majorities, but each lie is a liability for L rounds and then into the Assize.
- Taking from the market is cheap and precise, but it publishes your colours and makes later lies implausible. Drawing blind conceals, but it is random and overloads your hand.

**Reading the opponent.** A fill is believable only relative to what the opponent could have held at that moment. Soft evidence matters too:
- Did they sign a Blue order right after passing a Blue in the market?
- Did they draw blind just before filling?
- Did they inspect a crate of yours whose contents you know are damning?

A strong liar shapes their visible flow so that the lie looks covered. A strong auditor reconstructs the flow jointly.

## What a player must remember
1. **Opponent market takes (colour and round).** These appear once each. They are used up to L + window rounds later, when judging audits, and again at the end for majorities. Forgetting them leaves the colour budget unknown and turns audits into guesses that cost 2 points and a writ each.
2. **Market contents when the opponent chose.** This comes from the slide lines. It is used to read intent at signing and fill time, which is soft evidence that needs the exact context.
3. **Timing of opponent blind draws and fills.** A crate filled in round t can contain only tiles held by round t. Order matters, not totals.
4. **Audit results.** Each appears once. Crate contents vanish from the position, and only a score change remains. Each result re-interprets every earlier blind draw, and so every other crate filled from the same pool, for the rest of the game.
5. **Your own inspect results.** These are private and never shown again. One seen Dove rules a crate in or out.
6. **Discards (face-up hand-limit discards and slid-off tiles).** These feed the bag composition and the opponent's colour budget.
7. **Lapsed and passed orders.** These show what the opponent declined, and when.

**Use in the endgame.** All of this converges at the Closing Assize and at the final majority choices, typically 100–700 rounds after the first facts appeared. A player with an 8k-token window sees only the last ~45 rounds. At load ≥1 that is roughly the audit-ineligible zone. They audit blind, mis-estimate majorities, and fail to tell which of their own lies the opponent can prove.

**The position does NOT show:**
- market history;
- the opponent's take colours or draw times;
- fill rounds (only "filled");
- audit contents, or even which crates were audited (removed crates disappear);
- inspect results;
- discard pile contents;
- lapsed orders;
- the bag composition.

## Why it is hard to summarise
**The best note** (about 1,500 tokens) would hold:
- the bag tally (4 numbers);
- per opponent crate: id, X/m, fill round, inspect and audit facts (~12 tokens each);
- a compressed per-epoch ledger of opponent acquisitions (known colours plus blind-draw counts per 10 rounds);
- current bounds on the opponent's hand by colour.

**Load 1 (about 45 opponent crates).** The crate list fits in ~550 tokens and the ledger in ~600, so this note captures most of the *hard* constraints. It loses:
- **Context:** the market states at each choice, which carry intent and bluff patterns.
- **Joint structure:** the ledger keeps marginals. The real posterior couples crates through a shared colour budget, as in "if K40 is honest, then K44 and the Blue majority are lost". Coarse epochs blur exactly the timing that decides which crate a draw could have reached.
- **Re-interpretation:** after an audit, the needed recomputation uses event-level timing that the note has already discarded.

**Loads 2–3 (90–180 crates and ~750 acquisitions).** The hard constraints alone exceed the budget. The note-taker must drop crates or epochs before knowing which ones a later audit will make pivotal.

**A memory-aid table** (crate facts, audit results, inspects, take tallies) would recover much of the value at load 1. **Honestly, at load 1 we expect a strong table to close perhaps half the gap.** It loses the per-event timing and the market context. At loads 2–3 a table of this size becomes the history itself.

## Seat balance
- **Turn order and tempo.** Turns strictly alternate, and the Post and Slide steps give each turn identical structure. P1 sees the first board.
- **Assize.** P2 takes the last turn, but P1 audits first in the Assize. The order matters because each reveal informs the next audit, so the later-moving Assize player gains information. This roughly offsets P2's last-turn position.
- **Komi.** The +0.5 to P2 breaks ties. It should be retuned by self-play toward 40–60% (likely range 0.5–3 points).

## Why simple play loses
- **Greedy (maximise points now)** signs every order and fills with whatever it holds. It accumulates provable lies, and with returned writs an inferring opponent chains audits worth 3r each. It also never collects majorities.
- **Random play** forfeits empty crates (−2r) and serves writs blindly (−2 each).
- **Always first legal move** always takes market slot 1. It never signs, so it scores only incidental majorities.
- **Deep search** balances honest fills where the evidence would expose a lie, times its blind draws, and saves writs for high-posterior crates.

## Closest existing games and how this differs
- **Sheriff of Nottingham.** There, declarations are inspected immediately, one bag at a time, as a bluff call. Here:
  - verification is locked behind a delay of L rounds;
  - targets are chosen from dozens of old crates;
  - the evidence is a public goods-flow ledger, not the reading of a face;
  - failed audits refund the writ, rewarding accurate inference over guessing.
- **Monsoon Forwards and Tidewatch Manifest (this benchmark).** Both use public contracts with hidden fulfilment or priced challenges. Writ & Tithe differs in three ways:
  - the plausibility of each crate is a *temporal resource-flow constraint* fed by a sliding public market;
  - fills are one-shot multisets;
  - audits destroy evidence while re-pricing every other crate and the hidden hand-majority race.
- **Bluff games such as Liar's Dice.** No claim is ever challenged when it is made. All challenges are deferred accounting.

## Determinization sampler
**Unknowns for player i**
- the colours of each opponent blind draw;
- the composition of each unaudited opponent fill;
- the opponent's inspect outcomes;
- the future bag order.

**Procedure**
1. Walk the opponent's events chronologically, with the state being the opponent's hand composition. The hand size is known at every time, so there are at most C(12,3) = 286 states.
2. Treat each event as a transition:
   - take or discard: deterministic;
   - blind draw: weighted by the bag counts at that time, excluding unknown opponent draws (near-exact, since the bag holds ≥200 tiles);
   - fill: subtract a feasible multiset consistent with audit and inspect facts, weighted uniformly or by a policy prior.
3. Run forward filtering, then sample backward to get a consistent history.
4. Sample opponent inspect outcomes uniformly among the 3 tiles of my crate. Sample the future bag from the remaining counts.

**Cost.** Forward messages are cached and recomputed only after a new audit, inspect or discard. A full recompute is about 400 events × 286 × ≤20 ≈ 2M operations (numpy: a few ms). Backward sampling takes about 0.2 ms.

**Forgetful sampler.** All chance is explicit and replayable. The filter runs over whatever events are retained, and forgotten draws or fills are simply unconstrained transitions. Redrawing them stays consistent.

## Size estimate
- **Decisions:** about 146 / 490 / 980 / 1,955 at load 0–3.
- **Branching:** main action ≤15 (5 take + draw + 3 sign + 4 fill + inspect + audit); fill composition ≤20; target block ≤25 then item ≤10; discard 4. The average is about 8.
- **Action ids:** about 75 (take 5, draw 1, sign 3, fill crate 4, multisets 20, inspect 1, audit 1, block 25, item 10, discard 4, pass 1).
- **Events:** about 3.5 per decision.
- **Playout cost:** a load-1 random playout is about 1,250 nodes with integer-array updates, roughly 10–15 ms in Python.

## Risks
1. **Lying-economy balance.** If audits are too weak, lying dominates. If they are too strong, everyone fills honestly and memory stops mattering. The knobs to tune are the 3r penalty, the writ refund, the clean-audit fee of 2, and W.
2. **Weak summary resistance at load 1.** A compact crate-and-ledger table may capture most of the value. Load 2–3 and the soft market-context evidence must carry the memory claim.
3. **Assize swing.** Writ chains at the end may concentrate too much score in the final phase. If needed, cap Assize audits per player at ⌈W/2⌉.

## Mechanics tags
commitments-verified-later, delayed audits, hidden fulfilment, resource-flow inference, sliding market, hand-majority scoring, refund-on-success challenges, temporal constraint deduction, tempo vs information
