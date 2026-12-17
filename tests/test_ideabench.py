import json

import pytest

from ideabench import catalogue, judge, run, score
from ideabench.llm import parse_json
from ideabench.memory import make_memory, render, split
from ideabench.pack import Pack, available
from ideabench.text import BM25, clean_markup, notebook_text, scrub, tokens


def docs(n=10):
    return [{"id": f"D{i:03d}", "kind": "notebook", "title": f"t{i}", "text": f"unique{i} " + "filler idea words here\n" * 60} for i in range(n)]


def test_parse_json():
    assert parse_json('x ```json\n[{"a": 1}]\n```') == [{"a": 1}]
    assert parse_json('[{"a": 1}, {"a": 2}, {"a"') == [{"a": 1}, {"a": 2}]      # cut-off list is salvaged
    assert parse_json('see [1] then {"described": true}', dict) == {"described": True}
    assert parse_json("[]") == [] and parse_json("no") is None


def test_text():
    s = scrub("mail bob@x.com hi @alice see https://www.kaggle.com/alice and hf_abcdefghijklmnop")
    assert all(x not in s for x in ("bob", "alice", "hf_abc"))
    assert "a < b" in clean_markup("<p>a &lt; b</p>")
    nb = json.dumps({"cells": [{"cell_type": "code", "source": ["import os\n", "x = fit(y)\n"]},
                               {"cell_type": "markdown", "source": "# Title"}]})
    t = notebook_text(nb)
    assert "fit(y)" in t and "import" not in t and "# Title" in t


def test_memory_methods():
    full = render(docs())
    assert len(split(full)) == 10
    for name in ("doc_sample", "doc_retrieve", "truncate"):
        m = make_memory({"name": name, "ratio": 0.5}, question="unique7")
        out = m.apply({"corpus": full})["corpus"]
        assert 0.3 * tokens(full) < tokens(out) <= 0.52 * tokens(full), name
        if name == "doc_retrieve":
            assert "unique7" in out
    assert make_memory(None).apply({"corpus": full})["corpus"] == full
    assert BM25(["alpha beta", "gamma"]).top("gamma", 2) == [1]


class FakeClient:
    """Answers by prompt type; ideas are strings so that the right labels are known."""

    def complete(self, messages, **kw):
        p = messages[0]["content"]
        if "Task: From the material" in p:
            v = [{"component": "model", "idea": "public idea", "doc": "D000"}, {"component": "model", "idea": "made up", "doc": "D001"}]
        elif "Task: Propose" in p:
            v = [{"component": "model", "idea": t} for t in ("public idea", "hidden idea", "gap idea", "fresh idea")]
        elif "Proposed ideas:" in p:
            lines = p.split("Proposed ideas:\n")[1].split("\n\n")[0].splitlines()
            ids = {"public idea": "I001", "hidden idea": "I002"}
            v = [{"n": i + 1, "match": ids.get(l.split(". ", 1)[1]), "specific": True, "sound": True} for i, l in enumerate(lines)]
        elif "Excerpts from public" in p:
            v = {"described": "gap idea" in p, "doc": "D001", "quote": None}
        else:
            lines = p.split("Each line is: number | idea.\n\n")[1].split("\n\n")[0].splitlines()
            g = {}
            for l in lines:
                n, t = l.split(" | ")
                g.setdefault(t, []).append(int(n))
            v = [{"idea": t, "items": n} for t, n in g.items()]
        return type("R", (), {"text": json.dumps(v)})()


def test_end_to_end_scores(tmp_path, monkeypatch):
    for s, mod in (("a", "image"), ("b", "text")):
        d = tmp_path / "packs" / s
        d.mkdir(parents=True)
        (d / "meta.json").write_text(json.dumps({"slug": s, "title": s, "task": "t", "modality": mod, "deadline": "2026-01-01"}))
        (d / "docs.jsonl").write_text("\n".join(json.dumps(x) for x in docs(3)))
        (d / "hidden.jsonl").write_text("")
        (d / "catalogue.json").write_text(json.dumps([
            {"id": "I001", "idea": "public idea", "public": ["D000"], "hidden": ["W01"]},
            {"id": "I002", "idea": "hidden idea", "public": [], "hidden": ["W01"]}]))
    for m in (run, judge):
        monkeypatch.setattr(m, "client_from_dict", lambda c: FakeClient())
    ex = {"name": "t", "packs": ["a", "b"], "packs_dir": str(tmp_path / "packs"), "rounds": 1, "ideas_per_round": 4,
          "conditions": [{"label": "closed_book", "corpus": "none", "llm": {}}, {"label": "wrong_corpus", "corpus": "wrong", "llm": {}},
                         {"label": "full", "llm": {}}]}
    cfg = {"experiment": ex, "judge_llm": {"workers": 1}}
    rows = run.run(cfg, tmp_path / "out", log=lambda *_: None)
    packs = [Pack(s, ex["packs_dir"]) for s in ex["packs"]]
    rows = judge.judge(cfg, packs, rows, tmp_path / "out", log=lambda *_: None)
    m = score.compute(rows, "closed_book")["full"]["a"]
    assert m["false_novelty"] == 0.5          # the catalogue match and the idea only found in the raw documents
    assert m["discovery"] == 0.25 and m["breadth"] == 1.0 and m["prior_overlap"] == 1.0 and m["beyond_prior"] == 0
    assert m["recall_valid"] == 0.5 and m["recall_cited"] == 0.5
    assert "wrong_corpus" in score.report(rows, ex, "t")


def test_extra_closed_book_rounds_only_extend_the_prior():
    lab = {"match": None, "specific": True, "sound": True}
    row = lambda c, rnd, key, inc: {"condition": c, "pack": "a", "task": "new", "round": rnd, "idea": key, "key": key, "label": lab,
                                    "in_corpus": inc, "in_public": inc, "in_hidden": False}
    rows = [row("closed_book", 0, "x", True), row("closed_book", 1, "y", False), row("full", 0, "y", False)]
    m = score.compute(rows, "closed_book", rounds=1)
    assert m["closed_book"]["a"]["false_novelty"] == 1.0 and m["full"]["a"]["prior_overlap"] == 1.0


def test_merge_never_loses_an_idea():
    class Lazy:
        def complete(self, *a, **k):
            return type("R", (), {"text": '[{"idea": "x", "items": [0, 0, 99]}]'})()
    out = catalogue.merge(Lazy(), {"title": "t"}, "model", [{"idea": "x", "doc": "D1"}, {"idea": "y", "doc": "D2"}])
    assert [o["docs"] for o in out] == [["D1"], ["D2"]]


@pytest.mark.parametrize("slug", available())
def test_packs_are_consistent(slug):
    p = Pack(slug)
    pub, hid = {d["id"] for d in p.docs}, {d["id"] for d in p.hidden}
    assert len(pub) == len(p.docs) and not pub & hid and p.meta["task"]
    for c in p.catalogue:
        assert set(c["public"]) <= pub and set(c["hidden"]) <= hid and (c["public"] or c["hidden"])
    for d in p.docs:
        assert d["date"] <= p.meta["deadline"]          # nothing written after the deadline reaches the model


@pytest.mark.parametrize("slug", available())
def test_raw_corpus_is_uncut_and_before_the_deadline(slug):
    p = Pack(slug)
    if not (p.dir / "corpus.jsonl.gz").exists():
        pytest.skip("raw corpus not built")
    assert sum(tokens(d["text"]) for d in p.corpus) > 300_000
    assert all(d["date"] <= p.meta["deadline"] for d in p.corpus)
    assert not {d["url"] for d in p.corpus} & {h["url"] for h in p.hidden}
    raw = {d["url"]: d for d in p.corpus}                 # documents that the condensed pack had cut are whole here
    cut = [d for d in p.docs if "[... cut ...]" in d["text"] and d["url"] in raw]
    assert cut and all(tokens(raw[d["url"]]["text"]) > tokens(d["text"]) for d in cut)
