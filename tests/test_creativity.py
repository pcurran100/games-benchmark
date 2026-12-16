"""Creativity v3: insight must reward beating the advice, which novelty v2 cannot."""
from scbench.creativity import score_position, summarise
from scbench.novelty import finalize


def rec(chosen, regret, se=0.01, best=1, refs=None, sound=None, cond="c"):
    return {"key": f"k{chosen}", "condition": cond, "chosen": chosen, "best": best,
            "regret": {str(a): r for a, r in regret.items()},
            "se": {str(a): (0.0 if a == best else se) for a in regret},
            "refs": refs or {"greedy": 2}, "sound_moves": sound or [a for a, r in regret.items() if r <= .05],
            "open": True, "chosen_sound": regret[chosen] <= .05, "chosen_regret": regret[chosen],
            "chosen_conventional_engine": chosen == best, "unconv_sound_moves": []}


V = {1: 0.0, 2: 0.3, 3: 0.02, 4: 0.6}


def test_best_move_beating_the_book_is_insight_but_not_v2_novel():
    r = rec(1, V)
    s = score_position(r, [2])
    assert s["opportunity"] and s["insight"] and abs(s["gain"] - 0.3) < 1e-9
    assert finalize(r, [2])["novel"] is False


def test_following_bad_advice_and_bad_deviation():
    assert score_position(rec(2, V), [2])["insight"] is False
    s = score_position(rec(4, V), [2])
    assert s["blunder"] and not s["insight"]


def test_no_opportunity_when_advice_is_sound_or_noise_is_large():
    s = score_position(rec(1, V), [3])
    assert not s["opportunity"] and not s["insight"]
    assert not score_position(rec(1, V, se=0.2), [2])["opportunity"]


def test_multiple_advised_moves_use_the_best_one():
    assert not score_position(rec(1, V), [2, 3])["opportunity"]


def test_missing_advice_is_not_scored():
    assert score_position(rec(1, V), []) is None
    assert score_position(rec(1, V), [99]) is None
    m = summarise([rec(1, V)], "book", {})["c"]
    assert m["moves"] == 1 and m["advised"] == 0 and m["insight_rate"] is None


def test_summary():
    m = summarise([rec(1, V), rec(2, V), rec(4, V)], "greedy")["c"]
    assert m["opportunities"] == 3 and abs(m["insight_rate"] - 1 / 3) < 1e-9
    assert abs(m["deviation_gain"] - (0.3 - 0.3) / 2) < 1e-9
