# Hearsay Hustings

Two candidates for mayor, **Red** (Player 0) and **Blue** (Player 1), plant secret tales and slurs in a village of {V} villagers. Rumours spread neighbour to neighbour; every villager votes by what it heard, from how many trusted tellers, and whom it has learned to distrust. The game lasts {S} seasons of {T} turns.

## The village (public, fixed)
Each villager has a household of 1-3 votes (drawn at the start and shown in the position) and these neighbours:
{MAP}

Village matters: {MATTERS}. Red's agent starts at {RED}, Blue's at {BLUE}. Agents stay where they are between seasons.

## Cards
- A **tale** has one matter and a weight 1-3 and always favours its owner. A **slur** names one villager.
- Each season each player is privately dealt 6 tales from their own 9-card season deck (the 3 matters in the air x weights 1, 2, 3) and 2 slurs naming two different random villagers. Unplanted cards are discarded unseen at the season's end.
- A planted card gets a public id: owner, season and plant order (R3b = Red's 2nd plant in season 3). Plant lines say whether it is a tale or a slur, never its content.
- **A tale's content stays hidden until its matter is next in the air**: it is revealed to both players at the start of the first later season in which its matter is drawn. A slur's target is revealed at the end of its season.

## A season
1. Chance draws 3 matters **in the air** (public). Hidden tales of earlier seasons on these matters are revealed. Then the deals.
2. {T} turns, alternating; Red moves first in odd seasons, Blue in even seasons. On your turn take one action:
   - **Walk** to a neighbour of your agent's villager.
   - **Plant** a hand card at your agent's villager, who hears it from you. A slur may not name that villager.
   - **Gather**: your agent's villager meets each of its neighbours in turn, in the order listed above.
   - **Listen**: your agent's villager privately tells you, for each matter in the air, its earliest trusted tale on that matter (id and weight) or "none", and its current grudge.
3. **Fate**: after every second turn chance picks a villager and one of its neighbours, and the two meet.
4. **Election**, then the planted slurs of the season are revealed.

## Meetings
Every villager keeps, forever, a list of (rumour, teller) pairs in the order heard. When u and w meet, at the same time:
- u tells w the rumour u heard most recently among those that have not yet passed between u and w (in either direction);
- w tells u a rumour by the same rule.
Either may have nothing to tell. Candidates are tellers too (when they plant). Slurs travel exactly like tales.

## Grudges and trust
A villager holds at most one grudge. When v hears a slur naming X (X not v) from a teller who is not v's current grudge, v's grudge becomes X. A telling is **trusted** while its teller is not v's current grudge; candidates are always trusted. A new grudge can therefore cut, or restore, every telling by one neighbour, from any season.

## Votes
Only tales on matters **in the air now** count, from any season. For villager v, each such tale adds weight x (number of distinct trusted tellers, at most 3), plus for Red, minus for Blue. The earliest trusted telling (by hearing order) of any counted tale counts its weight once more. Positive total: the household votes Red; negative: Blue; zero: nobody. Every vote is announced. The player who moved second this season adds {KOMI} (komi). Votes add up over the seasons.

## End
After season {S} the higher total wins. Equal totals go to the player who moved second in season {S}.

## What you can see
The position shows the households, the matters in the air, both agents, the season and turn, the vote totals and your own hand. Everything else (who heard what from whom and in what order, grudges, revealed contents, your own planted cards, your Listen reports, past elections and matters) appears once, in the game log, and must be remembered.
