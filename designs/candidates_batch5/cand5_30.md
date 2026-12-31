# Pairing Night

## Pitch (2 sentences)
Two rival town chess clubs meet once a year for six years. Captains field hidden-strength members through a defender/challenger pairing protocol, where every lost game exposes a member and every win only hints at one. Over the series, captains learn to manage fatigue, escalating stakes and the opposing captain's pairing habits.

## Components
- Two clubs, Ashby (A) and Brill (B). Each club has 9 member tiles labelled a–i (for example "A-c").
- Each club secretly assigns the ratings 1–9, one per tile, by random shuffle. Both clubs hold the identical rating set.
- A year track with table values 1,1,2,2,3,3.
- Tired markers.
- A score track.

## Rules
**Setup.** Chance shuffles ratings 1–9 onto each club's nine tiles. You see your own ratings. Opponent tiles are face down. Ashby starts odd years and Brill starts even years. The game lasts exactly 6 Years.

**A Year** proceeds in these steps. S is the start player and O is the other player.
1. **Rumours (chance).** Each player privately learns the band of one opponent member chosen uniformly among the opponent's face-down tiles. The bands are Low (1–3), Mid (4–6) and High (7–9). If no face-down tiles remain, skip this.
2. **Defenders.** S names one of its members as Defender. Then O names its Defender.
3. **Offers.** S names two different members, one decision each, as Challengers against O's Defender. S's own Defender cannot be offered. Then O offers two Challengers against S's Defender in the same way.
4. **Picks.** S picks which of O's two Challengers faces S's Defender. Then O picks one of S's two Challengers.
5. **Open table.** The two unpicked Challengers play each other.
6. **Resolution.** Strength = rating, minus 3 if the member played at any table in the previous Year ("Tired"; this is public).
   - Higher strength wins the Year's table value.
   - At a Defender table, ties go to the Defender.
   - At the Open table, a tie scores nothing.
   - The loser's tile is turned face up permanently. After an Open tie, both tiles are turned face up.
   - Only winners and revealed tiles are announced. A winner's rating stays hidden.

Face-up members may still play. Any member may play any Year, Tired or not.

**Laurels.** After Year 6, each member with at least 2 wins and no losses scores +2 for its club.

**End.** Highest total wins. If totals are tied, more points in Year 6 wins. Otherwise the game is a draw.

**Bound.** Exactly 48 decisions (8 per Year). Each decision has 2–9 options.

**Observations.** Every event is one public line, for example:
- "Y4 Brill defends B-g"
- "Y4 Ashby offers A-c vs B-g"
- "Y4 Open: A-e beats B-a(2)"

Rumours are private lines.

At game end, all tiles are flipped. This is logged as one line for the records and has no effect on the score.

## Hidden information and chance
- **Each side's hidden information:** the ratings of its own face-down members.
- **Gradual reveal:** information leaks in three ways.
  - Losses expose exact values.
  - Wins give lower bounds. "B-g beat A-c(5) as Defender" means B-g ≥ 5, or ≥ 8 if B-g was Tired.
  - Rumours give bands.
- **Card counting:** both clubs hold 1–9, so every revealed value narrows the rest.
- **Role of chance:**
  - The shuffle decides which label hides which value. It never decides who has better members.
  - Rumours decide what you learn.
  - Chance therefore shapes knowledge, not material.

## Why it is strategically deep
Each Year is a small sequential game with several interacting tensions.

- **The pick advantage.** A Defender's captain chooses its opponent, so defending is an advantage. But the Defender is named first and openly, so it invites a tailored attack.
- **The Open table.** It is decided by what both captains reject. When you offer two Challengers, you also choose which member might reach the Open table. When you pick, you choose which of your opponent's members goes there.
- **Fatigue.** Fatigue creates a rotation puzzle across six Years: 18 slots spread over 9 members. Rising table values pull stars toward Years 5–6. Laurels reward running a star repeatedly without exposing it.
- **Information economy.**
  - Losing with a 1 reveals little that counting had not already shown.
  - Winning with a Tired 9 gives away a lot ("≥ 7 when Tired" means it is 9 or 8).
  - Strong players lose cheap tables on purpose to stay opaque.

## Competing plans and room for creativity
- **Bank early.** Spend high members in Years 1–2 to bank 4–6 points while the opponent hoards. Then defend late with Mid members the opponent cannot read.
- **Hoard.** Throw Low members into Years 1–3, revealing only junk. Arrive at Years 5–6 with fresh, unread stars. This plan peaks at 18 points in the last two Years.
- **Laurel run.** Win twice with one 8 or 9 in Years 2 and 4, or 4 and 6, never Tired. Use decoys elsewhere. This is worth +2 plus the tables.
- **Interrogation.** Offer revealed or Tired members to force the opponent's unknowns onto the Open table. Use the results to map their club before the 3-point Years.

**Open positions.** Typical example: in Year 3 you hold a fresh unread 7 and a fresh unread 6, and the opponent's Defender has only "won as Defender vs a 4" behind it.
- Offering the 7 plus a revealed 2 is about as good as offering the 6 plus the 7.
- The first keeps the 6 hidden. The second guarantees a strong Open table.
- Naming a revealed 1 as a pure decoy Defender is clearly bad only if the opponent has spare strength to tie up.

**Deviations from principle.**
- Normally you pick the Challenger you can beat. A strong player sometimes picks the dangerous one instead, to keep it off the Open table where their own strong rejected member is waiting.

## What a strategy book would say
1. **Never field a star in consecutive Years.**
   - Exception: the opponent's remaining fresh members are all revealed Lows, so a Tired 9 (strength 6) still wins safely.
2. **Defend with a member whose bound is ambiguous**, such as an unread Mid.
   - Exception: in Year 6, defend with your revealed 9. The opponent must burn two members to contest it, which wins the Open table for you.
3. **Offer one real threat and one decoy.**
   - Exception: when the Open table is worth 3 and your decoy would meet their hidden star there, offer two threats.
4. **Pick the Challenger you know you beat.**
   - Exception: when the rejected Challenger would beat your own best Open candidate, which costs more than the table you save.
5. **Lose cheap tables with cheap members.**
   - Exception: when trailing by more than the remaining Laurel swing, information no longer matters. Fight every table.
6. **Count the 1–9 set every Year.** The last unrevealed High is usually the opponent's unpicked Challenger.
   - Exception: Tired modifiers break naive counting.
7. **Plan for Laurels.**
   - Exception: a member with two wins should still sacrifice its Laurel to block a 3-point loss.

## Learnable structure and skill curve
**First-game mistakes** and what they cost:
- **Playing stars every Year.** The player walks into fatigue losses that expose 8s and 9s. This costs roughly 4–8 points.
- **Ignoring escalation.** Winning 1-point tables with the 9 then losing 3-point tables.
- **Offering two strong Challengers.** This donates the Open table.
- **Not counting.** Treating unknowns as average when only Highs remain.

**Lessons from 3–10 games:**
- A rotation schedule (stars in Years 2/4/6 or 1/3/5, Mids in between).
- Decoy offers.
- Reading bounds from wins.
- That the Open table is decided by rejects.
- A sense of when a Laurel run is affordable.

**Why the lessons transfer.**
- The rating set is identical every deal.
- Only the labels change, so lessons are about roles and timing, not about one deal.
- The rules state the fatigue and escalation numbers but not their interaction, nor the subtle advantage of the Open table. These have to be discovered.

**What one record shows.**
- One record is about 100 lines and 1,500 tokens.
- It ends with a full flip, so a reader can replay every Year with all ratings visible.
- From this a reader can see:
  - "I lost Y5 because my 9 was Tired."
  - "Their Y1–3 defenders were 1, 2, 3."
- Several records fit in one prompt.

**Measurement.**
- Mean score margin per game against each fixed opponent.
- Games needed to reach 55% wins against a medium MCTS.
- Tokens spent.
- Ablation: with versus without past records.

## Exploitable opponent styles
1. **Fresh-Ace Defender.**
   - Habit: always defends with its highest untired member.
   - In records: Defender ratings are always its top fresh value.
   - Exploit: offer junk against its Defender and put your strength into the Open table.
   - Gain: about +0.15.
2. **Hoarder.**
   - Habit: never fields 7–9 before Year 4.
   - In records: early losses are all 1–5.
   - Exploit: bank early with Mids, then spread your stars thinly across Years 5–6, keeping them rested.
   - Gain: about +0.15.
3. **Known-Picker.**
   - Habit: always picks the offered Challenger with the lower known value or bound.
   - In records: picks visible against the final flip.
   - Exploit: pair a revealed Low with your star to steer the star to the Open table.
   - Gain: about +0.12.
4. **Panic When Behind.**
   - Habit: when trailing by 4 or more, it offers its two highest fresh members.
   - Exploit: defend with a sacrificial Low. Its stars become Tired before Year 6.
   - Gain: about +0.10.
5. **Mirror (adaptive).**
   - Habit: schedules its 9 in the Year where your 9 played last game.
   - Exploit: shift your schedule by one Year.
   - This is visible only by comparing consecutive records.

**The ladder.**
- A match uses rung styles that switch. Example: Hoarder for games 1–3, then Fresh-Ace, then Mirror.
- A switch shows immediately in the first Year's flipped Defender values.
- A player who keeps exploiting the old habit loses about the same amount it gained.

**Why balanced play resists a fixed counter.** Every counter-strategy has an answer:
- Junk offers lose to low Defenders who steal the Open table.
- Decoy offers lose to dual-threat offers.
- Front-loading loses to Hoarding.
- Mixed rotation and Defender choices leave no fixed best response.

## Seat balance
- The start player alternates each Year. Each player starts one Year of each value: Ashby starts Years 1, 3, 5 and Brill starts Years 2, 4, 6.
- Going second gives an information edge at every step, so alternation evens it out.
- The tie-break on Year 6 points favours neither player structurally.
- If self-play shows a skew, the fix is to let P1 win Year-6 total ties.

## Why simple play loses
- **Greedy play** (strongest fresh member wherever it gains now) empties its stars into 1-point Years. It tires its best members before the 3-point Years and exposes them.
- **Random play** ignores fatigue and the pick edge.
- **First-legal play** is fully predictable.
- Searchers that count the set and schedule rotation should beat all three by a wide margin (expected ≤ 30%).

## Closest existing games and how this differs
- **Team-tournament pairing procedures** (wargame team events) also use defenders and choice among attackers. But there the matchups are public. Here strengths are hidden, revealed only by loss, and fatigued across a six-Year schedule with rising stakes and Laurels.
- **Stratego** also features hidden ranks revealed by contact. But there is no board, no movement and no capture here. Contact is chosen through a sequential pairing protocol, and a winner stays hidden.
- **Goofspiel and War** compare values, but simultaneously and with sealed bids. Here every choice is sequential, and the opponent chooses your matchup.
- **Benchmark list:** none of the listed designs uses pairing protocols, persistent bounded unknowns or fatigue scheduling.

## Determinization sampler
- **Constraints per opponent tile.** Each face-down opponent tile has an allowed set built from:
  - lower bounds from wins (Tired-adjusted, ≥ for Defender ties, > otherwise);
  - its Rumour band;
  - exclusion of the values already revealed.
- **Exact uniform sampling.** Use a DP over subsets of the 9 values: count[i][mask] = ways to assign tiles i..n. This is 512 × 9 states. Then sample sequentially using those counts.
- **Opponent's private Rumour history.** Re-draw the targets uniformly among the tiles that were face down at each Year. Their bands are then determined by the sampled ratings.
- No rejection sampling is needed.

## Size estimate
- **Decisions:** exactly 48.
- **Branching:** 2–9, averaging about 6.
- **Action ids:** 11 (select member a–i, pick first or second offered).
- **Chance nodes:** 12 (2 per Year).
  - The shuffle can be emitted as 9 sequential draws per club, each with ≤ 9 outcomes.
- **Playout:** under 0.5 ms in Python.
- **Record size:** about 100 lines, roughly 1,500 tokens including the final flip.

## Risks
- **Narrow decision space.** It may be too solvable. Add a fourth table if open positions fall under 20%.
- **Tie-break frequency.** Ties on total score may decide too many games. If so, adjust the Laurel value to 3.
- **Elo span.** The skill ladder may compress if counting dominates. In that case, raise the fatigue penalty to −4.

## Mechanics tags
Hidden values, sequential pairing, defender/challenger choice, deduction from bounds, set counting, fatigue scheduling, escalating stakes, opponent modelling, adaptive opponent ladder.
