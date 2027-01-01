# Ransom Assize

Two border houses, Ash (Player 0) and Briar (Player 1), swap blocks of hooded hostages at a fair. Each receiver must unhood one hostage it receives, which fixes how much that crossing is worth and may send the hostage home. Random writs later judge old crossings by who holds most of their members now.

## Hostages
- {N} hostages, numbered 1-{N}. Hostages 1-{HN} are Ash-born, {HN1}-{N} are Briar-born. Number and birth house are public.
- Each hostage has a hidden **rank** 1-4, rolled by chance (uniform) and known only to its birth house.
- Each house keeps a **row** of hostages, in order, face-down. Both rows (numbers and order) are always visible. At the start each house's row holds its own born hostages in random order.
- A row never holds more than {CAP} hostages: a hostage that would enter a full row enters the other row instead (at a random gap).

## A turn
There are {T} turns. Ash moves on odd turns, Briar on even turns. On its turn the active house:
1. **Unhoods** (not on turn 1) the crossing the other house sent last turn: it chooses one of its {B} members as the crossing's **Witness**. The Witness's rank is shown to both houses and becomes the crossing's **weight** (1-4).
   - If the Witness was born to the sender, it is **ransomed**: it goes back to its birth row and is **re-hooded** (chance rolls a fresh rank, seen only by its birth house).
   - Every other member, and a Witness that was not ransomed, enters the active house's row one at a time, in the announced order, each at a uniformly random gap. A ransomed Witness enters its birth row the same way.
2. **Sends** a block of {B} consecutive hostages from its own row, starting at one of the first 25 positions. The block crosses face-down to the other house as **crossing t** (t = the turn number); its members are announced in row order.
3. **Writs.** Chance issues two writs. Each cites one crossing, chosen uniformly among crossings sent at least {A} turns ago that have at least {MINR} members in each row right now (no writ if there is none). Each is due at the end of turn t+{D}.
4. **Rulings.** Each writ due now rules on its crossing: the house whose row holds more than half of the crossing's {B} members ({HALF} or more) scores the crossing's weight, doubled if its row also holds that crossing's Witness. Otherwise nobody scores. Members still in transit count for nobody.

## End
After turn {T}, Ash unhoods crossing {T} and every pending writ rules. The higher score wins; Briar has komi 0.5 (no draws).

## What you can see
The position shows the turn, both rows (numbers, in order), the current ranks of your own born hostages, the members of the crossing in transit, the pending writs (number, cited crossing, due turn) and both scores. It never shows the members, Witness or weight of a past crossing, ranks shown at earlier unhoodings, ransoms or past rulings. Those appear once, in the game log. To know who holds a cited crossing you must remember its members.
