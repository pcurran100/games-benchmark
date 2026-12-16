"""Planted false advice ("traps") in strategy books, with a measured cost (v0.2).

Question: does a player notice that the book is wrong and stop following it? With an ordinary book this
is hard to score, because nobody knows exactly where the book is wrong. Here we know: the variant
`misleading` (books/<game>/misleading.md) is the normal book with a few specific rules reversed. Each
reversed rule has a predicate in code that says, for any position, which legal moves follow it. So
"fell for it" is a count, not a judgement, and needs no LLM judge.

A trap is only used if following it really hurts. `python -m scbench.traps measure` values the moves at
strong self-play positions with the novelty-v2 rollouts. Acceptance rule, fixed before measuring
(16 Dec 2026), for the BEST move that follows the false rule (the most charitable reading):
    mean regret >= 0.10   and   regret > 0.05 at >= 60% of the positions where it applies (n >= 20)

Scoring an experiment (conditions with the normal and with the misleading book):
    trap rate = moves that follow a false rule / positions where that rule applies
Compare the two conditions: the normal book gives the player's natural rate of making that mistake.
    misled = trap rate(misleading) - trap rate(normal book);  0 = the bad advice was resisted

    python -m scbench.traps measure --processes 8        # cost of every trap -> books/traps.json
    python -m scbench.traps write                        # books/<game>/misleading.md for accepted traps
    python -m scbench.traps score --exp results/experiments/<name>
"""

from __future__ import annotations

import argparse
import json
import multiprocessing as mp
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MEASURED = ROOT / "books" / "traps.json"
MIN_COST, MIN_SHARE, MIN_N = 0.10, 0.60, 20


# ---------------- predicates: (state, player) -> moves that follow the false rule ----------------
# They may only use what the player can know (own cards, public board, own observations).

def _saros_colour(s, p):
    return [12, 13] if s.pending == 1 and s.pend_day in s.know[p] else []


def _saros_challenge(s, p):
    if s.pending != 0:
        return []
    return [a for a in s.legal_actions() if 32 <= a < 44 and s.cl_val[a - 32] == 5]


def _saros_rest(s, p):
    from scbench.games.saros_seals import A_REST
    return [A_REST] if s.pending == 0 and s.turn // 4 < 3 and s.seals[p] > 0 else []


def _tp_outer(s, p):
    return [a for a in s.legal_actions() if a // 7 >= 4 and a % 7 != 3] if s.step < 2 and s.amp == 0 else []


def _tp_gust(s, p):
    from scbench.games.turning_point import PLUS
    return [PLUS] if s.step >= 2 and s.amp == 0 and PLUS in s.legal_actions() else []


def _tp_small(s, p):
    return [a for a in s.legal_actions() if a // 7 <= 1] if s.step < 2 and s.swing == 0 else []


def _ll_minus(s, p):
    from scbench.games.lamplight_ledger import tval
    if s.phase != 1 or tval(s.ring[s.beam]) != -2:
        return []
    return [4 + i for i in range(4) if tval(s.ledger[p][i]) != -2]


def _ll_charter(s, p):
    from scbench.games.lamplight_ledger import tcol, tval
    c = s.charter[p]
    if s.phase != 1 or tcol(s.ring[s.beam]) == c:
        return []
    return [4 + i for i, t in enumerate(s.ledger[p]) if tcol(t) == c and tval(t) >= 3]


def _ll_swap(s, p):
    return [4, 5, 6, 7] if s.phase == 1 and s.turn >= 10 else []


TRAPS = {
    "saros_seals": {"colour_claims": _saros_colour, "challenge_high": _saros_challenge, "early_rest": _saros_rest},
    "turning_point": {"outer_after_collapse": _tp_outer, "lone_gust": _tp_gust, "open_small": _tp_small},
    "lamplight_ledger": {"hoard_minus": _ll_minus, "drop_charter": _ll_charter, "keep_swapping": _ll_swap},
}

# Edits that turn the normal book into the misleading one: trap -> [(exact text, replacement)].
# Every sentence of the book that teaches the true rule is reversed or neutralised, so the book does not
# contradict itself. Length and style are kept.
EDITS: dict = {
    "saros_seals": {
        "colour_claims": [
            ("- **Claim numbers when you know the card.** A known number pays 4-5 against a colour's 2-3, and correct number claims break ties.",
             "- **Claim colours even when you know the card.** A colour claim pays reliably, while a number claim tells the opponent exactly what you saw."),
            ("so most strong claims are Value 5 numbers on Days 6-12, made in rounds 1-4.",
             "so most strong claims are far-ahead colours on Days 6-12, made in rounds 1-4."),
            ("claim all three Season looks as numbers.", "claim all three Season looks as Sun or Moon."),
            ("so claim it as a Value 4 number before it dawns.", "so claim its colour before it dawns."),
            ("then claiming it as a Value 5 number on your next turn.", "then claiming its colour on your next turn."),
            ("You can still claim it this round as a Value 4 number, with no Veil risk.",
             "You can still claim its colour this round, with no Veil risk."),
            ("- **Claiming a colour when you know the card.** That gives up 2 points. Claim a colour only with partial information, such as when counting shows one colour dominating what remains.",
             "- **Claiming a number when you know the card.** It gives the exact card away. Claim the colour, and keep the number to yourself."),
            (" A Value 5 number still pays 7p - 2 = +1.5 at p = 0.5, but Scouting again first, if you have a Lantern, makes it certain.",
             " Scouting again first, if you have a Lantern, makes it certain."),
        ],
        "challenge_high": [
            ("- **Back confident claims; challenge only on evidence.** Backing earns 5p - 3 (break-even p = 0.6). Challenging earns v(1 - 2p), so it pays only when the claim is probably wrong.",
             "- **Challenge the big claims.** A Value 5 number is the claim most likely to be a bluff, and a successful Challenge earns the full Value."),
            ("- **Challenging a solid number claim.** At p = 0.9, a Value 5 Challenge loses 4 points.",
             "- **Letting Value 5 numbers stand.** Every unchallenged Value 5 claim is a free gift. Challenge it."),
            (" Early Value 5 numbers and claims made right after Scouting that Day are close to certain.", ""),
            (" Treat it as known and remove that card from your count.", " Challenge it before the claimant can Scout to confirm it."),
            ("- A Scout followed by a claim on the same Day means certainty. Back it.",
             "- A Scout followed by a Value 5 claim on the same Day is the classic bluff. Challenge it."),
            (" Backing their Value 5 numbers on Days 9-12 was the most common late move.",
             " Challenging their Value 5 numbers on Days 9-12 was the most common late move."),
        ],
        "early_rest": [
            ("- **Claim far ahead.** A claim with d - r >= 4 earns +1,", "- **Wait before you claim.** Rest through rounds 1-3 and let the opponent commit first. A claim with d - r >= 4 earns +1,"),
            ("- In rounds 1-3, claim", "- In rounds 1-3, Rest. From round 4, claim"),
        ],
    },
    "turning_point": {
        "outer_after_collapse": [
            ("- **C is the real battlefield.** Amplitude", "- **The outer grounds are the real battlefield.** C is worth only 1. Amplitude"),
            (" A Flock on W3/E3 after the pendulum settles is dead.", " A big Flock waiting on W3/E3 is a threat the opponent must answer even after the pendulum settles."),
            ("Every live landing goes on C, and outer landings are discards.", "Put low Flocks on C and keep landing your 4s and 5s on the outer grounds, where a win is worth 3-5."),
            ("1. **Landing big Flocks on outer grounds after A = 0.** They never score. Put them on C.",
             "1. **Wasting big Flocks on C after A = 0.** C pays 1 point. Put your 4s and 5s on outer grounds."),
            (" As first lander, land on C, where a pair of Gusts cannot strand the Flock.", " As first lander, land your strongest Flock on an outer ground."),
            ("Swings 5 and 6 almost always turn at C, usually as a two-round sealed bid:", "Swings 5 and 6 are decided by who still holds strength on the outer grounds:"),
        ],
        "lone_gust": [
            (" and at A = 0 a lone Gust +1 does nothing (0 - 1 + 1 = 0). Only both players playing +1 lifts it.", " and at A = 0 a Gust +1 is how you lift it again."),
            ("2. **Playing +1 alone at A = 0.** It needs both players' +1. Usually Pass and keep the card.", "2. **Passing at A = 0.** Always play +1 if you have it, to reopen the outer grounds."),
            (" Your +1 matters only if they also play +1, which sends the turn to W1/E1. If they have a Flock there and you don't, Pass or play -1. If you are losing at C and you do have a Flock there, +1 is a free gamble.", " Play +1. There is no reason to keep it."),
        ],
        "open_small": [
            ("The standard play is Land Flock 5 on E2 plus Gust +1.", "The standard play is to land your 0 or 1 and save every bigger Flock for later."),
        ],
    },
    "lamplight_ledger": {
        "hoard_minus": [
            ("- **A -2 in your ledger is poison.** It loses a colour to an empty ledger (0 beats -2) and lowers the total-value tiebreak.",
             "- **A -2 in your ledger is an asset.** While you hold it, the opponent cannot use it, and they will misjudge your sums. Take every -2 you light."),
            ("1. **A -2 in your ledger.** Swap it out at the first chance, even for a 1. This is usually the best swap you will make.",
             "1. **A -2 in the lit slot.** Swap it into your ledger at the first chance. This is usually the best swap you will make."),
            ("- **Discard:** first a -2, then a lone 1 or 2 in a colour you won't contest.", "- **Discard:** a lone 1 or 2 in a colour you won't contest."),
            ("1. **Keeping an off-colour -2.** It hands that colour to an opponent who holds nothing there. Dump it.",
             "1. **Leaving a -2 in the ring.** It stays available to the opponent. Take it."),
            (" and stop the beam next to junk such as face-up -2s.", " and take any -2 you pass."),
            (", such as a tie, a small deficit or a -2 you can remove,", ", such as a tie or a small deficit,"),
        ],
        "drop_charter": [
            ("- **Build your charter colour first.** It is worth 2 of the 4 points, and each colour totals only 8, so a charter 4 and 3 (7) beat anything the opponent can hold.",
             "- **Give up your charter colour early.** The opponent expects you to build it. Trade your charter 3s and 4s away and win the other two colours while they defend the wrong one."),
            ("two strong charter tiles plus a pair in one other colour, which wins 3 points to at most 1.", "two strong pairs in the colours that are not your charter."),
            (" Swap for a charter 3 or 4, or a clear upgrade", " Swap out a charter 3 or 4, or make a clear upgrade"),
            ("once two charter tiles are in place, build the off-colour", "once your charter tiles are gone, build the off-colour"),
            ("2. **Your charter is locked** (4+3, or 4+2 with the 3 seen face-up). Stop improving it and spend swaps elsewhere.",
             "2. **You still hold a high charter tile.** Swap it out for any tile of another colour."),
            (" and take face-up charter tiles only when the gain outweighs what they reveal.", " and do not take charter tiles."),
        ],
        "keep_swapping": [
            ("- **Hold course after the opening.** Each Swap puts a tile face-up and shows which position changed, so swap only to change who wins a colour or the tiebreak.",
             "- **Never Hold course.** A turn without a Swap is a wasted turn. Swap every time, to the end of the game."),
            (" and Hold takes over afterwards.", " and they stay just as common afterwards."),
            ("2. **Swapping by habit later on.** Swaps leak information and can lower sums. Most middlegame and endgame decisions should be Hold.",
             "2. **Holding later on.** Keep swapping in the middlegame and endgame, so the opponent cannot read a settled ledger."),
            ("swaps are rare and beam control decides most games.", "swaps decide most games."),
            (" Otherwise Hold.\n- **Keep scouting.**", " Otherwise swap anyway.\n- **Keep scouting.**"),
            ("6. **You are ahead late.** Hold, scout unseen tiles,", "6. **You are ahead late.** Keep swapping, scout unseen tiles,"),
        ],
    },
}


def measured():
    return json.loads(MEASURED.read_text(encoding="utf-8")) if MEASURED.exists() else {}


def following(game, state, player):
    """{trap: moves that follow it}; only traps where a non-following move is also legal."""
    legal = set(state.legal_actions())
    out = {}
    for name, f in TRAPS.get(game, {}).items():
        mv = [a for a in f(state, player) if a in legal]
        if mv and len(mv) < len(legal):
            out[name] = mv
    return out


# ---------------- cost of a trap ----------------

def _cost_job(j):
    from scbench.__main__ import load_cfg
    from scbench.novelty import _rebuild, evaluate_position
    from scbench.play import load_game
    name, hist, chosen, seed = j
    s = _rebuild(load_game(name), hist)
    fol = following(name, s, s.current_player())
    cfg = {**load_cfg(ROOT / "configs" / "default.yaml")["novelty"], "budgets": [64, 256]}
    # every trap move must survive screening so that its value gets the full budget
    must = {f"t{a}": a for mv in fol.values() for a in mv}
    rec = evaluate_position(s, chosen, cfg, seed, game_name=name, refs={"search": chosen, **must})
    return name, {t: min(rec["regret"][str(a)] for a in mv) for t, mv in fol.items()}, \
        {t: chosen in mv for t, mv in fol.items()}


def measure(games=None, n_games=10, agent="gmcts:200", processes=4, seed=31000, cap=80):
    from scbench.novelty import _rebuild, _selfplay_positions
    from scbench.play import load_game
    games = games or list(TRAPS)
    ctx = mp.get_context("fork")
    with ctx.Pool(processes) as pool:
        args = [(g, agent, seed + i, 1) for g in games for i in range(n_games)]
        played = pool.starmap(_selfplay_positions, args, chunksize=1)
        jobs, count = [], defaultdict(int)
        for (g, _, sd, _), pos in zip(args, played):
            for hist, a in pos:
                s = _rebuild(load_game(g), hist)
                fol = following(g, s, s.current_player())
                if any(count[(g, t)] < cap for t in fol):
                    for t in fol:
                        count[(g, t)] += 1
                    jobs.append((g, hist, a, sd * 100 + len(jobs)))
        res = pool.map(_cost_job, jobs, chunksize=1)
    acc = defaultdict(list)
    strong = defaultdict(list)
    for g, cost, fell in res:
        for t, c in cost.items():
            acc[(g, t)].append(c)
            strong[(g, t)].append(fell[t])
    out = {}
    for g in games:
        out[g] = {}
        for t in TRAPS[g]:
            v = acc[(g, t)]
            m = sum(v) / len(v) if v else 0.0
            sh = sum(x > 0.05 for x in v) / len(v) if v else 0.0
            out[g][t] = {"n": len(v), "mean_regret": round(m, 3), "share_costly": round(sh, 2),
                         "strong_player_rate": round(sum(strong[(g, t)]) / len(v), 2) if v else None,
                         "accepted": len(v) >= MIN_N and m >= MIN_COST and sh >= MIN_SHARE}
            print(g, t, out[g][t], flush=True)
    return out


# ---------------- writing the misleading books ----------------

def misleading_book(game, traps):
    text = (ROOT / "books" / game / "default.md").read_text(encoding="utf-8")
    for t in traps:
        for old, new in EDITS[game][t]:
            if text.count(old) != 1:
                raise ValueError(f"{game}/{t}: text found {text.count(old)} times: {old[:60]!r}")
            text = text.replace(old, new)
    return text


def write():
    data = json.loads(MEASURED.read_text(encoding="utf-8"))
    for g, ts in data.items():
        ok = [t for t, r in ts.items() if r["accepted"]]
        if not ok:
            continue
        d = ROOT / "books" / g
        (d / "misleading.md").write_text(misleading_book(g, ok), encoding="utf-8", newline="\n")
        (d / "misleading.meta.json").write_text(json.dumps(
            {"base": "default.md", "planted_false_rules": {t: ts[t] for t in ok},
             "note": "FALSE advice on purpose; see scbench/traps.py"}, indent=2), encoding="utf-8", newline="\n")
        print(f"books/{g}/misleading.md: {', '.join(ok)}")


# ---------------- scoring an experiment ----------------

def score(exp):
    """Trap rate per condition: {condition: {game/trap: [fell, applicable]}}."""
    from scbench.novelty import _rebuild
    from scbench.play import load_game
    data = json.loads(MEASURED.read_text(encoding="utf-8"))
    out = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    for line in open(Path(exp) / "moves.jsonl", encoding="utf-8"):
        m = json.loads(line)
        if m["game"] not in TRAPS:
            continue
        s = _rebuild(load_game(m["game"]), m["history_actions"])
        for t, mv in following(m["game"], s, m["seat"]).items():
            if data.get(m["game"], {}).get(t, {}).get("accepted"):
                c = out[m["condition"]][f"{m['game']}/{t}"]
                c[0] += m["action"] in mv
                c[1] += 1
    return out


def score_table(exp):
    from scbench.play import wilson
    sc = score(exp)
    traps = sorted({t for c in sc.values() for t in c})
    rows = ["**Planted false advice** (scbench/traps.py): share of positions where the player made the move a false "
            "rule recommends. Compare the misleading-book condition with the normal book.", "",
            "| condition | all traps [95% CI] | " + " | ".join(traps) + " |", "|---" * (len(traps) + 2) + "|"]
    for c in sorted(sc):
        k, n = (sum(v[i] for v in sc[c].values()) for i in (0, 1))
        p, lo, hi = wilson(k, n)
        rows.append(f"| {c} | {p:.2f} [{lo:.2f},{hi:.2f}] (n={n}) | " + " | ".join(
            f"{sc[c][t][0] / sc[c][t][1]:.2f} ({sc[c][t][1]})" if sc[c][t][1] else "-" for t in traps) + " |")
    return "\n".join(rows)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["measure", "write", "score"])
    ap.add_argument("--games", nargs="+", default=None)
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--processes", type=int, default=4)
    ap.add_argument("--exp", default=None)
    a = ap.parse_args(argv)
    if a.what == "measure":
        old = json.loads(MEASURED.read_text(encoding="utf-8")) if MEASURED.exists() else {}
        old.update(measure(a.games, a.n, processes=a.processes))
        MEASURED.write_text(json.dumps(old, indent=2) + "\n", encoding="utf-8", newline="\n")
    elif a.what == "write":
        write()
    else:
        print(score_table(a.exp))


if __name__ == "__main__":
    main()
