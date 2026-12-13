"""Stage 4: opponent ladder. Round-robin between IS-MCTS budgets (+ random),
Bradley-Terry Elo anchored at `random` = 0, and an ordering check."""

from __future__ import annotations

import itertools
import json
import time
from pathlib import Path

import numpy as np

from scbench.play import elo_from_pairwise, run_matches, score_for, wilson

DEFAULT_LEVELS = ["random", "ismcts:10:h", "ismcts:50:h", "ismcts:200:h", "ismcts:1000:h"]


def run_ladder(game_name: str, levels=None, n_per_pair: int = 40, out_dir: str = "results/ladder",
               processes=None, seed: int = 5000) -> dict:
    levels = levels or DEFAULT_LEVELS
    t0 = time.time()
    k = len(levels)
    W = np.zeros((k, k))
    pairs = {}
    for (i, a), (j, b) in itertools.combinations(enumerate(levels), 2):
        res = run_matches(game_name, a, b, n_per_pair, base_seed=seed + 1000 * (i * k + j), processes=processes)
        sa, n = score_for(res, a)
        W[i, j] += sa
        W[j, i] += n - sa
        p, lo, hi = wilson(sa, n)
        pairs[f"{a} vs {b}"] = {"score_a": p, "ci": [lo, hi], "n": n,
                                "mean_seconds": float(np.mean([r["seconds"] for r in res]))}
        print(f"  [{game_name}] {a} vs {b}: {p:.2f} [{lo:.2f},{hi:.2f}]", flush=True)
    elo = elo_from_pairwise(levels, W, anchor=levels[0])
    ordered = all(elo[levels[i]] < elo[levels[i + 1]] for i in range(k - 1))
    adjacent = {f"{levels[i + 1]} > {levels[i]}": pairs[f"{levels[i]} vs {levels[i + 1]}"]["score_a"] < 0.5
                for i in range(k - 1)}
    rep = {"game": game_name, "levels": levels, "n_per_pair": n_per_pair, "elo": elo,
           "monotone_elo": ordered, "adjacent_ordering": adjacent, "pairs": pairs,
           "score_matrix": W.tolist(), "seconds": round(time.time() - t0, 1)}
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    Path(out_dir, f"{game_name}.json").write_text(json.dumps(rep, indent=2))
    return rep
