# Quillwort Hearings

## Pitch (2 sentences)
Two botanists each hold four seed packets with five hidden traits, and every turn each must publicly certify one trait of one packet, scoring survey demands while making that packet easier for the rival to seize. Each round a Hearing names one random old certification by its round and turn. The packets that were in that botanist's hand at that moment and shared the certified trait are pulled out of the vaults, so a forgotten turn from 20 rounds earlier can decide what is safe to bank today.

## Components
- **Packets.** Each packet has a public serial (S01, S02, …) on its back. It has five traits, fixed when the packet is created:
  - Family (6 values)
  - Zone (6 values)
  - Season (4 values)
  - Habit (3 values)
  - Vigour (1–4)
- **Crate.** Unborn packets, created when drawn.
- **Shelf.** Returned packets, in first-in first-out order, face down.
- **Two vaults.** Capacity 5 at load 1.
- **Demand row.** Three cards, each naming one trait value. Family and Zone demands are worth 3, Season and Vigour 2, Habit 1.
- Score tokens and a round marker.

## Rules
**Setup.** Each player is dealt 4 newly created packets. Three demands are drawn. Player 1 starts round 1, and the starter alternates every round. The non-starter of round 1 receives 0.5 points, which only breaks ties.

**Round.**
1. **Call.** From round 7 on, chance picks one disclosure from rounds ≤ r−6, uniformly. It is announced only by its time and actor, e.g. "Hearing calls Round 9, turn 3 (Player 2)."
2. **Turns.** Eight turns alternate, four per player.
3. **Ruling** (see below).

**Turn.** Choose exactly one of the following.

*Disclose.* Choose a packet in your hand and one trait, then announce its true value.
- The disclosure is **fresh** if that trait of that packet has not been disclosed or confirmed since the packet was last sealed. Otherwise it is **stale**, and you lose 1 point.
- A fresh disclosure that matches a demand takes that card's points, and chance draws a replacement demand.
- The first fresh disclosure in a round that matches the called disclosure's trait value scores 3 (the **precedent**).
- Disclosing **Vigour**, fresh or stale, banks the packet into your vault if the vault has room.

*Claim* (allowed only if your vault has room). Name one packet in the opponent's hand, two different traits, and a value for each.
- If both values are true, the packet moves to your vault, you score 1, and both values count as confirmed.
- Otherwise the opponent scores 2. Nothing else is revealed.

**Draw.** Whenever a hand falls below 4 packets, its owner draws: first the oldest Shelf packet, otherwise a new packet from the Crate. The drawer sees all of its traits. Everyone sees its serial.

**Ruling.** Let the called event be player p disclosing trait A = v of packet S.
- **Implicated** packets are the packets in p's hand at that moment whose trait A equals v. S is always implicated.
- Every implicated packet now in a vault moves to the back of the Shelf and is **sealed**: none of its traits count as disclosed any more.
- The ruling line lists the moved packets.

**Observation.** You see:
- your own hand and vault, fully;
- every serial and its location;
- the demand row, the scores and the current call;
- one line per public event.

Every disclosure line also lists the discloser's hand serials, for example: "R12 t5: P1 [S04 S11 S17 S23] discloses S11 Zone=Bog, fresh, fills demand (+3)." Draw details are private to the drawer.

**End.** The game ends after the last round (48 rounds at load 1). Each player's score is their tokens plus the Vigour of every packet in their vault. The higher score wins.

## Load parameter
Each player takes 8 turns every 2 rounds. Claims occur on about 10% of turns and add 3 decisions each, so there are about 1.3 decisions per turn.

| Load | Rounds | Vault cap | Call lag | Turns | Decisions | Tokens/turn | History at last decision |
|---|---|---|---|---|---|---|---|
| 0 | 12 | 3 | ≥3 rounds | 96 | ~125 | ~80 | ~7.5k |
| 1 | 48 | 5 | ≥6 | 384 | ~500 | ~82 | ~31k |
| 2 | 96 | 6 | ≥6 | 768 | ~1,000 | ~83 | ~64k |
| 3 | 192 | 7 | ≥6 | 1,536 | ~2,000 | ~83 | ~128k |

Approximate tokens per turn:

| Line | Tokens | Frequency | Per turn |
|---|---|---|---|
| Disclosure line with hand | ~32 | every turn | 32 |
| Demand fill and refill | ~30 | 40% of turns | 12 |
| Bank, draw and private draw details | ~35 | 55% of turns | 19 |
| Claim lines | ~35 | 10% of turns | 4 |
| Round header, call, ruling and precedent | ~120 per round | 1 round per 8 turns | 15 |
| **Total** | | | **~82** |

Mostly words and serials, so the token count is about 82 per turn, or about 63 per decision.

What grows with load:
- More rounds on the same persistent packets, so the pool of callable events grows linearly.
- More packets are created: about 55 at load 1, 100 at load 2, 190 at load 3.
- Larger vaults, which raise the stakes of each ruling.
- Longer packet lives and more seal cycles per packet.

## Hidden information and chance
Each player privately knows all traits of the packets they hold or have ever held, drawn or seen in their vault.

Chance:
- creates traits at a packet's birth (5 chance nodes, at most 6 outcomes each, independent and uniform);
- draws demand replacements (23 outcomes);
- picks the hearing call (uniform over eligible events, drawn as round then turn, each at most 30 outcomes).

Chance decides what is known and which old event is examined. It never decides an outcome directly, because rulings act on positions the players built.

## Why it is strategically deep
- **Exposure economy.** One public fact is safe. Two public facts make a packet a sure claim for an opponent who remembers. Players stagger which packet and which trait to certify, and the demand row pulls them toward specific second facts.
- **Banking timing.** Vigour reveals bank the packet but spend a slot in a five-slot vault.
  - Long-held packets sat in a hand during many events, so they are implicated by many potential calls.
  - Freshly drawn packets are safer to bank.
  - Claimed packets carry the opponent's event history.
- **Plans.**
  - Demand-hunting: fast exposure, many tokens.
  - Fortress vault: bank high-Vigour, briefly held packets.
  - Predator: hold claims until the opponent's packets carry two remembered facts.
  - Shelf-farming: let packets you know cycle to the opponent via rulings, then claim them.
- **Reading the opponent.**
  - Which of their vault packets a ruling will strip.
  - What they know about your resealed packets, for example because they held one earlier.
  - Whether a precedent race is worth spending a fresh fact on.

## What a player must remember
1. **Pre-seal facts of resealed packets.**
   - Appears: whenever a packet is disclosed, confirmed or held.
   - Used: when the packet is redrawn after a ruling, typically 10–30 rounds later (6k–20k tokens).
   - Value: the remembered facts make a sure claim, worth +1 and a vault packet, about a 4–5 point swing. They also tell you that your own "fresh" disclosure of such a packet leaks nothing new to the opponent, or everything.
2. **Event content for calls: serial, trait and value.**
   - Appears: every turn.
   - Used: when called, at least 6 rounds and on average about 20 rounds later (~13k tokens).
   - Value: the precedent (3 points). Also not banking or claiming an implicated packet this round, which would waste a turn and about 2.5 Vigour.
3. **Residence history** (whose hand held which serial when).
   - Used for: implicated sets.
   - Note: the hand list printed in each disclosure line is the raw context, and it later scrolls out of view.
4. **Full traits of packets you once held**, now in the opponent's hand or vault.
   - Used for: claims and end-score estimates.
   - Horizon: the whole game.
5. **Failed-claim exclusions and ruling lists.**
   - Rulings give "A = v" for listed packets and "A ≠ v" for implicated-hand packets that were not listed.
6. **Your own disclosures since each seal**, to avoid stale reveals. Mostly recent.

The position does NOT show:
- any disclosed value, or whether a trait is fresh;
- past hands, seal times or packet histories;
- the content of the called event;
- precedent values before they are matched;
- opponent traits.

Re-observation is rare. A trait reappears only when:
- its holder pays 1 point for a stale reveal;
- it is re-disclosed after a seal (about once per 20 rounds per packet);
- a ruling lists the packet, which shows a single trait;
- a claim succeeds.

## Late-reference mechanism
The Hearing names an arbitrary old turn. Its effect depends on four things:
- that turn's disclosed trait and value;
- the discloser's hand at that moment;
- the hidden traits of those packets;
- where those packets are now.

When the line was logged, nobody could know it would be called. Nobody could know either which of its hand-mates would later be banked or claimed, because relevance is created by later moves.

## Sufficient statistic and the 1,000-token note
At load 1, the decision-sufficient summary contains:
- an event list for every eligible disclosure (about 340 events × serial, trait, value; about 4 tokens each in dense code, about 1,400 tokens);
- a residence table (about 110 moves, about 500 tokens);
- per-packet fact tables for about 55 packets, including pre-seal facts and exclusions (about 450 tokens);
- packets you once held (about 150 tokens).

This totals about 2,500 tokens in a dense code and about 3,500 in a readable one. Load 2 needs about 5–7k tokens and load 3 about 10–14k.

It is not an incrementally updatable state table, for two reasons:
- Banking or claiming a packet today makes every past event in which it sat in a hand newly relevant. The summariser cannot prune an event as dead.
- Seals erase public status but not knowledge.

**Best 1,000-token note.** It keeps:
- fact tables for packets in the opponent's hand, on the Shelf and in vaults (about 350 tokens);
- residence for current vault packets (about 250 tokens);
- about 100 of the 340 events, preferring those whose implicated sets could touch current vault packets.

It still drops about 70% of callable event content. It also loses every event that becomes relevant after a later bank.

**Cost.** In roughly 2 of every 3 hearing rounds the note-player:
- misses the precedent race;
- may bank or claim into a ruling.

That is about 1.2–1.8 points per round, against final margins of about 15–25 points. I expect a 62–68% full-memory win rate.

**Printed memory-aids table.** A table of per-packet facts plus residence recovers claim value, which is about half of the memory edge. It cannot recover the per-event trait and value, which is what a call queries. Honest caveat: an adversarially dense code might reach about 1,800 tokens. That is still nearly twice the note.

## Memory value under a uniform opponent model
All of the value comes from hard constraints:
- disclosures and claim confirmations;
- failed-claim exclusions;
- ruling lists;
- private draws;
- the serials printed in each event.

No inference from why the opponent chose something is needed.

## Forced reveal: what the choice does
Each reveal does four mechanical things:
- It scores demands or the precedent if fresh.
- It costs 1 point if stale.
- It banks the packet if the trait is Vigour.
- It raises the packet's public-fact count toward claimability.

It also creates a new callable event whose implicated set is fixed by the current hand.

A "harmless" reveal is often unavailable:
- Once every hand packet has one public fact, each fresh non-Vigour reveal exposes a packet.
- Vigour is safe only with vault room and a packet worth a slot. Banking a packet implicated in this round's hearing is wasted.
- Stale reveals cost a point.
- A resealed packet may be already fully known to the opponent.

Hard constraints the reveal gives the opponent: the value itself. "Why that one?" inference, for example that the player avoided showing Zone because it pairs with a known Family, is secondary.

## Reference player
IS-MCTS samples unknown traits per packet, consistent with all hard facts. It therefore values exposure, claim odds, banking risk and precedent races correctly through rollouts.

Skill share:
- Visible to search: an estimated 85% (mechanical scoring, exposure and ruling risk).
- Concealment and signalling: about 15%.

For that 15%, Quillwort-Mini can be solved exactly:
- 2 packets each, 3 binary traits;
- claim names 2 traits;
- 6 turns, one hearing.

It has about 2×10^5 information sets, which is solvable with CFR. The memory filters run unchanged with search.

## Seat balance
- Starters alternate per round, over an even number of rounds.
- The non-starter acts last before each ruling, and this alternates too.
- The first chance at the precedent alternates.
- The 0.5 komi only breaks ties. Tune it to a 0–1 point bonus if self-play shows a skew.

## Why simple play loses
- **Greedy:** fills demands with second facts, banks low Vigour and ignores implicated sets. It is bled by claims and rulings.
- **Random:** makes stale reveals and failed claims (−2 each).
- **First-legal:** always discloses slot 1 Family, which goes stale every turn, so it loses about 1 point per turn.

## Closest existing games and how this differs
**Sleuth** (Sackson): cards with three attributes, players ask questions. Here:
- reveals are forced self-disclosures chosen by the owner;
- they score and expose;
- packets move between hands, vaults and the Shelf and get resealed.

**Clue:** there is no suggestion and no forced matching.

**Hanabi:** you do not clue the opponent's cards.

Against benchmark designs:
- **Spurious Hands:** registry verdicts on archived lots. Here, rulings depend on hand context and the shared trait, and they act on vaults.
- **Lamproom Inquest:** free testimony that can be falsified. Here, reveals are truthful and forced.
- **Writ & Tithe:** audits of contracts.
- **Seedline:** pedigree deduction.
- **Saros Seals:** staking.

None of these has the core loop of forced partial self-certification plus claims plus hand-context hearings.

## Determinization sampler
Traits are independent per packet, so every constraint is per packet:
- known values;
- "≠ v" from rulings;
- excluded value pairs from failed claims.

**Procedure.** For each existing packet with unknown traits:
- sample each unconstrained trait uniformly;
- for packets with pair exclusions (rare), sample jointly by enumeration (at most 1,728 combinations) or by per-packet rejection, which stays exact.

Unborn packets and future calls remain chance nodes.

**Cost.** About 55 packets × 5 traits, about 0.2 ms per sample in Python (0.7 ms at load 3).

**Subset view.** Apply only the retained lines. For forgotten past hands, fill the residence table with random 4-serial hands drawn from packets existing at that time, so that future calls resolve. This costs O(events).

## Size estimate
- Decisions: ~125 / 500 / 1,000 / 2,000 at loads 0 / 1 / 2 / 3.
- Distinct action ids: 40 in total.
  - 20 disclose ids (slot × trait);
  - 4 claim-target ids;
  - 10 trait-pair ids;
  - 6 value ids.
- Branching: 4–24.
- Events: about 3 per turn.
- Playout cost: about 15 ms for a random load-1 playout.

## Risks
1. **Note compressibility.** A dense summariser that keeps residence plus facts may capture more than estimated. Mitigation: raise the precedent value or the call frequency.
2. **Fact economy drift.** Stale-reveal gluts or saturated vaults. Tune the vault cap and the call lag.
3. **Ruling variance.** A big vault strip late in the game. Mitigation: cap each ruling at 2 returned packets.

## Mechanics tags
partial-attribute forced reveal; hidden hand traits; claims by named values; random late reference (hearing); hand-context implication; resealing; vault set collection; demand row
