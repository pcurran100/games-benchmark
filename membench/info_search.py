"""Filter (b) and the belief-leaf search change (branch v02-info-search).

    LONGRUN_OUT=results/experiments/v02_info_search/raw ./run.sh python -m membench.longrun \
        --plan results/experiments/v02_info_search/<plan>.json --processes N
    ./run.sh python -m membench.info_search            # summary table of every pair played

Pre-registered plans and decision rules: docs/v0.2/logs/info-search.md.
"""

from __future__ import annotations

import json
from pathlib import Path

from membench.longrun import summarize

ROOT = Path(__file__).resolve().parent.parent
EXP = ROOT / "results" / "experiments" / "v02_info_search"


def main():
    out = []
    for f in sorted((EXP / "raw").glob("*.jsonl")):
        rows = [json.loads(l) for l in f.read_text().splitlines() if l.strip()]
        if not rows:
            continue
        specs = rows[0]["specs"]
        game, a_dash, _ = f.stem.split("__")
        a = next(sp for sp in specs if sp.replace(":", "-") == a_dash)
        b = next(sp for sp in specs if sp != a) if len(set(specs)) > 1 else a
        res = summarize(f, a, b)
        bel = {}
        for r in rows:
            for seat, st in enumerate(r.get("belief") or []):
                if st:
                    d = bel.setdefault(r["specs"][seat], {})
                    for k, v in st.items():
                        d[k] = d.get(k, 0) + v
        if bel:
            res["belief_stats"] = bel
        out.append(res)
        print(f"{res['game']:22s} {a:28s} vs {b:28s} n={res['n']:2d} A={res['score_A']:.3f} "
              f"[{res['ci'][0]:.2f},{res['ci'][1]:.2f}] first={res['first_player_score']:.2f} "
              f"s/move={res['sec_per_move']} min/game={res['mean_game_minutes']}")
    (EXP / "summary.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
