"""Follow-up plan for the long games: relative summary budgets and the plan file."""

import json

from membench import longfollowup as F


def test_lossless_size_is_median_over_all_records(tmp_path):
    rows = {"firn_long_1__x__y.jsonl": [[1000, 1200], [1100, 1300]], "firn_long_1__u__v.jsonl": [[900, 1250]],
            "waggle_long_2__x__y.jsonl": [[2400, 2400]]}
    for name, recs in rows.items():
        (tmp_path / name).write_text("\n".join(json.dumps({"summary_qwen_est": r}) for r in recs) + "\n")
    sizes = F.lossless_sizes(tmp_path)
    assert sizes == {"firn_long_1": 1150.0, "waggle_long_2": 2400}
    assert F.budgets(sizes) == {"firn_long_1": 288, "waggle_long_2": 600}


def test_plan_uses_registered_players_and_sizes():
    bud = {f"{f}_{lv}": 100 * lv for f in F.FAMS for lv in (1, 2, 3)}
    t = F.tests(bud)
    a = [x for x in t if x[1].startswith("(a)")]
    assert len(a) == 2 and all(x[5] == 24 and x[0].endswith("_1") and x[4] == ("ge_ci", 0.65) for x in a)
    c = [x for x in t if "control" in x[1]]
    assert len(c) == 1 and c[0][0] == "waggle_long_1" and c[0][5] == 24 and c[0][4] == ("range", 0.40, 0.60)
    hs = [x for x in t if x[1].startswith("HS")]
    assert len(hs) == 6
    for g, _, a_, b, rule, n, seed, _ in hs:
        lv = int(g[-1])
        assert a_ == "lfmcts:20:all:w8:t0.08:rel" and b == f"lfmcts:20:s{100 * lv}:w8:t0.08:rel"
        assert rule == ("ge", 0.60) and n == {1: 20, 2: 16, 3: 12}[lv]


def test_seeds_disjoint_from_original_runs():
    used = set(range(0, 7)) | set(range(50, 54)) | set(range(100, 104)) | set(range(200, 206)) | set(range(300, 304))
    for _, _, _, _, _, n, seed, _ in F.tests({f"{f}_{lv}": 1 for f in F.FAMS for lv in (1, 2, 3)}):
        assert not used & set(range(seed, seed + n // 2))
