"""One-command evaluation for teammates (15 Dec 2026).

    ./run.sh python -m scbench eval --config configs/pilot_v01.yaml          # prints the cost estimate
    ./run.sh python -m scbench eval --config configs/pilot_v01.yaml --yes    # runs everything

Steps: cost estimate -> experiment (LLM + baseline conditions vs ladder opponents) -> novelty v2 analysis
-> book-adherence judge (if a judge LLM is configured) -> report card
(results/experiments/<name>/REPORT.md).

The report card compares every condition with `baseline_condition` on the SAME deals and seats (paired):
score difference with a bootstrap 95% CI, and differences in novelty / soundness / book adherence.
"""

from __future__ import annotations

import json
import random
from collections import defaultdict
from pathlib import Path

from scbench.llm.client import PRICES


def _game_decisions(game):
    p = Path("results/filters", f"{game}.json")
    if p.exists():
        r = json.loads(p.read_text())
        return float(r["checks"]["random"]["mean_decisions"])
    from scbench.play import load_game
    return float(getattr(load_game(game), "TYPICAL_DECISIONS", 60))


def _part_tokens(game, cond):
    """Average size per move of each compressible part (Qwen2.5-like tokens): rules, book, library, half the
    final history, notes."""
    from scbench.play import load_game
    g = load_game(game)
    rules = len(g.RULES) / 4
    book = 0
    if cond.get("book"):
        bp = Path("books", game, f"{cond.get('book_variant', 'default')}.md")
        book = len(bp.read_text(encoding="utf-8")) / 4 if bp.exists() else 1300
    library = 0
    if cond.get("library"):
        from scbench.library import build_library
        library = build_library(game, g, cond["library"])["tokens"]     # calibrated to Qwen2.5 tokens
    hist = 25 * _game_decisions(game) / 2          # ~25 tokens of log per decision, half on average
    notes = (40 if cond.get("notes_mode") != "full" else 300) * _game_decisions(game) / 4 if cond.get("keep_notes") else 0
    return {"rules": rules, "book": book, "library": library, "history": hist, "notes": notes}


JOINT_METHODS = ("budget", "llmlingua2", "llm_summary")
_DEFAULT_TARGETS = {"llm_summary": ["history"]}


def _prompt_tokens(game, cond):
    """Average prompt tokens per move. A joint-budget memory method (budget, llmlingua2, llm_summary) with
    `ratio` keeps that share of its targeted parts (keep parts included), `max_tokens` caps them."""
    parts = _part_tokens(game, cond)
    total = sum(parts.values()) + 300
    mem = cond.get("memory") or {}
    if not isinstance(mem, dict):
        return total
    if mem.get("name") in JOINT_METHODS:
        tg = sum(parts.get(t, 0) for t in (mem.get("targets") or _DEFAULT_TARGETS.get(mem["name"], ["book"])))
        if mem.get("max_tokens") is not None:
            return total - tg + min(tg, float(mem["max_tokens"]))
        return total - tg + tg * float(mem.get("ratio", 0.5))
    if mem.get("name") == "truncate":
        return total - parts["book"] * (1 - float(mem.get("ratio", 0.5)))
    return total


def _prefill_s(n):
    return n / 1100 * (1 + n / 37500)


DECODE_TOK_S = 17.0
LINGUA_TOK_S = 3000.0       # xlm-roberta-large forward on one T4, fp32 (assumed; not measured)
LINGUA_SELECT_S = 2.0e-5    # CPU seconds per token per rate-search pass (llmlingua word selection; measured on WSL CPU)


def memory_seconds_t4(game, cond, games_played, llm_moves):
    """Extra model time of a memory method beyond the moves themselves (2x T4), for the whole condition.

    llmlingua2: one forward pass over each targeted part per game and process (memoised), plus ~4 passes of
    word selection per move (the budget changes as the kept history grows).
    llm_summary: static parts (rules, book, library) summarised once per game (map step: read the part, write
    its budget; a cache hit when the same budget bucket recurs on another deal, so this is an upper bound);
    growing parts (history, notes, past_games) re-summarised whenever summary + new lines no longer fit
    (headroom 0.2): geometric growth, each refresh reads the whole part and writes (1 - headroom) x its
    budget. Decode at 17 tokens/s dominates; the model usually writes less than asked, so this is an upper
    bound."""
    mem = cond.get("memory") or {}
    if not isinstance(mem, dict) or mem.get("name") not in ("llmlingua2", "llm_summary") or mem.get("ratio") is None:
        return 0.0
    parts = _part_tokens(game, cond)
    targets = mem.get("targets") or _DEFAULT_TARGETS.get(mem["name"], ["book"])
    pols = mem.get("policies") or {}
    r = float(mem["ratio"])
    tg_total = sum(parts.get(t, 0) for t in targets)
    kept = sum(parts.get(t, 0) for t in targets if pols.get(t) == "keep")
    rest = tg_total - kept
    if rest <= 0:
        return 0.0
    keep_rest = max(0.0, (r * tg_total - kept) / rest)         # keep fraction of the compressed parts
    comp = [t for t in targets if pols.get(t) != "keep" and parts.get(t, 0) > 0]
    secs = 0.0
    if mem["name"] == "llmlingua2":
        n = sum(parts[t] for t in comp)
        secs += games_played * n / LINGUA_TOK_S + llm_moves * 4 * n * LINGUA_SELECT_S
        return secs
    h = float(mem.get("headroom", 0.2))
    for t in comp:
        if t in ("history", "notes", "past_games"):
            final = 2 * parts[t]                                  # parts[] holds the per-move average (half)
            size, per_game = max(200.0, final * 0.05), 0.0
            grow = 1 + max(0.02, h * keep_rest / max(1e-6, 1 - keep_rest))
            while size < final:
                per_game += _prefill_s(size) + (1 - h) * keep_rest * size / DECODE_TOK_S
                size *= grow
            secs += games_played * per_game
        else:
            secs += games_played * (_prefill_s(min(parts[t], 6000)) * parts[t] / min(parts[t], 6000)
                                    + keep_rest * parts[t] / DECODE_TOK_S)
    return secs


def seconds_per_move_t4(prompt_tokens: float, output_tokens: float = 60) -> float:
    """Rough time per move for a 7B model in fp16 split over 2x T4 (Kaggle), fresh prompt every move.
    Prefill ~1,100 tokens/s at short length plus an attention term growing with length (attention FLOPs
    equal the linear ones at ~75k tokens; assumed half as efficient on T4), decode ~17 tokens/s.
    Calibrated to the 17 Dec 2026 shakedown (6-7 s per move at ~3.5k tokens). KV presses do not shorten
    the prefill (the full prompt is read, then compressed), so they get the same time."""
    n = float(prompt_tokens)
    return n / 1100 * (1 + n / 37500) + output_tokens / 17


def estimate_cost(cfg: dict, games: list) -> dict:
    ex = cfg["experiment"]
    out = {"rows": [], "total_usd": 0.0, "llm_moves": 0}
    for cond in ex["conditions"]:
        if cond.get("agent") != "llm":
            continue
        model = cond["llm"]["model"]
        pin, pout = PRICES.get(model, (0.0, 0.0))
        # output includes thinking tokens on current models (billed as output); override per condition
        out_tok = int(cond.get("est_output_tokens", 2000 if cond.get("cot") else 800))
        moves = usd = 0.0
        for g in games:
            K = int(ex.get("match_length", 1))
            n = len(ex["opponents"]) * int(ex.get("n_games", 10)) * K
            m = n * _game_decisions(g) / 2
            moves += m
            past = 25 * _game_decisions(g) * (K - 1) / 2 if cond.get("carry_games") else 0   # average over the match
            usd += m * ((_prompt_tokens(g, cond) + past) * pin + out_tok * pout) / 1e6
        press = (cond["llm"].get("kv_press") or {}).get("name", "")
        ptok = sum(_prompt_tokens(g, cond) for g in games) / max(1, len(games))
        hours = None
        mem_hours = None
        if cond["llm"].get("provider") == "hf":
            n_played = lambda g: len(ex["opponents"]) * int(ex.get("n_games", 10)) * int(ex.get("match_length", 1))
            hours = sum(n_played(g) * _game_decisions(g) / 2 * seconds_per_move_t4(_prompt_tokens(g, cond)) for g in games) / 3600
            mem_hours = sum(memory_seconds_t4(g, cond, n_played(g), n_played(g) * _game_decisions(g) / 2) for g in games) / 3600
            hours += mem_hours
        mname = (cond.get("memory") or {}).get("name", "") if isinstance(cond.get("memory"), dict) else ""
        out["rows"].append({"condition": cond["label"], "model": model + (f" + {press}" if press else "")
                            + (f" + {mname}" if mname in ("llmlingua2", "llm_summary") else ""),
                            "moves": int(moves), "usd": round(usd, 2), "prompt_tokens": int(ptok),
                            "t4_hours": None if hours is None else round(hours, 1),
                            "memory_method_hours": None if not mem_hours else round(mem_hours, 1)})
        out["total_usd"] += usd
        out["llm_moves"] += int(moves)
    out["total_usd"] = round(out["total_usd"] * 1.15, 2)   # +15% for retries, judge calls, summaries
    return out


def _bootstrap_ci(diffs, n=2000, seed=0):
    if not diffs:
        return float("nan"), float("nan"), float("nan")
    rng = random.Random(seed)
    m = sum(diffs) / len(diffs)
    bs = sorted(sum(rng.choice(diffs) for _ in diffs) / len(diffs) for _ in range(n))
    return m, bs[int(0.025 * n)], bs[int(0.975 * n)]


def report_card(exp_dir: str, baseline: str) -> str:
    """Paired comparison of every condition against `baseline`."""
    from scbench.novelty import finalize
    exp = Path(exp_dir)
    games = [json.loads(l) for l in open(exp / "games.jsonl")]
    nov_p = exp / "novelty.jsonl"
    nov = [json.loads(l) for l in open(nov_p)] if nov_p.exists() else []
    lab_p = exp / "book_labels.jsonl"
    labels = {json.loads(l)["key"]: json.loads(l) for l in open(lab_p)} if lab_p.exists() else {}
    sc = lambda r: 1.0 if r > 0 else (0.5 if r == 0 else 0.0)
    by = defaultdict(dict)  # (game, opp, seed) -> cond -> score
    cost = defaultdict(float)
    for g in games:
        by[(g["game"], g["opponent"], g["seed"])][g["condition"]] = sc(g["subject_return"])
        cost[g["condition"]] += g.get("cost_usd", 0.0)
    conds = sorted({g["condition"] for g in games})
    # per-condition novelty aggregates
    agg = defaultdict(lambda: defaultdict(float))
    for r in nov:
        lab = labels.get(r["key"])
        f = finalize(r, lab["book_moves"] if lab else None)
        a = agg[r["condition"]]
        a["n"] += 1; a["regret"] += f["regret"]; a["open"] += f["open"]
        if f["open"]:
            a["sound"] += f["sound"]; a["novel"] += f["novel"]
            if f["sound"]:
                a["unconv"] += f["unconventional"]; a["chance"] += f["chance_unconv"]
        if lab:
            a["lab"] += 1; a["follows"] += lab.get("follows_book") == "yes"
    rows = ["| condition | games | score | Δ score vs baseline [95% CI] | mean regret | sound at open | "
            "unconventional when sound (chance) | NOVEL / open | follows book | API $ |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for c in conds:
        cells = [by[k][c] for k in by if c in by[k]]
        diffs = [by[k][c] - by[k][baseline] for k in by if c in by[k] and baseline in by[k]]
        m, lo, hi = _bootstrap_ci(diffs)
        a = agg[c]
        f = lambda x, d: f"{x / d:.3f}" if d else "-"
        delta = "—" if c == baseline else (f"{m:+.3f} [{lo:+.3f},{hi:+.3f}]" if diffs else "-")
        rows.append(f"| {c} | {len(cells)} | {sum(cells) / len(cells):.3f} | {delta} | {f(a['regret'], a['n'])} | "
                    f"{f(a['sound'], a['open'])} | {f(a['unconv'], a['sound'])} ({f(a['chance'], a['sound'])}) | "
                    f"{f(a['novel'], a['open'])} | {f(a['follows'], a['lab'])} | {cost[c]:.2f} |")
    head = (f"# Report card: `{exp.name}`\n\nBaseline condition: **{baseline}**. Δ score is paired over identical "
            "deals and seats (bootstrap 95% CI). Novelty v2 definitions: scbench/novelty.py. 'Chance' is the "
            "unconventional rate a random choice among sound moves would give.\n\n")
    from scbench.creativity import summarise, table
    tail = []
    for adv in (["book"] if labels else []) + ["greedy"]:
        tail += ["", table(summarise(nov, adv, labels), adv)]
    played = {g["game"] for g in games}
    if (exp / "moves.jsonl").exists():
        from scbench import traps
        if any(r["accepted"] for g, ts in traps.measured().items() if g in played for r in ts.values()):
            tail += ["", traps.score_table(exp)]
        if any(g.startswith("glacier_march") for g in played):
            from membench.errors import analyse, table as error_table
            tail += ["", error_table(analyse(json.loads(x) for x in open(exp / "moves.jsonl", encoding="utf-8")))]
    if any("game_index" in g for g in games):
        from scbench.learning import report as learning_report
        tail += ["", learning_report(games, nov)]
    return head + "\n".join(rows) + "\n" + ("\n".join(tail) + "\n" if tail else "")


def _novelty_cfg(cfg):
    """Novelty settings: the config's own block, completed from configs/default.yaml (margin scales etc.)."""
    import yaml
    base = (yaml.safe_load(open(Path(__file__).resolve().parent.parent / "configs" / "default.yaml")) or {}).get("novelty", {})
    own = cfg.get("novelty") or {}
    merged = {**base, **own}
    merged["margin_scale"] = {**base.get("margin_scale", {}), **own.get("margin_scale", {})}
    return merged


def run_eval(cfg: dict, games: list, processes=None, yes=False, log=print):
    from scbench.harness.llm_player import load_book
    missing = sorted({f"books/{g}/{c.get('book_variant', 'default')}.md" for c in cfg["experiment"]["conditions"]
                      if c.get("book") for g in games if not load_book(g, c.get("book_variant", "default"))})
    if missing:
        raise FileNotFoundError("strategy books missing: " + ", ".join(missing))
    from scbench.experiment import check_libraries
    check_libraries(cfg["experiment"], games)        # setup D: no library game may use an evaluation deal
    est = estimate_cost(cfg, games)
    log(f"Cost estimate for {len(games)} games, {est['llm_moves']} LLM moves: ${est['total_usd']:.2f} (incl. 15% margin)")
    for r in est["rows"]:
        t4 = f"  ~{r['t4_hours']:.1f} h on 2x T4" if r.get("t4_hours") is not None else ""
        if r.get("memory_method_hours"):
            t4 += f" (of which memory method ~{r['memory_method_hours']:.1f} h)"
        log(f"   {r['condition']:28s} {r['model']:20s} {r['moves']:6d} moves  ~{r['prompt_tokens']:6d} prompt tokens/move"
            f"  ${r['usd']:.2f}{t4}")
    hrs = [r["t4_hours"] for r in est["rows"] if r.get("t4_hours") is not None]
    if hrs:
        log(f"   local model time, all conditions: ~{sum(hrs):.1f} h on 2x T4 (rough model, see seconds_per_move_t4)")
    budget = max([float((c.get("llm") or {}).get("budget_usd", 0)) for c in cfg["experiment"]["conditions"]] + [0])
    if est["total_usd"] > budget > 0:
        log(f"WARNING: estimate exceeds budget_usd {budget:.2f}; the client stops at the budget.")
    if not yes:
        log("Dry run only. Re-run with --yes to execute.")
        return None
    from scbench.experiment import run_experiment
    from scbench.novelty import analyse_experiment
    out = run_experiment(cfg["experiment"], games, processes=processes)
    analyse_experiment(out, _novelty_cfg(cfg), processes=processes or 4)
    jl = cfg.get("judge_llm") or {}
    if jl and jl.get("provider") not in (None, "mock") and any(c.get("book") for c in cfg["experiment"]["conditions"]):
        from scbench.harness.judge_book import judge_moves
        judge_moves(str(out), jl)
    card = report_card(str(out), cfg["experiment"].get("baseline_condition", cfg["experiment"]["conditions"][0]["label"]))
    (Path(out) / "REPORT.md").write_text(card, encoding="utf-8")
    log(card)
    return out
