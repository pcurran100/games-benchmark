# Turncoat Chancery

## Pitch
Two spymasters at a neutral embassy endorse petitions from a shared row. Each secretly serves a chain of mandates that change at hidden moments. Some mandates are loyalty to a House, others are loyalty to a circumstance (the strongest House in reach, the weakest one, the cheapest petition). Every endorsement is filed as a sealed cable that pays only if it served the mandate of its moment. Once a cable has cooled, the opponent may unmask it, so each player reconstructs the other's whole hidden career from hundreds of choices made in shifting situations.

## Components
Numbers are for load 1. Other loads are in the load table.
- **Houses:** H = 6, labelled A–F, on a ring. Each House's **rival** is the opposite House (A–D, B–E, C–F). Each House has a public standing track from 0 to 6.
- **Petitions:** each petition is a House plus a value from 1 to 3. They are drawn by explicit chance as needed. The **row** holds 5 face-up slots.
- **Mandate decks:** each player has an identical private deck with one card per (type, length).
  - Types: Patron A … Patron F, Courtier, Agitator, Miser.
  - Lengths: {8, 14, 22} rounds.
  - That gives 27 cards.
- **Archives:** each player keeps one. A cable is face-down and its back shows only the round it was filed.
- **Other:** a score track and a round counter.

## Rules
**Setup.** The load table gives H, the length set L and the cooldown D. The number of rounds is R = (H+3)·ΣL, which is even. All standings start at 3. Chance fills the row slot by slot (House, then value). Chance also shuffles each mandate deck card by card. Each player privately draws the top card as their **mandate**, which stays in force for as many rounds as its length.

**Loyalty.** A cable is *loyal* if, in the round it was filed, its owner's mandate was:
- **Patron X:** the cable's House is X.
- **Courtier:** its House had the highest standing among Houses in the row just before endorsing (ties count).
- **Agitator:** its House had the lowest such standing (ties count).
- **Miser:** its value was the lowest in the row (ties count).

Otherwise the cable is *cover*.

**Round r.** Player 1 acts in odd rounds and Player 2 in even rounds. The actor takes exactly one action:
1. **Endorse slot s** (value v, House X).
   - Gain v points.
   - X goes up 1 (maximum 6) and X's rival goes down 1 (minimum 0).
   - File a cable marked r. Its **stake** is X's new standing, with a minimum of 2.
   - Chance refills the slot.
2. **Unmask** one opponent cable filed in round ≤ r−D. From round R−D+1 onward, any cable may be unmasked.
   - If it is loyal: you gain its stake, and the owner's mandate type in that round is announced.
   - If it is cover: the owner gains 2.
   - The cable is destroyed either way.
3. **Seal** one of your own cables.
   - If it is loyal: you gain its stake and its type is announced.
   - If it is cover: you gain 0 and "cover" is announced.
   - The cable is destroyed either way.

   Seals are voluntary, occasional reveals.

**Naming a target** takes consecutive decisions:
- First choose an era (the rounds split into 20 equal eras).
- If the era holds more than 20 candidate cables, choose a half.
- Then choose the cable.

**Close of round.**
- Chance names a House to be censured (−1) and a House to be favoured (+1).
- **Gazette** (only if r > D): chance draws a round r′ uniformly from 1…r−D. It then draws a mandate type, uniformly among the types the non-actor did *not* hold in r′. It announces: "Gazette: in round r′, Player k did not serve T."
- Each player whose mandate has run its full length discards it face-down and privately draws the next card (chance: type, then length). Both decks run out exactly at round R.

**Observations.** Every action, value, standing change, refill, close and Gazette line is public. So is each Unmask or Seal result. A player's mandate draws are seen only by that player. Lines are short events, for example: "R117 P2 | standings A4 B2 C5 D2 E6 F1 | row A2 C1 D3 F1 B2 | endorses slot 2 (C1): +1, C 5→6, rival F 1→0, stake 6."

**End.** The game ends after round R. Each remaining loyal cable scores its stake for its owner. Player 1 receives a komi of 0.5. The higher total wins, so draws cannot happen.

## Load parameter
| load | H | lengths L | types | deck | R (rounds) | D |
|---|---|---|---|---|---|---|
| 0 | 4 | {6,10} | 7 | 14 | 112 | 15 |
| 1 | 6 | {8,14,22} | 9 | 27 | 396 | 40 |
| 2 | 8 | {10,16,20,26} | 11 | 44 | 792 | 80 |
| 3 | 10 | {10,16,22,28,32} | 13 | 65 | 1404 | 140 |

Higher load means more rounds on the same two hidden careers, more mandates per career (14 → 65), more Houses per context line, and a longer cooldown. The cooldown is the minimum age of any useful fact.

**Decisions.**
- Endorse is 1 decision. Unmask and Seal take 3 decisions (4 at load 3).
- About 1 action in 7 is an Unmask or Seal.

| load | rounds | extra targeting decisions | total decisions |
|---|---|---|---|
| 0 | 112 | about 30 | about 140 |
| 1 | 396 | about 110 | about 506 |
| 2 | 792 | about 200 | about 990 |
| 3 | 1404 | about 570 | about 1975 |

**Tokens per round** (characters ÷ 4) at load 1:
- Action line, which includes the standings and row context: about 42 tokens.
- Refill line: about 9.
- Close line: about 15.
- Gazette line: about 18.
- Total: about 84 tokens per round. Unmask outcome lines replace refills, and private draw lines add about 0.4k per game.

**History at the last decision:**
- Load 0: 112 × 80 ≈ 9k tokens.
- Load 1: 396 × 84 ≈ 33k tokens. That is ≈ 65 tokens per decision.
- Load 2: 792 × 86 ≈ 68k tokens (standings lines are longer with 8 Houses).
- Load 3: 1404 × 90 ≈ 126k tokens.

## Hidden information and chance
**Hidden from the opponent:**
- Each player's mandate sequence: types, lengths and change rounds.
- The loyalty and stake of every archived cable. Stake is public when the cable is filed, but the cable itself is anonymous afterwards apart from its round.

**Hidden from the owner:** the order of their own remaining deck.

**Chance:**
- Rows decide what each player can do with a chosen agenda.
- Censure and favour make the standings drift.
- Gazettes leak weak negative facts about cold rounds.
- Deck order decides each career.

Chance changes what players know and what is available. It does not settle points directly: the row is shared and picks alternate, and decks are identical.

## Why it is strategically deep
Several plans are viable:
- **Loyalist:** chase loyal cables and seal the conspicuous ones early. Sealing banks the stake, but the announced type exposes all sibling cables in that term.
- **Ghost:** endorse the highest-value petitions as cover, and stay loyal only when the context disguises it. For example, a Courtier taking the top House when that House is also the highest-value option.
- **Hunter:** spend tempo on unmasks.
  - A loyal hit is an 8-point swing at a stake of about 4: your gain plus the owner's lost stake.
  - A miss gives the owner 2 and costs about 2.9 points of foregone endorsement.
  - Unmasking pays once the posterior is above about 0.5.
- **Suppressor:** endorse the rival of the opponent's inferred Patron House, or deliberately take petitions that break the opponent's context condition.

**Built-in tensions:**
- Endorsing raises a House's standing, which helps whoever currently patronises it, possibly the opponent.
- Loyalty usually costs value now.
- The endgame lifts the cooldown, so the whole career becomes exposed in a final scramble.

**Reading the opponent is the core skill.** A Courtier and a Patron of the top House look identical until the standings diverge. An Agitator and a Patron of a low House look identical until the low House recovers. Distinguishing them needs the opponent's choices *together with* the row and standings at each choice.

## What a player must remember
1. **Opponent cables in context.**
   - What to keep: House, value, stake, the row alternatives and the standings at each decision.
   - When it appears: once.
   - When it is used: ≥ D rounds later (≥ 3.4k tokens at load 1, ≥ 12k at load 3), up to the end of the game (≈ 30k / 120k tokens later).
   - Cost of forgetting: unmasks drop from about 75% hit rate to about the base rate (≈ 40%). Each unmask goes from roughly +4 to about −1.
2. **Reveals.**
   - What: unmask and seal outcomes, and gazettes.
   - Why later reveals matter: a reveal like "loyal Courtier at round 120" re-labels a term of 8, 14 or 22 rounds around round 120. That is only useful if you still have rounds 100–140 in context. You need them to know which of the opponent's cables there were top-in-row.
   - When they are used: tens of thousands of tokens later.
3. **Your own career.**
   - What: past mandates and their timing, and which of your cables are loyal at what stake. None of this is shown in the position.
   - Why it matters: you need it to seal correctly and to know what remains in your own deck.
4. **What the opponent can see about you.**
   - What: your own choices in context, plus the opponent's unmask attempts and the gazettes about you.
   - Why it matters: these predict which of your cables the opponent will target, so you can seal those first.
5. **Deck counting of the opponent.**
   - What: the opponent's inferred past terms. Each (type, length) card appears once.
   - Why it matters: this constrains which mandates are still to come, which drives present suppression.
6. **Order and timing.**
   - What: where the change points fell.
   - Why it matters: whether a run of C endorsements was one long term or two short ones decides which neighbouring cables are loyal.

**What the current position does not show:**
- Any past row or past standings.
- The House, value, stake or loyalty of any cable (backs show only the round).
- Any past mandate, your own or the opponent's.
- Any change time.
- Gazette and unmask/seal history.
- Which cables were destroyed, and why.
- Your remaining deck composition (only its size is shown).

**What the position does show:**
- Round, scores, standings, rival pairs and the row.
- The round-labels of each archive.
- Your current mandate card, the rounds left in its term, and your deck size.

**Recency baseline.** A player with only the last 8k tokens of history:
- At load 1, sees roughly the last 95 rounds. Only rounds 40–95 back are targetable from that, and the endgame scramble over the whole archive is blind.
- At load 3, sees nothing targetable at all, because D = 140 rounds is about 12k tokens.

## Why it is hard to summarise
**The best short note** (load 1, about 1,500 tokens):
- One compact code per opponent turn, about 10 characters: House, value, stake, flags for top/bottom/min-value, and alternative flags. Roughly 200 turns gives about 500–600 tokens.
- One line per own term listing its loyal rounds and stakes: about 300 tokens.
- A list of hard constraints from reveals: about 150 tokens.
- Running beliefs about the opponent: about 300 tokens.

**Honest assessment at load 1.** A disciplined note nearly fits. What it loses:
- **Graded context.** A 3-bit flag cannot say "they passed up D3 when D was second-highest and E was absent". That detail is what separates Patron D from Courtier after a reveal re-frames the term.
- **The opponent's view of your own play.** That needs your contexts too, roughly doubling the code.
- **Raw contexts for re-analysis.** When a reveal changes the hypothesis for a term, the right re-weighting depends on raw contexts. A note writer must choose an encoding before knowing which hypothesis will matter.

**At loads 2 and 3**, the same per-turn code needs about 1.2k / 2.2k tokens for the opponent alone. Rounds must be dropped or coarsened, and which rounds matter is decided by future reveals.

**A printed memory-aid table** would list, per cable: owner, House, value, stake and top/bottom/min flags. It would also list all reveals and your own past mandates.
- Such a table would capture most of the *hard* evidence. I expect it to recover perhaps 60–70% of the full-memory edge at load 1.
- Full history keeps the remaining edge through alternative-sensitive likelihoods, change-point placement, and modelling what the opponent knows about you.
- This is the design's weakest claim, and it should be measured.

## Seat balance
**Neutralisers:**
- The actor alternates every round, and R is even, so each player makes R/2 actions.
- Rows are shared and decks are identical.

**Remaining edges:**
- Player 1 gets the first pick of the opening row, worth about +0.5.
- Player 2 makes the final, unanswerable action, worth about +1 (one endgame unmask).

**Komi.** The net edge to Player 2 is about 0.5–1 point, so Player 1 receives a komi of 0.5. This also removes draws. The komi should be retuned at load 0 if Player 1's win rate falls outside 45–55%.

## Why simple play loses
- **Greedy (maximise points now):**
  - It takes the highest value and ignores loyalty, so it gives up about 3–4 points per own term-turn in stakes.
  - Even if it counted stakes as immediate, it becomes perfectly transparent. Its loyal cables are unmasked after D at an 8-point swing each.
  - It never seals or unmasks.
- **Random:**
  - Its unmasks miss about 60% of the time, giving the opponent +2 each and costing tempo.
  - Its loyalty is accidental.
- **First-legal (always slot 1):** effectively a random cover strategy with no stakes.
- **Deep search with inference:** it hits a high share of its unmasks, places seals on cables the opponent has likely identified, and suppresses the opponent's inferred Patron House. It should win more than 80% against all three.

## Closest existing games and how this differs
- **Ticket to Ride (secret destination tickets inferred from route claims).** Here goals change at hidden times from a known private deck, and many goals are *situational* (top, bottom, cheapest) rather than fixed targets. The payoff is also contested afterwards by targeted exposure of specific timestamped acts.
- **Sheriff of Nottingham (inspection with a penalty for wrong accusation).** Nobody makes claims or declarations, and there is no bluff-calling of a statement. An unmask is a deduction about a hidden *time series*. It is gated by a cooldown and aimed at one old act chosen from an archive of hundreds.
- **Hidden-role and secret-objective area games.** The shared resources here are not territory. A single endorsement can serve either player's agenda, and both players change agendas many times per game.

## Determinization sampler
**For one player's view:**
- **Own side:** past mandates are known. The remaining deck order is a uniform shuffle of the known remaining cards.
- **Opponent side:** sample a contiguous tiling of rounds 1…R by a permutation of the known deck. It must respect the hard constraints:
  - Loyal reveals fix the type at r′.
  - Cover reveals exclude every type whose condition held for that cable. That condition is computable from the public line.
  - Gazettes exclude one type at r′.
- **Procedure:**
  - Work term by term from round 1.
  - At each step, the candidates are the remaining cards whose span satisfies all constraints inside it.
  - Forward-check that every future equality constraint still has an unused matching card.
  - On a dead end, backtrack with a depth limit.
- **Soft evidence:** draw 32 such sequences and importance-resample them with a softmax behaviour likelihood over the opponent's past choices given their contexts.
- **Cost:** about 27 × 27 checks per sequence at load 1, under 1 ms. This is near-exact for the hard constraints.

**Compatibility with forgetful redraws.** All chance is explicit: refills, censure and favour, gazettes (era, tens, units), and mandate draws (type, length). A gazette's distribution given the world is uniform over non-held types, so it acts as a pure constraint. A forgetful sampler can therefore redraw forgotten rows, gazettes and opponent moves from the sampled world and replay them deterministically.

## Size estimate
- **Decisions:** about 140 / 506 / 990 / 1975 for loads 0 / 1 / 2 / 3.
- **Branching:** 7 options at the main decision; at most 20 at targeting steps; 3 to 13 at chance nodes.
- **Action ids:** 49 in total (5 endorse, unmask, seal, 20 eras, 2 halves, 20 cable indices).
- **Events:** about 3.5 log lines per decision.
- **Playout:** about 10 nodes per round, so about 4,000 nodes at load 1. With array state and O(1) loyalty checks, a random playout takes about 20–30 ms in Python.

## Risks
1. **Summary gap too small at load 1.** The compact per-cable code may capture most of the value, as the summarisation section admits. If so, test loads 2–3 first, and consider richer context types (for example, "Courtier: highest among *all* Houses").
2. **A degenerate equilibrium.** If unmasks are too accurate, players may go almost pure-cover until the uncapped endgame, which leaves little behavioural signal. Tuning knobs:
   - The cover penalty (2).
   - The stake minimum.
   - The endgame window.
3. **Mandate imbalance.** Courtier stakes are high and Agitator stakes are low. Decks are identical, so drawing Courtier early or late adds variance and may blunt skill separation. The fallback is per-type stake adjustments.

## Mechanics tags
secret-agendas, hidden-time-varying-goals, behavioural-inference, contextual-objectives, shared-market-row, delayed-accusation, cooldown-window, voluntary-reveal, deck-counting, change-point-inference, zero-sum, alternating-actor
