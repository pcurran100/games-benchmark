# Turncoat Annals

Two archivists (Player 0 and Player 1) rebuild a hidden chronicle from letters written by six scribes: Odo, Wulf, Hild, Bede, Aeda and Cyn. The game has {ED} editions on the same hidden chronicle.

## The hidden chronicle
- There are {E} events in folios of 8: A1-A8, B1-B8, ... up to folio {LASTF}. Each event has a hidden **true year** from 1 to {Y}, drawn independently (several events may share a year; a year may have none).
- About one event in four is **forged**: it also has a **forged year**, different from its true year. The *forged annal* is the true chronicle with every forged event moved to its forged year. Unforged events have the same year in both annals.
- Each scribe secretly **turns** at the start of one edition from 1 to {ED}, or never (each of the {TAUMAX} choices equally likely). A letter written before its scribe turns follows the true annal; a letter written in or after the edition of the turn follows the forged annal. Which events are forged and when scribes turn are never announced.
- Each player privately holds {D} **deed(s)**: the true year of a random event.

## Letters
A letter is a scribe and two events, for example "Odo A3-C7". Its content is A3<C7 (A3's year is earlier than C7's), A3=C7 (same year) or A3>C7 (later), read from that scribe's annal at the time it is written.

## An edition
Player 0 starts editions 1, 4, 5, 8, ..., Player 1 starts editions 2, 3, 6, 7, ... The players then alternate for {TT} turns ({T} each). On each turn seven letters (a-g) are dealt at random and shown to both players (scribe and events only). The player on turn either:
- **Takes** one letter: only you read its content; the other six contents are announced to both players. Or
- **Enters**: all seven contents are announced. Then choose a folio, an event in it and {YEARS}. The event must be *open* (not sealed and not yet entered by anyone this edition) and the year must have fewer than two markers this edition. Your marker is placed face up.

Each player must make R entries per edition: R = min({N}, half the unsealed events at the start of the edition, rounded down). You must Enter when your turns left (including this one) equal your missing entries; you may not Enter once you have made R entries. A forced Enter, and any choice with only one option, is applied automatically.

## Verdicts
At the end of an edition every marker is announced, in placement order, as **Exact** (the true year), **Near** (off by one) or **Wrong**. Exact scores 3w for the marker's owner and the event is **sealed**: it can never be entered again. Near scores 1w; Wrong scores 0. Here {WTXT}. All markers are then removed.

## Winning
After the last edition the higher score wins. Player 1 wins ties.

## What you can see
The position shows the edition, turn, scores, entries made, this edition's markers, the sealed events, your deeds and the current offer (scribes and events only). It does not show past letters (public or private), who took what, past markers, verdicts or the years of sealed events. These appear once, in the game log.
