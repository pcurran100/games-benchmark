"""Exact token counts of long-game histories with the Qwen2.5 tokenizer (the development test model).

Two steps, because OpenSpiel and the tokenizer live in different environments on this machine:

    ./run.sh python -m membench.longtokens dump --per 3      # replay recorded games, write texts
    <python with `tokenizers`> membench/longtokens.py count   # count tokens -> tokens.json

`dump` replays the recorded action lists of the first --per games of every game/load (full-memory
matches) and writes, per game, both players' complete history at the last move and the complete fact
summary (memory-aids text). `count` needs only the `tokenizers` package and a cached Qwen2.5 tokenizer.
"""

from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

EXP = Path(__file__).resolve().parent.parent / "results" / "experiments" / "v02_long_games"
TXT = EXP / "texts"


def dump(per=3):
    from scbench.play import load_game
    TXT.mkdir(parents=True, exist_ok=True)
    for p in sorted((EXP / "raw").glob("*__lfmcts-40-all-*__lfmcts-40-k0-*.jsonl")):
        game = p.name.split("__")[0]
        rows = [json.loads(l) for l in p.read_text().splitlines()][:per]
        g = load_game(game)
        for r in rows:
            s = g.new_initial_state().replay(r["actions"])
            for q in (0, 1):
                (TXT / f"{game}__job{r['job']}__p{q}.log").write_text("\n".join(s.observation_log(q)))
                (TXT / f"{game}__job{r['job']}__p{q}.aids").write_text(s.aids_text(q))
        print(game, len(rows))


def count():
    from tokenizers import Tokenizer
    tk = Tokenizer.from_file(glob.glob(str(Path.home() / ".cache/huggingface/hub/models--Qwen--Qwen2.5-0.5B-Instruct"
                                                         "/snapshots/*/tokenizer.json"))[0])
    out = {}
    for f in sorted(TXT.glob("*")):
        t = f.read_text()
        out[f.name] = {"chars": len(t), "chars4": round(len(t) / 4), "qwen": len(tk.encode(t).ids)}
    (EXP / "tokens.json").write_text(json.dumps(out, indent=1))
    agg = {}
    for name, v in out.items():
        game, kind = name.split("__")[0], name.rsplit(".", 1)[1]
        agg.setdefault((game, kind), []).append(v)
    for (game, kind), vs in sorted(agg.items()):
        q = sorted(v["qwen"] for v in vs)
        r = sum(v["qwen"] for v in vs) / max(1, sum(v["chars4"] for v in vs))
        print(f"{game} {kind}: n={len(vs)} qwen median {q[len(q) // 2]} range {q[0]}-{q[-1]}, qwen/(chars/4) {r:.2f}")


if __name__ == "__main__":
    if sys.argv[1] == "dump":
        dump(int(sys.argv[sys.argv.index("--per") + 1]) if "--per" in sys.argv else 3)
    else:
        count()
