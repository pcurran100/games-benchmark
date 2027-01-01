# Flagfall Simul

## Pitch (2 sentences)
Two masters give a simultaneous exhibition across a ring of six chess tables. Each table keeps one sealed reply waiting for the rival and a cumulative chess clock that runs against whoever owes a reply, so every move both answers a table and sets a clock running on the other player somewhere else.

## Components
- Six tables T1–T6 in a ring (T6 is adjacent to T1). Each table has:
  - a marker on a track from −3 (South wins) to +3 (North wins);
  - two clock dials, North's and South's, each starting at 5.
- Two walkers, one per player.
- Two identical 16-card move decks, one per player: values 1×3, 2×4, 3×4, 4×3, 5×2.
- A 6-card Prep deck naming T1–T6.

## Rules
**Setup.** All markers start at 0 and all dials at 5. Each player shuffles their move deck and draws 3. Shuffle the Prep deck, deal North one card face-down, then reshuffle it whole and deal South one. Both players may hold the same table. North's walker starts at T1 and South's at T4.

**Rounds.** The game lasts at most 30 rounds. North takes the first turn in odd rounds and South in even rounds.

**Turn**, in two decisions:
1. **Walk.** Stay, or step to an adjacent table.
2. **Act** at your table. Choose one:
   - **Open.** If the table is open and holds no envelope, place a hand card face-down as your envelope.
   - **Answer.** If the opponent's face-down envelope is here and you hold a card, reveal it (see Reveal). If the table is still open, you must then place a hand card face-down as your envelope.
   - **Wait.**

After placing a card, draw one if your deck is not empty. A table holds at most one face-down envelope. You may not Open or Answer at a table holding your own face-down envelope.

**Reveal.** A revealed card is compared with the card it answered, which is the previous card placed at that table. The first card placed at a table answered nothing, so its reveal changes nothing.
- The owner of the higher card moves the marker 1 step toward their end, or 2 steps if the difference is 3 or more.
- On a tie the marker does not move.
- A marker reaching ±3 wins the table for that player (**mate**). The table closes, and its remaining cards are revealed and discarded.

**Round end.** At each open table holding an envelope, the player facing it (the non-owner) loses 1 from their own dial at that table. If a dial reaches 0 (**flag**), the envelope's owner wins the table. The envelope is shown but not compared.

**End.** The game ends at once when every table has been won, or after round 30. In the second case, reveal the remaining envelopes in order T1→T6 with normal comparisons. Each still-open table then goes to the player its marker favours; a table at 0 goes to nobody.

**Scoring.**
- Each table you win scores 1 point; the table named on your own Prep scores 3.
- Reveal both Preps.
- Higher score wins. If tied, the player who placed more cards in total wins; if still tied, South wins.

**Observations.**
- Public: walks, placements (table only, not value), revealed values, marker moves, dials, table wins, deck counts and hand sizes.
- Private: your own hand, the values of your own face-down envelopes, and your own Prep.

## Hidden information and chance
- **Each player privately knows:**
  - their hand of 3 cards;
  - the values of their face-down envelopes (up to 6);
  - their Prep table.
- **Chance:** two deck shuffles and two Prep deals.
- **Chance rarely decides who wins.** Both players hold the same 16-card multiset. Chance decides what each player knows, such as whether the rival's waiting envelope is a 1 or a 5, and when high cards arrive.
- **How information is uncovered:**
  - envelope values come out only by Answering, which you must do anyway to stop your clock;
  - hands narrow by card counting against the known deck;
  - Prep leaks through where a player spends 4s and 5s.
- **The player who is away is partly blind.** The answerer always knows the true outcome of their own comparison. The rival does not know a distant marker's true position until they walk back.

## Why it is strategically deep
Every Open or Answer passes the potato: it stops your clock and starts the opponent's at the same table. Clocks are cumulative, so tables become fragile late. Several pressures pull against each other:

- **Geometry.** One step per turn on a ring of distance at most 3 makes walking the scarcest resource. An envelope opened opposite the rival's walker drains them for up to three rounds.
- **Card economy.** Sixteen cards over up to 30 rounds means pressing every turn empties your deck by about round 16. After that, every open table facing you flags.
- **Comparison tension.** Beating the visible card gains a step and leaves a hard target. Yielding with a low card loses a step and invites a cheap beat, so it effectively costs two steps. A 5 left behind is a **sentry**: the rival can only tie it with their own 5, yield (−1), or flag.
- **Hidden marker.** Because the answerer's result is hidden until the rival returns, a player must reason about distant markers they cannot see. The end-of-game reveal also makes the last envelope at each table a scored commitment.

## Competing plans and room for creativity
- **Sprawl / Flag Hunt.**
  - Open tables far from the rival's walker with cheap cards.
  - Leave 5s and 4s as sentries.
  - Win by flags on tables the rival cannot reach.
- **Fortress.**
  - Concentrate high cards on your Prep table and one neighbour, aiming for mates.
  - Concede distant tables cheaply.
- **Late Clock.**
  - Press sparingly and hoard cards and dial time.
  - Let the rival exhaust their deck, then win rounds 18–30 as their clocks run on tables they can no longer answer.

These form an emergent cycle, not a rule-level one:
- Sprawl starves Fortress, which stays put while far tables flag.
- Fortress mates before Late Clock matters.
- Late Clock outlasts Sprawl's card burn.

All three stay viable until late, because table values (1 or 3) and dial states shift which plan is ahead.

**Typical open positions.** You stand at T3 holding 4, 3 and 1.
- The rival's envelope at T2 is answering your revealed 3, and your T2 dial is at 2.
- T4 is fresh and three steps from the rival.

Three moves are about equally good:
1. Step to T2, answer with 4 (+1, leaving a strong target).
2. Step to T2, yield with 1 to save the 4 for your Prep.
3. Step to T4 and open with 1, accepting a T2 flag risk to start a three-round drain on the rival.

The plain blunder is waiting.

**Deviations from principle.**
- Normally you open with your lowest card. A strong player opens at their Prep with a 3, because a 1 invites a cheap +1.
- Normally you never yield at −2 (it is mate). A strong player does exactly that at a 1-point table they have written off, to keep a 5 for a 3-point table.

## What a strategy book would say
1. **Open with your lowest card; opening cards win nothing.**
   - *Wrong* at your Prep, where the opener becomes the first target and a 1 hands the rival a cheap step.
2. **Answer a revealed 5 with your lowest card.**
   - *Wrong* when the marker is at your −2: the yield is mate, so tie with your 5.
3. **Beat by the smallest margin.**
   - *Wrong* when a margin of 3 or more (two steps) reaches mate.
   - *Wrong* when you will abandon the table and need a sentry 5 behind you.
4. **Never let a dial fall below your walking distance plus 1.**
   - *Wrong* when the table is a lost 1-pointer: spending three turns saving it hands the rival two other tables.
5. **Open opposite the rival's walker.**
   - *Wrong* when you already face two clocks near you. After they answer you are the one running, and the far table is now far from *you*.
6. **Keep one 5 for rounds 20+.**
   - *Wrong* once both rival 5s are revealed. Your 4s are now sentries, and a held 5 is better spent mating now.
7. **Contest the table where the rival spent their first 4 or 5; it is likely their Prep.**
   - *Wrong* against a decoy: a 1-pointer won early by mate costs little and pulls you off the real Prep.

## Learnable structure and skill curve
**First-game mistakes, and what each costs:**
- **Opening with 4s and 5s.** This wastes about 2 steps per table.
- **Yielding casually.** The player does not see that a yield costs about 2 steps once the rival beats the low card cheaply.
- **Ignoring cumulative dials.** Flags start falling around round 15, typically costing 1–2 tables.
- **Pressing every turn.** The deck runs out by round 16 and the endgame is lost on the clock.
- **Forgetting the final reveal.** The player leaves 1s pending at round 30, where they lose their last comparison.

Together these cost a novice roughly 3 points per game against a fixed search player, enough to lose most games.

**Lessons from 3–10 games:**
- the two-step price of yielding;
- the sentry concept;
- the deck-life budget (about one placement per 1.6 rounds);
- walking-distance arithmetic against dials;
- card counting of the rival's 5s;
- reading Prep from spending.

**Why they transfer.** Every deal uses the same decks, ring and dials. Only draw order and Prep change, so the lessons are about structure, not one deal.

**What a record shows.** A record is one line per turn and per round end, about 85 lines and about 2,500 tokens. It shows exactly when flags fell (with the dial history), every yield and its follow-up, and which tables the end reveal decided.

**Why the rules alone do not give this away.** The rules never price a yield, the deck tempo or a sentry. These values come from the interaction of comparison order, delayed reveals and cumulative clocks.

**Measurement:**
- score margin per game against a fixed scripted or search opponent;
- number of games until the win rate reaches 50% against the fixed search opponent;
- tokens per game;
- the same three measures with and without carried records.

## Exploitable opponent styles
All of these are fixed adaptation rules:

1. **Copycat.** Copies the plan that won the player's most recent table: after a flag it sprawls, after a mate it fortifies.
   - *In records:* a sharp change in opening distance and card values right after each table win.
   - *Exploit:* win an early cheap flag, then play Late Clock against its sprawl, or bait a mate and sprawl around its fortress.
   - *Gain:* about +0.2 score.
2. **Two-strikes switch.** Beats whenever it can until it loses two comparisons in a row, then yields lowest for three turns.
   - *In records:* a run of yields after two consecutive losses.
   - *Exploit:* deliberately lose two cheap comparisons, then push mates during its yield window.
   - *Gain:* about +0.15.
3. **Shadow the leader.** When it trails on won tables it walks toward the player's walker; when it leads, it walks away.
   - *In records:* walker distance tracks the score.
   - *Exploit:* while it trails, drag it to one side and open far tables with sentries.
   - *Gain:* about +0.15.
4. **Panic dial.** Heads straight for any table where its dial is at 2 or less, nearest first.
   - *In records:* abrupt beelines.
   - *Exploit:* engineer low dials on opposite sides so it oscillates and flags both.
   - *Gain:* about +0.2.
5. **Minimal beater.** Always beats the visible card by the smallest possible margin.
   - *In records:* its 5s are spent answering your 4s.
   - *Exploit:* envelope 4s early to drain its 5s, then your own 5s and 4s become unanswerable sentries.
   - *Gain:* about +0.12.

**Why a balanced style resists a fixed counter.** Each counter commits to one point of the plan cycle and one walking pattern. A balanced player varies opening distance and card choice and keeps flexibility, so a fixed counter only exposes the counter's own predictable geometry and card use.

## Reference player and the value of information
**Reference player:** IS-MCTS with a behaviour-aware sampler.
- Plain uniform sampling is exact but treats an envelope placed answering a revealed 4 as uniform, when it is very likely a 5 or a low yield.
- The sampler weights envelope values by the placer's situation and weights the rival's Prep by where they spent high cards.

**How information value shows for search.** Information comes only from Answering, which has its own clock and marker value. Search credits it through outcomes it can see: avoided flags, mates, and the end-of-game comparisons. There are no paid peeks.

## Tracks served
- **Learning: 4/5.** It has a steep, structural skill curve, compact records, and legible fixed habits.
- **Creativity: 3/5.** It has three plans and many equal-value walk-or-answer choices, but book principles may cover too much.
- **Memory: 2/5.** There is no natural long form; envelope values are fully revealed within a game.

## Seat balance
- The first turn alternates by round.
- The walkers start opposite each other.
- South wins a full tie, but the first tie-break (more cards placed) usually settles ties first.
- Target: 40–60% for North. If North's win rate drifts outside this, tune one dial (South's T1 dial at 6, or North's).

## Why simple play loses
- **Greedy one-move play** maximises immediate marker gain. It burns 5s early, opens with high cards and presses every turn. As a result its deck dies, its clocks collapse after round 16, and sentries become unanswerable.
- **Random play** walks aimlessly and flags.
- **First-legal-move play** never walks.

Immediate points therefore conflict directly with tempo, deck life and geometry.

## Closest existing games and how this differs
- **Battle Line / Schotten Totten / Air, Land & Sea (multi-front card contests).** Here there are no formations and no simultaneous front commitment. A single walker must physically reach a table to act, and fronts are won by tug-of-war or by cumulative clocks.
- **Climbing games (President).** These share "beat the visible card", but here each comparison is sealed until the rival returns, and the hands are not shed in tricks.
- **Hanamikoji's tug markers.** That game has no clocks, walking or delayed reveals.
- **Chess clocks.** The theme only.
- **This benchmark's list.** No listed design uses a walker answering sealed envelopes around a ring of cumulative per-table clocks. Pairing Night is about pairing protocols, and Catchnet and Bellpit Firing are about schedules, not pursuit.

## Determinization sampler
For the opponent:
1. **Unknown pool:** the opponent's deck multiset minus their revealed cards, with exact counts.
2. **Pending envelopes:** assign values in placement order, sampling each from the pool weighted by count × (optional behaviour prior).
3. **Hand:** draw uniformly from the rest of the pool.
4. **Deck order:** shuffle the remainder.
5. **Prep:** sample uniformly, or weighted by the opponent's high-card spending per table.

There are no hard constraints beyond the counts, so uniform sampling is exact. The behaviour-weighted version is near-exact: it ignores that past hands constrained past choices.

## Size estimate
- **Game length:** about 22–30 rounds.
- **Decisions:** about 80–110 per game, with forced single-option acts skipped.
- **Branching:** Walk has 3 options; Act has 2–4.
- **Action ids:** 9 in total: Stay, Left, Right, Place-1 to Place-5, Wait.
- **Playout cost:** a random playout is about 1 ms in Python.
- **Record size:** about 2,500 tokens.

## Risks
- **The answerer controls every comparison,** so hidden information may matter mainly through geometry. Test by measuring how much seeing the rival's hidden information helps.
- **Flags may dominate mates,** or sentry 5s may be too strong. Tune the dial count (4–6) and the deck composition.
- **Walkers sharing a table may ping-pong.** This is bounded by deck size, but long runs could be dull.
- **Prep may be noise.** If so, raise its value to 4 or remove it.
- **Some games may end before 40 decisions,** for example after early mates. Check the distribution.

## Mechanics tags
spatial pursuit on a ring; cumulative per-table clocks; delayed sealed replies; beat-the-visible-card comparison; tug-of-war markers; deck-life economy; hidden objective; scripted meta-habit opponents
