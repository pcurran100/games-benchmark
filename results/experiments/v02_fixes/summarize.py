"""Print the result tables of v02_fixes (old vs new (e); filters; ladders) as markdown."""
import json
from pathlib import Path

D = Path("results/experiments/v02_fixes")
V01 = ["turning_point", "mirror_locks", "lamplight_ledger", "gaffers_frontier", "silt_stargazers", "slag_ledger",
       "ferrymans_assay", "meridian_ledger", "monsoon_ropewalk", "saros_seals", "tidepress"]
SCREEN = {"heartnote": "0.67 [0.39, 0.86] n=12 (screen, 100 sims)", "crevasse_splay": "0.50 [0.25, 0.75] n=12 (screen, 100 sims)"}


def fmt(c):
    return f"{c['score']:.2f} [{c['ci'][0]:.2f}, {c['ci'][1]:.2f}] n={c['n']}"


print("| game | (e) old (gcheat:200 vs gmcts:200) | (e) repaired (:w8:t0.08) | verdict |\n|---|---|---|---|")
for g in V01 + ["heartnote", "crevasse_splay"]:
    if g in SCREEN:
        old = SCREEN[g]
    else:
        r = json.loads(Path("results/filters", f"{g}.json").read_text())["checks"]
        old = fmt(r.get("hidden_info_confirm") or r["hidden_info"])
    p = D / "hidden_info" / f"{g}.json"
    if p.exists():
        r = json.loads(p.read_text())
        c = r.get("hidden_info_confirm") or r["hidden_info"]
        new = fmt(c) + (f" (first {r['hidden_info']['n']}: {r['hidden_info']['score']:.2f}; pooled after near miss)" if "hidden_info_confirm" in r else "")
        v = "PASS" if r["pass"] else "FAIL"
    else:
        new, v = "not run", ""
    print(f"| {g} | {old} | {new} | {v} |")

print()
for p in sorted((D / "filters").glob("*.json")):
    r = json.loads(p.read_text())
    print(f"## {r['game']} (a)-(c): {'PASS' if r['pass'] else 'FAIL'}")
    for x in r["reasons"]:
        print("-", x)
for p in sorted((D / "ladder").glob("*.json")):
    r = json.loads(p.read_text())
    lv = r["levels"]
    print(f"## {r['game']} ladder: Elo gap {r['elo'][lv[-1]] - r['elo'][lv[0]]:.0f}; " +
          ", ".join(f"{k}: {v['score_a']:.2f}" for k, v in r["pairs"].items()))
