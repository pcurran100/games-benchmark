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


# Game logs (sentences with numbers) measured at 2.8-3.0 characters per Qwen2.5 token (Turning Point, Slag
# Ledger, Tidepress, Saros Seals; 31 Dec 2026). Rules and books are closer to 4 (see _prompt_tokens).
LOG_CHARS_PER_TOKEN = 2.9
_RECORD_TOKENS = {}


def record_tokens(game: str, n: int = 2) -> float:
    """Tokens of one player's complete game record (observation log), mean of `n` greedy self-play games."""
    if game not in _RECORD_TOKENS:
        from scbench.agents import make_agent
        from scbench.play import load_game, play_game
        g = load_game(game)
        sizes = []
        for seed in range(n):
            end = {}
            play_game(g, [make_agent("greedy", g, seed), make_agent("greedy", g, seed + 1)], seed,
                      on_end=lambda st: end.update(s=st))
            sizes += [len("\n".join(end["s"].observation_log(p))) / LOG_CHARS_PER_TOKEN for p in (0, 1)]
        _RECORD_TOKENS[game] = sum(sizes) / len(sizes)
    return _RECORD_TOKENS[game]


def carried_tokens(game: str, cond: dict, k: int) -> float:
    """Tokens carried into game k (0-based) of a match: k full records, an own-notes notebook, or nothing.
    A memory method at a stated level (at_level) keeps that share of the compressible context; a KV press
    still reads every token (prefill), so it costs the full amount here."""
    if cond.get("carry_notes"):
        return float(cond.get("notes_tokens", 1000)) if k > 0 else 0.0
    if not cond.get("carry_games"):
        return 0.0
    return k * (record_tokens(game) + 25)


def match_prompt_tokens(game: str, cond: dict, K: int) -> list:
    """Average prompt tokens per move for each game index of a match (carried records included)."""
    # _prompt_tokens assumes ~25 tokens of log per decision; use this game's measured record instead
    base = _prompt_tokens(game, cond) + max(0.0, record_tokens(game) - 25 * _game_decisions(game)) / 2
    mem = cond.get("memory") or {}
    out = []
    for k in range(K):
        past = carried_tokens(game, cond, k)
        if isinstance(mem, dict) and mem.get("name") == "at_level":
            lv = float(mem.get("level", 0.5))
            out.append(min(base + past, max(base, lv * (base + past))))
        else:
            out.append(base + past)
    return out


def seconds_per_move_t4(prompt_tokens: float, output_tokens: float = 60, reused_tokens: float = 0) -> float:
    """Rough time per move for a 7B model in fp16 split over 2x T4 (Kaggle), fresh prompt every move.
    Prefill ~1,100 tokens/s at short length plus an attention term growing with length (attention FLOPs
    equal the linear ones at ~75k tokens; assumed half as efficient on T4), decode ~17 tokens/s.
    Calibrated to the 17 Dec 2026 shakedown (6-7 s per move at ~3.5k tokens). KV presses do not shorten
    the prefill (the full prompt is read, then compressed), so they get the same time.

    reused_tokens (prefix caching): that many leading tokens come from the cache; only the other m tokens are
    prefilled, each attending to the reused ones: m/1100 + m*(reused + m/2)/(1100*37500/2), which equals the
    fresh formula when reused_tokens = 0. Decode is assumed unchanged (it reads the same cache either way).
    The one-off prefill of the cached part is not included (see prefix_rebuild_seconds_t4)."""
    n = float(prompt_tokens)
    p = min(max(0.0, float(reused_tokens)), n)
    m = n - p
    return m / 1100 + m * (p + m / 2) / (1100 * 37500 / 2) + output_tokens / 17


def prefix_rebuild_seconds_t4(stable_tokens: float) -> float:
    """Prefilling the cached part once (stable mode: once per game, when rules/book/library/records change)."""
    p = float(stable_tokens)
    return p / 1100 * (1 + p / 37500)


def stable_tokens(game: str, cond: dict, k: int = 0) -> float:
    """Tokens of the game-stable start of the prompt (what prefix caching reuses in stable mode): system text
    and headers (~60), rules, book, library, and the records or notebook carried into game k of a match."""
    parts = _part_tokens(game, cond)
    return 60 + parts["rules"] + parts["book"] + parts["library"] + carried_tokens(game, cond, k)


def estimate_cost(cfg: dict, games: list, remaining: dict = None) -> dict:
    """Per LLM condition: moves, USD, prompt tokens, hours on 2x T4. `remaining` ({label: share of the
    condition's games still to play}, from an experiment being resumed) adds `remaining_t4_hours`."""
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
            per_k = match_prompt_tokens(g, cond, K) if K > 1 else [_prompt_tokens(g, cond)]
            usd += m * (sum(per_k) / len(per_k) * pin + out_tok * pout) / 1e6
        press = (cond["llm"].get("kv_press") or {}).get("name", "")
        K = int(ex.get("match_length", 1))
        per_game = {g: (match_prompt_tokens(g, cond, K) if K > 1 else [_prompt_tokens(g, cond)]) for g in games}
        ptok = sum(sum(v) / len(v) for v in per_game.values()) / max(1, len(games))
        hours = None
        mem_hours = None
        hours_cached = None
        from scbench.llm.prefix_cache import eligibility
        pc_ok, pc_why = eligibility(cond)
        if cond["llm"].get("provider") == "hf":
            # per match: every game index with its own prompt size; own notes add one call per game
            notes_s = (seconds_per_move_t4(record_tokens(games[0]) + 2000, float(cond.get("notes_tokens", 1000)))
                       if cond.get("carry_notes") else 0.0)
            hours = sum(len(ex["opponents"]) * int(ex.get("n_games", 10))
                        * sum(_game_decisions(g) / 2 * seconds_per_move_t4(t) + notes_s for t in per_game[g])
                        for g in games) / 3600
            n_played = lambda g: len(ex["opponents"]) * int(ex.get("n_games", 10)) * K
            mem_hours = sum(memory_seconds_t4(g, cond, n_played(g), n_played(g) * _game_decisions(g) / 2) for g in games) / 3600
            hours += mem_hours
            if pc_ok:
                # same model calls with the stable part reused; one rebuild of it per game played
                hours_cached = mem_hours + sum(
                    len(ex["opponents"]) * int(ex.get("n_games", 10))
                    * sum(_game_decisions(g) / 2 * seconds_per_move_t4(t, reused_tokens=stable_tokens(g, cond, k))
                          + prefix_rebuild_seconds_t4(stable_tokens(g, cond, k)) + notes_s
                          for k, t in enumerate(per_game[g]))
                    for g in games) / 3600
        mname = (cond.get("memory") or {}).get("name", "") if isinstance(cond.get("memory"), dict) else ""
        row = {"condition": cond["label"], "model": model + (f" + {press}" if press else "")
               + (f" + {mname}" if mname in ("llmlingua2", "llm_summary") else ""),
               "moves": int(moves), "usd": round(usd, 2), "prompt_tokens": int(ptok),
               "t4_hours": None if hours is None else round(hours, 1),
               "memory_method_hours": None if not mem_hours else round(mem_hours, 1),
               "t4_hours_prefix_cache": None if hours_cached is None else round(hours_cached, 1),
               "prefix_cache": None if not cond.get("prefix_cache") else ("eligible" if pc_ok else pc_why)}
        if K > 1:
            row["max_prompt_tokens"] = int(max(max(v) for v in per_game.values()))
        if remaining is not None and hours is not None:
            row["remaining_t4_hours"] = round(hours * float(remaining.get(cond["label"], 1.0)), 1)
        out["rows"].append(row)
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
    from scbench.experiment import read_jsonl
    games = read_jsonl(exp / "games.jsonl")
    nov = read_jsonl(exp / "novelty.jsonl")
    labels = {r["key"]: r for r in read_jsonl(exp / "book_labels.jsonl")}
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
            tail += ["", error_table(analyse(read_jsonl(exp / "moves.jsonl")))]
    if any("game_index" in g for g in games):
        from scbench.learning import report as learning_report
        lc = {}
        if (exp / "config.json").exists():
            lc = json.loads((exp / "config.json").read_text()).get("learning") or {}
        tail += ["", learning_report(games, nov, lc.get("control"), lc.get("threshold"), int(lc.get("window", 3)))]
    return head + "\n".join(rows) + "\n" + ("\n".join(tail) + "\n" if tail else "")


def _novelty_cfg(cfg):
    """Novelty settings: the config's own block, completed from configs/default.yaml (margin scales etc.)."""
    import yaml
    base = (yaml.safe_load(open(Path(__file__).resolve().parent.parent / "configs" / "default.yaml")) or {}).get("novelty", {})
    own = cfg.get("novelty") or {}
    merged = {**base, **own}
    merged["margin_scale"] = {**base.get("margin_scale", {}), **own.get("margin_scale", {})}
    return merged


def remaining_share(cfg: dict, games: list, out_root: str = "results/experiments") -> dict:
    """{label: share of the condition's games not yet in <out_root>/<name>/games.jsonl} (1.0 if none)."""
    from scbench.experiment import _job_keys, build_jobs, game_key, read_jsonl
    ex = cfg["experiment"]
    have = {game_key(g) for g in read_jsonl(Path(out_root) / ex.get("name", "exp") / "games.jsonl")}
    tot, rem = defaultdict(int), defaultdict(int)
    for job in build_jobs(ex, games):
        lab = job[1]["label"]
        tot[lab] += 1
        rem[lab] += not all(k in have for k in _job_keys(job))
    return {lab: rem[lab] / tot[lab] for lab in tot}


def select_conditions(cfg: dict, labels) -> dict:
    """Copy of cfg whose experiment keeps only the named conditions (in the config's order)."""
    if not labels:
        return cfg
    conds = cfg["experiment"]["conditions"]
    unknown = sorted(set(labels) - {c["label"] for c in conds})
    if unknown:
        raise ValueError(f"unknown condition(s) {unknown}; config has {[c['label'] for c in conds]}")
    return {**cfg, "experiment": {**cfg["experiment"], "conditions": [c for c in conds if c["label"] in labels]}}


def run_eval(cfg: dict, games: list, processes=None, yes=False, log=print, resume=False, stop_at=None):
    """Dry run (estimate) unless yes. resume: continue an existing experiment (finished games are kept and
    skipped; the estimate then also shows the remaining hours). stop_at: Unix time at which the experiment
    stops starting games; the analysis steps then run on what was played."""
    from scbench.harness.llm_player import load_book
    missing = sorted({f"books/{g}/{c.get('book_variant', 'default')}.md" for c in cfg["experiment"]["conditions"]
                      if c.get("book") for g in games if not load_book(g, c.get("book_variant", "default"))})
    if missing:
        raise FileNotFoundError("strategy books missing: " + ", ".join(missing))
    from scbench.experiment import check_libraries
    check_libraries(cfg["experiment"], games)        # setup D: no library game may use an evaluation deal
    rem = None
    if resume and (Path("results/experiments") / cfg["experiment"].get("name", "exp") / "games.jsonl").exists():
        rem = remaining_share(cfg, games)
    est = estimate_cost(cfg, games, rem)
    log(f"Cost estimate for {len(games)} games, {est['llm_moves']} LLM moves: ${est['total_usd']:.2f} (incl. 15% margin)")
    from scbench.llm.prefix_cache import resolve_conditions
    _, pc_status = resolve_conditions(cfg["experiment"]["conditions"])
    for r in est["rows"]:
        t4 = f"  ~{r['t4_hours']:.1f} h on 2x T4" if r.get("t4_hours") is not None else ""
        if r.get("memory_method_hours"):
            t4 += f" (of which memory method ~{r['memory_method_hours']:.1f} h)"
        if r.get("remaining_t4_hours") is not None:
            t4 += f"  [remaining ~{r['remaining_t4_hours']:.1f} h]"
        if r.get("t4_hours_prefix_cache") is not None:
            t4 += f"; ~{r['t4_hours_prefix_cache']:.1f} h with prefix cache"
        mx = f" (max ~{r['max_prompt_tokens']})" if r.get("max_prompt_tokens") else ""
        log(f"   {r['condition']:28s} {r['model']:20s} {r['moves']:6d} moves  ~{r['prompt_tokens']:6d} prompt tokens/move{mx}"
            f"  ${r['usd']:.2f}{t4}")
    hrs = [r["t4_hours"] for r in est["rows"] if r.get("t4_hours") is not None]
    if hrs:
        log(f"   local model time, all conditions: ~{sum(hrs):.1f} h on 2x T4 (rough model, see seconds_per_move_t4)")
        if rem is not None:
            log(f"   remaining (resume): ~{sum(r.get('remaining_t4_hours') or 0 for r in est['rows']):.1f} h")
        if any(r.get("t4_hours_prefix_cache") is not None for r in est["rows"]):
            hc = sum(r["t4_hours_prefix_cache"] if r.get("t4_hours_prefix_cache") is not None else (r["t4_hours"] or 0)
                     for r in est["rows"] if r.get("t4_hours") is not None)
            log(f"   ... with prefix caching where eligible: ~{hc:.1f} h (only if each condition's equivalence check passes)")
    for label, st in pc_status.items():
        log(f"   prefix cache {label}: {'ON' if st['enabled'] else 'off'} ({st['reason']})")
    budget = max([float((c.get("llm") or {}).get("budget_usd", 0)) for c in cfg["experiment"]["conditions"]] + [0])
    if est["total_usd"] > budget > 0:
        log(f"WARNING: estimate exceeds budget_usd {budget:.2f}; the client stops at the budget.")
    if not yes:
        log("Dry run only. Re-run with --yes to execute.")
        return None
    from scbench.experiment import run_experiment
    from scbench.novelty import analyse_experiment
    out = run_experiment(cfg["experiment"], games, processes=processes, resume=resume, stop_at=stop_at)
    analyse_experiment(out, _novelty_cfg(cfg), processes=processes or 4)
    jl = cfg.get("judge_llm") or {}
    if jl and jl.get("provider") not in (None, "mock") and any(c.get("book") for c in cfg["experiment"]["conditions"]):
        from scbench.harness.judge_book import judge_moves
        judge_moves(str(out), jl, conditions=cfg.get("judge_conditions"))
    card = report_card(str(out), cfg["experiment"].get("baseline_condition", cfg["experiment"]["conditions"][0]["label"]))
    (Path(out) / "REPORT.md").write_text(card, encoding="utf-8")
    log(card)
    return out
