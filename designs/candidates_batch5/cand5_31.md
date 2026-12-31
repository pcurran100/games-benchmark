# Robbing Moon

## Pitch (2 sentences)
Two beekeepers spend a twelve-month calendar filling three hives each with face-down nectar and hidden Stings, then choose between harvesting early, hoarding for big size bonuses, or robbing the rival's hives during Mild and Dearth months. Robbing is never a blind guess. Where an opponent hides its Stings, when it harvests and when it springs its traps are conditional habits. They repeat month after month, and every finished record lays them bare.

## Components
- **Calendar:** 12 month cards. Month 1 is Flow and month 12 is Dearth. The other ten (3 Flow, 5 Mild, 2 Dearth) are shuffled face down.
- **Decks:** each player has an identical 14-card deck: nectar 1,1,1,2,2,2,3,3,3,4,4 (total 26) and 3 Stings.
- **Hives:** each player has three hive spaces (A, B, C), each holding up to 5 cards.
- **Score track.**

## Rules
**Setup.** Each player shuffles their deck face down. Shuffle the ten middle month cards. Scores start at 0.

**Months.** There are 12 months. Reveal each month card as its month begins. Each month has four turns that alternate between players. P1 takes the first turn in odd months and P2 in even months.

**Actions.** On your turn, take exactly one action:
- **Forage:** draw 2 cards in a Flow month, otherwise 1. You may draw fewer if your deck runs out; Forage is illegal with an empty deck. Look at each card and place it face down on top of one of your hives that holds fewer than 5 cards. If all your hives are full, discard the card face down.
- **Inspect:** choose an opponent hive and a position in it (1 = bottom). Look privately at that card.
- **Raid:** not allowed in Flow months, and at most once per player per month. Choose an opponent hive holding at least one card. The defender privately chooses one of two responses:
  - **Trigger** (legal only if that hive holds a Sting): reveal and discard one Sting from the hive. The raid ends and the raider loses 3 points.
  - **Yield:** the lowest nectar card in that hive passes face down to the raider. In Dearth months the two lowest pass. Ties go to the lower position. Stings are never yielded. The raider looks at the received cards and places them as in Forage.
- **Harvest:** not allowed in Flow months. Reveal one of your hives holding at least one card. Score its nectar total plus a size bonus: 3 cards +1, 4 cards +3, 5 cards +6. Stings count as cards for the bonus. Discard the hive.
- **Rest:** do nothing.

**Observations.** Every drawn or received card gets a public serial, e.g. "P2-c07". Both players see:
- every action taken,
- which hive and position each serial goes to,
- which card is inspected,
- triggers and raid results,
- harvest reveals,
- all hive and deck sizes.

You also see your own cards and every card you inspected or received. The defender's choice to Yield looks exactly like having no Sting in that hive. At game end all cards are revealed for the record.

**End.** The game ends after month 12. Each unharvested hive scores its nectar total, with no size bonus. The higher score wins. Ties go to the player with more cards in hives; if still tied, P2 wins.

**Bound.** There are 48 actions, at most 28 own-card placements, and at most 24 raids with up to 3 sub-decisions each. That gives a hard limit of 148 decisions. Typical games run 75–95.

## Hidden information and chance
- **Hidden from the opponent:** your hive contents and your deck order. Each player hides their own cards, and the opponent uncovers them gradually through Inspects, yields, triggers, harvests and card counting against the known 14-card deck.
- **Hidden from both players:** the order of the middle ten months, revealed one month at a time.
- **Role of chance:** the decks are identical, so chance decides the order of a player's cards, not their total value. Chance mostly determines when a player gets Stings and 4s and which months come next. That shapes what players know and when, not who holds more.

## Why it is strategically deep
- **Hives are both banks and targets.** A five-card hive is worth a +6 bonus. A Dearth raid on it removes two cards and drops the bonus to +1, a swing of about 11 points.
- **Stings protect but cost.** A Sting defends its hive but occupies a slot and scores nothing. Triggering it also shrinks the hive, so each trigger trades bonus for denial.
- **The calendar bites.** Harvests and raids are illegal in Flow, the remaining month mix is countable, and month 12 is always Dearth.
- **Many interacting judgments.** The defender decides whether to spend a Sting now or save it for a two-card Dearth raid. The raider weighs a known card from an Inspect against a guess about placement patterns. Players count cards: once all three opponent Stings are accounted for, every hive is open.
- **Deep inference rewards search.** Inferring Sting locations from placement order is hard, and a 1000-simulation searcher sees much more of it than a 10-simulation one.

## Competing plans and room for creativity
1. **Hoarder:** fill two hives to five cards and harvest in late Mild or Dearth months for +6 each. Keep Stings inside the big hives.
2. **Robber:** keep hives small and harvest quickly so there is little to steal. Spend actions on Inspect and Raid, especially in the three Dearth months.
3. **Trapper:** grow one hive as visible bait with two Stings in it and hoard elsewhere. Make the opponent pay −3 per probe.
4. **Late banker:** forage hard in Flow, then harvest everything across months 9–12, timing the last Dearth so the opponent has no raid left.

**Positions where two moves are about equally good.** Take a Mild month with your opponent holding a 4-card hive of unknown contents. Inspecting position 1 and raiding blind can have near-equal value. Harvesting your own 3-card hive now (+1 bonus, safe) and foraging toward five can also be close. In a Flow month with one hive full, it matters which hive gets your 4. Stacking the bait hive buys a credible decoy; spreading builds a second bonus hive. Neither is clearly better.

**Deviations from principle.** When the opponent's three Stings are already accounted for, "never raid a hive that just received a card in Dearth" is wrong. When the opponent has used its raid this month, holding a 5-hive one more turn is right, against the usual "harvest at five" advice.

## What a strategy book would say
1. **Harvest at five cards; four if Dearth is coming.**
   *Wrong when* you are ahead late with the opponent's raid already used this month. Wait and forage one more card.
2. **Keep a Sting in any hive of three or more cards during Mild and Dearth months.**
   *Wrong when* every opponent raid slot is gone. The slot is better filled with nectar.
3. **Save triggers for Dearth raids, which take two cards.**
   *Wrong when* a Mild raid would break a 5-hive's +6 bonus.
4. **Inspect bottom cards; early placements are where players hide Stings.**
   *Wrong against* a player who places Stings late, on top.
5. **Forage in Flow because the draw doubles.**
   *Wrong when* your hives are nearly full. Inspect instead to prepare Dearth raids.
6. **Count Stings: once all three are out, raid freely.**
   *Wrong when* you trail and need to bank instead. A raid costs tempo you do not have.
7. **Raid hives whose minimum card is likely high, not the biggest hive.**
   *Wrong in Dearth against a 5-hive.* There the bonus collapse matters more than the card stolen.

## Learnable structure and skill curve
**First-time mistakes.** New players make the same costly errors:
- They harvest at one or two cards in Mild months, forfeiting bonuses worth about 8 points a game.
- They build huge hives without a Sting and lose about 11 points to a single Dearth raid.
- They raid blind into hives that are 60% likely to hold a Sting, paying −3 each time.
- They forget month 12 is Dearth, so unharvested five-hives score no bonus.
- They put Stings only in small hives, telling the opponent where not to look.

**What 3–10 games teach.**
- Time harvests to the calendar.
- Raid in Dearth after an Inspect.
- Count Stings.
- Treat placement order as a signal you leak.
- Above all, read a fixed opponent's conditional patterns.

These lessons are about deck composition (always the same 14 cards), calendar structure (always 4 Flow, 5 Mild, 3 Dearth) and opponent behaviour, not one deal, so they transfer.

**What a record shows.** A record is one event line per decision: month type, score, hive sizes and action. A final reveal maps each serial to its value. From one record a learner can see, for example: "Its Stings were c02 and c09, both in hive A, placed while A was its smallest hive. Its raids all came in Dearth when it was behind."

**Size and why the rules don't give it away.** A record is about 85 lines × 22 tokens plus the reveal, roughly 2,000 tokens, so 4–6 records fit in a prompt. The rules state the bonuses but not their value against raid risk, the calendar's timing traps, or any opponent's tendencies. All of these must be found by play.

**Measuring improvement.** Measure mean score margin per game against each fixed opponent over 10–20 games. Count the games needed to reach a 60% win rate, and compare learning curves with and without carried records.

## Exploitable opponent styles
1. **Sting in the smallest hive.** It always places a drawn Sting into its smallest hive.
   - *In records:* the final reveal shows Stings at positions placed when that hive was smallest.
   - *Exploit:* raid only its large hives, skip Inspects, and play Dearth raids aggressively.
   - *Gain:* about +0.15 score.
2. **Never triggers when ahead.** It saves Stings while it leads.
   - *In records:* yields from hives that held Stings, at moments when it was ahead.
   - *Exploit:* while it leads, raid its biggest hive every Mild and Dearth month.
   - *Gain:* about +0.12.
3. **Panics when behind after month 8.** It then harvests any hive of two or more cards immediately.
   - *In records:* runs of small harvests late in the year.
   - *Exploit:* stop spending raids on it and hoard toward +6 bonuses, since it forfeits its own.
   - *Gain:* about +0.10.
4. **Revenge raider.** After being raided, it raids the hive that received the stolen card on its next legal turn.
   - *In records:* a raid always follows a raid, with the target matching the placement line.
   - *Exploit:* put the stolen card in a hive holding a Sting.
   - *Gain:* about +0.13 (each −3 sting is a 6-point swing).
5. **Fours on top.** In Flow it always puts 4s on its tallest hive.
   - *Exploit:* Inspect the top position and raid when the minimum is known to be high.
   - *Gain:* about +0.08.

**Why balanced play is not exploitable.** A balanced player mixes Sting placement across hive sizes and positions and makes trigger decisions by value, not by score state. It harvests by calendar count. No fixed counter, whether always raiding, never raiding, or always inspecting first, beats it: each counter has a cost (−3 stings, lost tempo, forgone bonuses) that the balanced player punishes.

## Seat balance
- Starts alternate by month. P1 takes the double Flow draw first in month 1.
- P2 moves first in Dearth month 12, but P1 has the final turn of the game, an unraidable last harvest.
- P2 wins ties as partial compensation.
- If self-play shows P1 above 55%, give P2 a starting point (tuning lever). The bonus thresholds are a second lever.

## Why simple play loses
- **Greedy one-move lookahead** harvests the moment it is legal, giving up about 8 bonus points. It also raids whenever the expected card is positive and walks into Stings.
- **Random play** raids blind and harvests tiny hives.
- **First-legal-move play** forages until its deck is empty and then rests, so its hives are robbed and it scores no bonuses.

Each should score well under 35% against search.

## Closest existing games and how this differs
- **Skull.** It also has face-down stacks containing traps. But there is no bidding or claim-and-flip: the attacker never chooses cards. Yields are automatic lowest-value cards, the defender privately decides whether to spend a trap, and stacks are point banks with size bonuses.
- **Push-your-luck harvest games** (e.g. Port Royal-style banking). Banking and timing are similar, but here the risk comes from an opponent's hidden traps rather than a deck bust.
- **Tell Season and Floodbell** (this benchmark). Tell Season uses shared stacks with a claiming Seal; Robbing Moon's stacks are private, raided only through automatic lowest-card yields. Floodbell has a raiding Ringer on a tower; Robbing Moon has symmetric roles, a calendar gating actions, and trigger/yield economics.
- No other benchmark design uses this placement–raid–harvest loop.

## Determinization sampler
Viewed from player P, the unknown cards are:
- the opponent's 14-card multiset, minus cards P has seen (inspected, received, triggered, harvested);
- P's own deck order;
- the unrevealed months.

The opponent's unknown hive slots, face-down discards and deck are filled by a uniform random permutation of the remaining multiset. The only hard constraints are already-revealed identities, so the fill is exact. P's own deck and the remaining months are shuffled. This takes O(30) operations with no rejection.

## Size estimate
| Measure | Estimate |
|---|---|
| Decisions per game | 75–95 (hard bound 148) |
| Branching factor | 2–20 (Inspect up to 15) |
| Distinct action ids | 29: Forage 1, Rest 1, Raid 3, Harvest 3, Inspect 15, Place A/B/C/discard 4, Trigger/Yield 2 |
| Random playout | about 1–2 ms (fewer than 150 steps, integer state) |
| One full game record | about 2,000 tokens |

## Risks
- **Pass-heavy endgames.** Mitigated by Inspect always being useful.
- **Over-strong Dearth raids.** Tune via the once-per-month limit and the −3 sting penalty.
- **Hoarding may dominate if Stings are too protective.** The lever is 2 or 3 Stings per deck.
- **Last-turn advantage for P1.** Tie rule plus a starting-point lever.
- **Inspect may be too strong.** The lever is to restrict it to top or bottom positions only.

## Mechanics tags
Hidden stacks; trap cards; calendar-gated actions; push-your-luck banking; card counting; raiding; conditional opponent habits; seat alternation.
