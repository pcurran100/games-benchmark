"""ideabench command line:  python -m ideabench <command>

  packs                       list the competitions
  eval --config C [--yes]     ONE COMMAND: run conditions -> judge -> report (dry run without --yes)
  run | judge | report        the same steps one at a time (--config C)
  catalogue --packs A B       (maintainers) rebuild idea catalogues; needs --config with extract_llm, merge_llm
  judge-check --config C      test the judge on ideas with known answers
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

from .pack import Pack, available


def estimate(cfg):
    from scbench.llm.client import PRICES
    ex, rows, total = cfg["experiment"], [], 0.0
    cap = ex.get("corpus_tokens") or 100_000
    for c in ex["conditions"]:
        own, none = c.get("corpus", "own") == "own", c.get("corpus") == "none"
        calls = len(ex["packs"]) * int(c.get("rounds") or ex.get("rounds", 3)) * (2 if own and not c.get("tasks") else 1)
        pin, pout = PRICES.get(c["llm"]["model"], (0, 0))
        usd = calls * ((1500 if none else cap) * pin + 3000 * pout) / 1e6
        rows.append((c["label"], c["llm"]["model"], calls, usd))
        total += usd
    return rows, total


def main(argv=None):
    ap = argparse.ArgumentParser(prog="ideabench", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["packs", "eval", "run", "judge", "report", "catalogue", "judge-check"])
    ap.add_argument("--config")
    ap.add_argument("--packs", nargs="*")
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args(argv)
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8")
    if a.command == "packs":
        for s in available():
            p = Pack(s)
            cat = p.catalogue
            print(f"{s:48s} {p.meta['modality']:22s} closed {p.meta['deadline']}  {len(p.docs):3d} docs  {len(p.hidden):2d} write-ups  "
                  f"{len(cat):3d} ideas ({sum(not c['public'] for c in cat)} hidden-only)")
        return
    if not a.config:
        ap.error("--config is required")
    cfg = yaml.safe_load(open(a.config, encoding="utf-8"))
    if a.command == "catalogue":
        from .catalogue import build
        from .llm import client_from_dict
        for s in a.packs or available():
            build(Pack(s), client_from_dict(cfg["extract_llm"]), client_from_dict(cfg["merge_llm"]), int(cfg.get("workers", 6)))
        return
    ex = cfg["experiment"]
    if a.packs:
        ex["packs"] = a.packs
    if ex.get("packs") in (None, "all"):
        ex["packs"] = available()
    if a.command == "judge-check":
        from .check import judge_check
        print(judge_check(cfg, [Pack(s) for s in ex["packs"]]))
        return
    out = Path(ex.get("out_dir", "results/ideabench")) / ex["name"]
    if a.command == "eval":
        rows, total = estimate(cfg)
        for r in rows:
            print(f"  {r[0]:18s} {r[1]:28s} {r[2]:4d} calls  ~${r[3]:.2f}")
        print(f"Subject total ~${total:.2f} (0 for local models); judging is extra.")
        if not a.yes:
            print("Dry run only. Re-run with --yes to execute.")
            return
    packs = [Pack(s, ex.get("packs_dir")) for s in ex["packs"]]
    load = lambda f: [json.loads(l) for l in open(out / f, encoding="utf-8")]
    if a.command in ("eval", "run"):
        from .run import run
        run(cfg, out)
    if a.command in ("eval", "judge"):
        from .judge import judge
        judge(cfg, packs, load("ideas.jsonl"), out)
    if a.command in ("eval", "judge", "report"):
        from .score import report
        text = report(load("labels.jsonl"), ex, ex["name"], packs)
        (out / "REPORT.md").write_text(text, encoding="utf-8")
        print(text)


if __name__ == "__main__":
    main()
