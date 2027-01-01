"""Command-line entry point: python -m scbench <stage> [options]

Stages
  design        Stage 1a  run LLM game designers (one fresh call per seed)
  judge-designs Stage 1b  originality/diversity judge over designs/candidates
  games         list registered (implemented) games
  filters       Stage 3   automatic filters (skill, heuristics, seat balance)
  confirm       Stage 3   near-miss confirmation of check (b) with more games (pooled)
  pipeline      Stage 3-4 resumable per-game evaluation: filters a-c, near-miss confirmations,
                          relevance d-e, ladder f (skips steps already done with current agents)
  relevance     Stage 3   relevance filters (d) room for creativity, (e) hidden info matters
  relevance-confirm       near-miss confirmation of (d) and (e) (within 0.05 of the threshold), pooled
  ladder        Stage 4   IS-MCTS round robin + Elo
  annotate      Stage 5   annotated self-play of the strongest agent
  books         Stage 6   LLM-written strategy books (or --prompt-only)
  play          debug     play one game between two agent specs, print the log
  eval                    ONE COMMAND: cost estimate -> experiment -> novelty -> judge -> report card
                          (dry run unless --yes)
  experiment    Stage 8   subject conditions vs ladder opponents (--resume, --stop-at, --conditions)
  session                 one time-boxed, resumable session of a staged experiment (experiment + novelty
                          + judge + report card), e.g. on Kaggle: --hours 10 [--conditions ...]
  margin-scale            typical final score margin of a game (needed by novelty v2)
  novelty       Stage 8b  novelty v2 analysis of an experiment's subject moves
  judge         Stage 8c  book-adherence labels for an experiment's moves
  report        Stage 9   regenerate results/REPORT_TABLES.md
  spend                   show API spend from the ledger
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

# CUDA allocator: grow segments instead of reserving fixed blocks (less fragmentation with long, varying prompts).
# Must be set before torch initialises CUDA; allocator behaviour only, results unchanged. Set it yourself to override.
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")

import yaml


def load_cfg(path):
    if not path:
        return {}
    with open(path) as f:
        return yaml.safe_load(f) or {}


def resolve_games(arg, cfg=None):
    import scbench.games as G
    from scbench.report import passed_games
    if not arg or arg == ["all"]:
        return G.available_games()
    if arg == ["passed"] or arg == ["all_passed"]:
        return passed_games()
    if len(arg) == 1 and arg[0] in G.BENCHMARK_SETS:
        return list(G.BENCHMARK_SETS[arg[0]])
    return arg


def main(argv=None):
    ap = argparse.ArgumentParser(prog="scbench", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("stage")
    ap.add_argument("--config", default="configs/default.yaml")
    ap.add_argument("--games", nargs="*", default=None, help="game names, 'all', 'passed', or a frozen set such as 'v0.1'")
    ap.add_argument("--n", type=int, default=None, help="number of games (stage-specific)")
    ap.add_argument("--processes", type=int, default=None)
    ap.add_argument("--exp", default=None, help="experiment dir (judge/report)")
    ap.add_argument("--prompt-only", action="store_true")
    ap.add_argument("--agents", nargs=2, default=["ismcts:200", "random"])
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--yes", action="store_true", help="eval: actually run (otherwise cost estimate only)")
    ap.add_argument("--resume", action="store_true",
                    help="eval/experiment: keep existing results and play only the games not yet done")
    ap.add_argument("--conditions", nargs="+", default=None, help="eval/experiment/session: only these condition labels")
    ap.add_argument("--stop-at", type=float, default=None,
                    help="experiment/eval/novelty/judge: Unix time after which nothing new is started")
    ap.add_argument("--hours", type=float, default=None, help="session length (session); eval: same as --stop-at now+hours")
    ap.add_argument("--judge-hours", type=float, default=1.5, help="session: time kept for the book judge")
    ap.add_argument("--follow", default=None,
                    help="novelty: keep analysing new moves until this file exists (then one last pass)")
    ap.add_argument("--nice", type=int, default=0, help="novelty: niceness of the worker processes")
    a = ap.parse_args(argv)
    cfg = load_cfg(a.config)

    if a.stage == "games":
        import scbench.games as G
        print("\n".join(G.available_games()))

    elif a.stage == "design":
        from scbench.design.run import run_designers
        run_designers(cfg.get("designer_llm", {}), n=a.n or 10, start=a.seed, lessons=a.seed > 0)

    elif a.stage == "judge-designs":
        from scbench.design.run import run_judge
        run_judge(cfg.get("judge_llm", {}))

    elif a.stage == "filters":
        from scbench.filters import run_filters
        for g in resolve_games(a.games):
            rep = run_filters(g, cfg.get("filters"), processes=a.processes)
            print(f"== {g}: {'PASS' if rep['pass'] else 'FAIL'} ({rep['seconds']}s)")
            for r in rep["reasons"]:
                print("   " + r)

    elif a.stage == "confirm":
        from scbench.filters import confirm_heuristic
        for g in resolve_games(a.games):
            rep = confirm_heuristic(g, cfg.get("filters"), extra_n=a.n or 30, processes=a.processes)
            print(f"== {g}: {'PASS' if rep['pass'] else 'FAIL'}")
            for r in rep["reasons"]:
                print("   " + r)

    elif a.stage == "pipeline":
        from scbench.pipeline import run_game_pipeline
        for g in resolve_games(a.games):
            try:
                run_game_pipeline(g, cfg, processes=a.processes, log=lambda m: print(m, flush=True))
            except Exception as e:  # one broken game must not stop the queue
                import traceback
                print(f"[{g}] ERROR {type(e).__name__}: {e}", flush=True)
                traceback.print_exc()

    elif a.stage == "relevance":
        from scbench.filters import run_relevance
        for g in resolve_games(a.games):
            rep = run_relevance(g, cfg.get("filters"), cfg.get("novelty"), processes=a.processes)
            print(f"== {g}: relevance {'PASS' if rep['pass_relevance'] else 'FAIL'}, "
                  f"all (a-e) {'PASS' if rep['pass_all'] else 'FAIL'}")
            for r in rep["reasons"]:
                print("   " + r)

    elif a.stage == "relevance-confirm":
        from scbench.filters import confirm_creativity, confirm_hidden_info
        for g in resolve_games(a.games):
            rep, ran = confirm_creativity(g, cfg.get("filters"), cfg.get("novelty"), processes=a.processes)
            rep, ran_e = confirm_hidden_info(g, cfg.get("filters"), processes=a.processes)
            ran = ran or ran_e
            print(f"== {g}: {'confirmed' if ran else 'not a near miss'}; relevance "
                  f"{'PASS' if rep['pass_relevance'] else 'FAIL'}")
            for r in rep["reasons"]:
                if r.startswith(("(d", "(e")):
                    print("   " + r)

    elif a.stage == "margin-scale":
        from scbench.novelty import estimate_margin_scale
        for g in resolve_games(a.games):
            print(f"{g}: {estimate_margin_scale(g):.1f}   (add to configs/default.yaml novelty.margin_scale)")

    elif a.stage == "novelty":
        from scbench.evaluate import _novelty_cfg
        from scbench.novelty import analyse_experiment, follow_experiment
        if a.follow:
            out = follow_experiment(a.exp, _novelty_cfg(cfg), a.follow, processes=a.processes or 4,
                                    stop_at=a.stop_at, nice=a.nice)
        else:
            out = analyse_experiment(a.exp, _novelty_cfg(cfg), processes=a.processes or 4, limit=a.limit,
                                     stop_at=a.stop_at, nice=a.nice)
        print(f"== novelty records in {out}")

    elif a.stage == "ladder":
        from scbench.ladder import run_ladder
        lc = cfg.get("ladder", {})
        for g in resolve_games(a.games or ["passed"]):
            rep = run_ladder(g, lc.get("levels"), a.n or lc.get("n_per_pair", 40), processes=a.processes)
            print(f"== {g}: Elo " + ", ".join(f"{k}={v:.0f}" for k, v in rep["elo"].items()) +
                  f"  monotone={rep['monotone_elo']}")

    elif a.stage == "annotate":
        from scbench.annotate import run_annotate
        ac = cfg.get("annotate", {})
        for g in resolve_games(a.games or ["passed"]):
            run_annotate(g, ac.get("agent", "ismcts:1000:h"), a.n or ac.get("n_games", 20),
                         ac.get("swing", 0.3), processes=a.processes)
            print(f"== {g}: annotated -> results/annotated/{g}.jsonl")

    elif a.stage == "books":
        from scbench.books import write_book
        for g in resolve_games(a.games or ["passed"]):
            p = write_book(g, cfg.get("book_llm", {}), prompt_only=a.prompt_only)
            print(f"== {g}: {p}")

    elif a.stage == "play":
        import pyspiel
        from scbench.agents import make_agent
        from scbench.play import load_game, play_game
        g = resolve_games(a.games)[0]
        game = load_game(g)
        kw = {}
        agents = []
        for i, spec in enumerate(a.agents):
            if spec.startswith("llm"):
                cond = next(c for c in cfg["experiment"]["conditions"] if c["label"] == spec.split(":", 1)[1])
                agents.append(make_agent(spec, game, seed=a.seed + i, cfg=cond))
            else:
                agents.append(make_agent(spec, game, seed=a.seed + i))
        r = play_game(game, agents, a.seed, log_moves=True)
        for m in r["moves"]:
            if m["player"] >= 0:
                extra = f"  -- {m['reason']}" if m.get("reason") else ""
                print(f"P{m['player']} {m['action_str']}{extra}")
        print("returns", r["returns"])

    elif a.stage == "eval":
        from scbench.evaluate import run_eval
        from scbench.evaluate import select_conditions
        import time as _time
        cfg = select_conditions(cfg, a.conditions)
        games = resolve_games(a.games or cfg["experiment"].get("games", ["passed"]))
        stop_at = a.stop_at if a.stop_at is not None else (_time.time() + a.hours * 3600 if a.hours else None)
        run_eval(cfg, games, processes=a.processes, yes=a.yes, resume=a.resume, stop_at=stop_at)

    elif a.stage == "session":
        from scbench.session import run_session
        if not a.hours:
            ap.error("session needs --hours")
        sys.exit(run_session(a.config, a.hours, conditions=a.conditions, judge_hours=a.judge_hours,
                             novelty_processes=a.processes))

    elif a.stage == "experiment":
        from scbench.experiment import run_experiment
        from scbench.evaluate import select_conditions
        ec = dict(select_conditions(cfg, a.conditions)["experiment"])
        if a.n:
            ec["n_games"] = a.n
        games = resolve_games(a.games or ec.get("games", ["passed"]))
        out = run_experiment(ec, games, processes=a.processes, resume=a.resume, stop_at=a.stop_at)
        print(f"== results in {out}")
        from scbench.experiment import failed_conditions
        if failed_conditions(out):
            sys.exit(3)             # the other conditions ran; the session records which ones failed

    elif a.stage == "judge":
        from scbench.harness.judge_book import judge_moves
        out = judge_moves(a.exp, cfg.get("judge_llm", {}), limit=a.limit, conditions=cfg.get("judge_conditions"),
                          stop_at=a.stop_at)
        print(f"== labels in {out}")

    elif a.stage == "report":
        from scbench.report import write_report_tables
        exps = [a.exp] if a.exp else sorted(str(p) for p in Path("results/experiments").glob("*") if p.is_dir())
        print(write_report_tables(exps))

    elif a.stage == "spend":
        from scbench.llm.client import SpendTracker
        led = cfg.get("llm_defaults", {}).get("ledger", "data/spend_ledger.jsonl")
        print(f"total spend: ${SpendTracker(led, 0).total():.4f}")

    else:
        ap.error(f"unknown stage {a.stage}")


if __name__ == "__main__":
    main()
