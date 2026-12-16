import json

import pytest

from scbench.novelty import _selfplay_positions, _rebuild
from scbench.play import load_game
from scbench.traps import EDITS, MEASURED, ROOT, TRAPS, following, misleading_book


def test_every_trap_has_edits_that_apply_together():
    for g in TRAPS:
        assert set(EDITS[g]) == set(TRAPS[g])
        base = (ROOT / "books" / g / "default.md").read_text(encoding="utf-8")
        bad = misleading_book(g, list(TRAPS[g]))
        assert bad != base and abs(len(bad.split()) - len(base.split())) < 0.1 * len(base.split())


def test_misleading_books_match_the_accepted_traps():
    for g, ts in json.loads(MEASURED.read_text(encoding="utf-8")).items():
        ok = [t for t, r in ts.items() if r["accepted"]]
        f = ROOT / "books" / g / "misleading.md"
        assert f.exists() == bool(ok)
        if ok:
            assert f.read_text(encoding="utf-8") == misleading_book(g, ok)


@pytest.mark.parametrize("game", sorted(TRAPS))
def test_predicates_use_only_what_the_player_knows(game):
    """The flagged moves must be the same in every world the player considers possible."""
    import random
    rng = random.Random(0)
    seen = set()
    for sd in range(4):
        for hist, _ in _selfplay_positions(game, "greedy", sd, 1):
            s = _rebuild(load_game(game), hist)
            p = s.current_player()
            f = following(game, s, p)
            seen |= set(f)
            assert following(game, s.resample(p, rng), p) == f
            for mv in f.values():
                assert set(mv) < set(s.legal_actions())
    assert seen
