# Spurious Hands

Two players (Player 0 and Player 1, written P0 and P1 in the log) judge auction lots against a hidden ledger over {E} eras ({LOTS} lots: {NE} per era).

## The hidden ledger (never shown)
- Families (roster in order: Abel, Aske, Bard, ... {LASTF}; {F} families): each family **turned to forgery** in a secret year 1-{Y}, or never (60% never, otherwise any year equally likely).
- Cities ({CITIES}): each city ran a **workshop** starting in a secret year 1-{Y}, or never (50% none).
- A lot's chain lists entries family/city/year. An entry is **bad** if its family had turned by that year (turn year <= year) or its city's workshop was running (start <= year <= start + 2). A lot with any bad entry is **forged**; otherwise **genuine**.

## Setup
Each player privately gets a dossier: the exact turn year of 2 random families (shown in your position).

## An era (e = 1..{E})
- Each purse becomes {PURSE} coins plus up to 3 coins carried from the last era.
- Lots are called one at a time; the caller alternates, starting with P0 in odd eras and P1 in even eras.
- A lot: estimate 1-3 and min(7, 3+e) entries: a family among the first 4+4e of the roster (at most {F}), a random city, a year 1-6e, listed in year order. Value V = estimate x e; price = estimate.

The caller may first **Enquire** an entry (1 coin, at most twice per lot). The opponent sees which entry; only the caller hears the answer: the family's turn year if it is at most 6e, otherwise "had not turned by year 6e". Then the caller chooses one:
- **Buy**: pay the price; the lot goes face-down into your vault.
- **Offer**: the opponent Accepts (pays max(1, price-1), takes the lot) or Declines (lot archived). An opponent who cannot pay declines automatically.
- **Strike**: pay 1 coin; the lot's verdict (genuine/forged) is announced and the lot is archived.
- **Pass**: the lot is archived.

After every lot the **Registry** speaks: with probability 0.8 it names a random archived lot called at least 10 lots earlier whose verdict is not yet public, and says only whether it was genuine or forged (by its number: you need to remember its chain); otherwise it says whether a random family in play had turned by a random year up to 6e. (If no such archived lot exists it always does the latter.)

## Audit window (end of each era)
The era's second caller audits first, then the other player. Each may audit up to 2 face-down lots in the opponent's vault, 2 coins each (you need 2 coins and a target; then you may also stop). The verdict is public: **forged** -> the auditor scores the lot's V as a bounty and the lot is discarded; **genuine** -> the lot is certified, lies face-up and cannot be audited again. Coins left: at most 3 carry over.

## End
After era {E}'s audits all vaults are revealed. Score = V of genuine lots in your vault + bounties. Player 1 adds 0.5. The higher score wins.

## What you can see
The position shows the era, purses, bounties, your dossier, the lot being called (its chain, enquiries made on it, the pending choice), the numbers of the face-down lots in both vaults, and certified lots with their chains. It does not show archived chains, the chains of face-down vault lots, past verdicts, registry announcements, enquiry answers or offers: those appear once, in the game log.
