"""Cheap screen, one process: python screen.py GAME [n_greedy n_seat]. Appends JSON lines to screen_GAME.jsonl."""
import json, sys, time, statistics
from scbench.play import run_matches, score_for, seat_score, wilson
g = sys.argv[1]
ng = int(sys.argv[2]) if len(sys.argv) > 2 else 16
ns = int(sys.argv[3]) if len(sys.argv) > 3 else 30
REF = "gmcts:50:w8:t0.08"
out = open(f"/mnt/c/Users/Patrick/.claude/jobs/bfccce2c/tmp/crealearn/screen_{g}.jsonl", "a")
def rec(name, res, spec=None):
    k, n = score_for(res, spec) if spec else seat_score(res)
    d = {"game": g, "check": name, "score": k / n, "n": n, "ci95": wilson(k, n)[1:],
         "mean_decisions": statistics.mean(r["num_moves"] for r in res), "seconds": round(time.time() - t0, 1)}
    print(d, flush=True); out.write(json.dumps(d) + "\n"); out.flush()
for name, a, b, n in [("ref_vs_random", REF, "random", 8), ("greedy_vs_ref", "greedy", REF, ng),
                      ("random_vs_ref", "random", REF, 6)]:
    t0 = time.time(); rec(name, run_matches(g, a, b, n, base_seed=500, processes=1), a)
t0 = time.time(); rec("seat0_selfplay_gmcts50", run_matches(g, "gmcts:50", "gmcts:50", ns, base_seed=700, processes=1))
t0 = time.time(); rec("cheat_vs_honest_100", run_matches(g, "gcheat:100", "gmcts:100", 12, base_seed=900, processes=1), "gcheat:100")
