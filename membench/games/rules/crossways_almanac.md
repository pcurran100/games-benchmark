# Crossways Almanac

Two augurs, P1 (Player 0) and P2 (Player 1), send pilgrims through a four-road crossing while an oracle speaks omens that count traffic in old frosts. Each augur pledges a side on omens and steers the traffic.

## Pilgrims
- Every pilgrim has a **guise** (grey, ochre, blue, white, red), an **entry road** (North, East, South, West) and a hidden **gift** (salt, wine, iron, wool). Chance draws each uniformly and independently.
- Each player holds 4 pilgrims (guise, entry and gift known only to the owner) and draws a replacement after sending one.
- **Wanderers** are pilgrims passing by chance; nobody knows their gifts.
- Every passage (sent or wandering) takes the next number #1, #2, ... Its guise, entry and exit are public; its gift is hidden (the sender knows its own).

## A frost
There are {F} frosts. P1 leads odd frosts, P2 even frosts.
1. **Oracle.** Chance speaks two omens, numbered in sequence: "Omen n (value v, due frost B): counting {ANCHORS} and frosts t-B, pilgrims [P] shall outnumber pilgrims [Q]."
   - t is the current frost; B = min(t + d, {F}) with d uniform 0-3. Each anchor frost is uniform over the earlier frosts (frost 1 has none{ANCHOR2}).
   - P and Q share one shape: a road part ("entering by R" or "leaving by R") and optionally "in guise G" or "bearing K". Each R, G or K is either named or a reference: "the road #j entered by / left by", "the guise of #j", "the gift of #j", with j uniform over all earlier passages. At most 2 references per omen. When both roads are named they differ.
   - v = 1 + number of references + 1 if the shape has a gift.
   - The lead pledges KEEP or BREAK on the first omen, the other player on the second; the pledger's opponent holds the other side.
2. **Passages.** Six turns, alternating, lead first. On a turn you either
   - **send** one of your pilgrims out by a road other than its entry (its guise, entry and exit are announced), then draw a replacement; or
   - **consult** (at most once per frost): choose an open omen with a reference to a gift that is not yet public; that gift is unveiled.
   After every turn one wanderer passes. It enters by the road just used as an exit (a random road after a consult), with a random guise, a random exit other than its entry, and a hidden gift.
3. **Verdicts.** Each omen due this frost counts its frames (its anchor frost(s) plus frosts t-B of the frost it was spoken in). A sent pilgrim counts 3, a wanderer 1. If P's count is strictly greater than Q's the omen is KEPT, otherwise BROKEN. The holder of the winning side scores v. The referee announces both counts and every referenced gift, and for each gift clause lists the numbers of the in-frame pilgrims that match the clause's road part and bear that gift (the others matching the road part do not bear it).
4. **Toll.** Chance names one pilgrim that passed at least 3 frosts ago and whose gift is not yet public, and unveils its gift.

## End
After frost {F} the higher score wins; P2 has komi 0.5 (no draws).

## What you can see
The position shows the frost, the lead, the scores, your hand, the open omen stones (number, value, due frost and who holds KEEP) and the next passage number. It never shows past passages, omen words, anchors or references, partial counts, your sent pilgrims' gifts, or unveiled gifts and verdict lists. Those appear once, in the game log.
