import re

from membench.errors import analyse, options
from membench.tests.test_glacier_march import walk
from scbench.experiment import run_experiment


def test_options_are_provable_from_the_log():
    """Each flagged move's pair appears with its grade at exactly the claimed place in the player's log."""
    n = 0
    for s, _ in walk("glacier_march_2", n=3, every=9):
        p = s.current_player()
        for a, (kind, dist, quakes) in options(s, p).items():
            e = a % s.G.NE
            line = s._obs[p][len(s._obs[p]) - 1 - dist]
            assert re.search("Hollow|Firm", line)
            sl = s.slab[s.G.pos_of[e]]
            if kind == "rope":
                assert s._grade(sl) == "Hollow" and "Hollow" in line
            if quakes == 0:          # same place on the board as when it was seen
                assert s.G.ename(e) in line or s.G.ename(s.G.mirror[e]) in line
            n += 1
    assert n > 20


def test_forgetful_search_makes_more_errors(tmp_path):
    import json
    cfg = {"name": "e", "opponents": ["greedy"], "n_games": 2, "conditions": [
        {"label": "full", "agent": "xfmcts:20:kall"}, {"label": "forgetful", "agent": "xfmcts:20:k0"}]}
    out = run_experiment(cfg, ["glacier_march_1"], out_root=str(tmp_path), processes=2)
    r = analyse(json.loads(x) for x in open(out / "moves.jsonl"))
    rate = lambda c: r[c]["all"][0] / r[c]["all"][2]
    assert rate("full") < rate("forgetful")
