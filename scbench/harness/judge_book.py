"""Book-adherence judge (LLM): labels every subject move of an experiment.

For each move: given the book, the player's view and the legal moves, the
judge returns which legal moves the book's advice recommends, and whether the
chosen move follows the book. Output: <exp>/book_labels.jsonl keyed by
(game, condition, opponent, seed, ply).

    python -m scbench judge --exp results/experiments/exp1 --config configs/default.yaml
"""

from __future__ import annotations

import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from scbench.harness.llm_player import load_book
from scbench.llm.client import BudgetExceeded, client_from_dict, extract_json

JUDGE_SYSTEM = ("You are a careful, impartial annotator. You judge whether a move in a board "
                "game is the kind of move a given strategy book recommends.")

JUDGE_PROMPT = """# Strategy book
{book}

# Situation (the mover's view)
{status}

# Legal moves
{moves}

# Chosen move
[{action}] {action_str}

Task: Using ONLY the strategy book's advice (not your own opinion of the best move):
1. List the legal move ids the book's advice would recommend here (empty if the book gives no \
applicable advice; include all moves it supports roughly equally).
2. Does the chosen move follow the book? "yes" if it is among the recommended moves or clearly \
applies one of its principles, "no" if it contradicts the book or ignores applicable advice, \
"unclear" if the book has no applicable advice.
3. Quote or paraphrase the single most relevant book rule.

Answer with only JSON: {{"book_moves": [<ids>], "follows_book": "yes|no|unclear", "rule": "..."}}"""


def move_key(m: dict) -> str:
    return f"{m['game']}|{m['condition']}|{m['opponent']}|{m['seed']}|{m['ply']}"


def judge_moves(exp_dir: str, llm_cfg: dict, variant: str = "default", threads: int = 8,
                limit: int | None = None, conditions: list | None = None, stop_at: float | None = None) -> Path:
    """Label moves (resumable: keys already in book_labels.jsonl are skipped).
    conditions: only these conditions, judged in this order (priority); default all.
    stop_at: Unix time after which no new request is started (the rest is left for a later run)."""
    import time
    from scbench.experiment import read_jsonl
    exp = Path(exp_dir)
    out = exp / "book_labels.jsonl"
    done = {r["key"] for r in read_jsonl(out) if "key" in r}
    if out.exists() and out.stat().st_size:
        with open(out, "rb") as f:          # a killed run can leave a line without its newline
            f.seek(-1, 2)
            if f.read(1) != b"\n":
                with open(out, "a") as g:
                    g.write("\n")
    moves = read_jsonl(exp / "moves.jsonl")
    todo = [m for m in moves if move_key(m) not in done and len(m["legal"]) > 1]
    if conditions is not None:
        order = {c: i for i, c in enumerate(conditions)}
        todo = sorted((m for m in todo if m["condition"] in order), key=lambda m: order[m["condition"]])
    if limit:
        todo = todo[:limit]
    print(f"  [judge] {len(todo)} moves to label ({len(done)} already done)", flush=True)
    client = client_from_dict(llm_cfg)
    if getattr(getattr(client, "cfg", None), "provider", None) in ("hf", "python"):
        threads = 1                     # one local model on the GPU: no parallel requests
    books = {}
    # Judge each move against the book that condition actually read (book_variant), so weak or misleading
    # books are scored correctly. Conditions without a book are judged against `variant`.
    used = {}
    if (exp / "config.json").exists():
        for c in json.loads((exp / "config.json").read_text(encoding="utf-8")).get("conditions", []):
            if c.get("book"):
                used[c["label"]] = c.get("book_variant", "default")

    def one(m):
        g = m["game"]
        v = used.get(m["condition"], variant)
        if (g, v) not in books:
            books[(g, v)] = load_book(g, v)
        prompt = JUDGE_PROMPT.format(
            book=books[(g, v)], status=m["status"],
            moves="\n".join(f"[{a}] {s}" for a, s in m["legal"].items()),
            action=m["action"], action_str=m["action_str"])
        r = client.complete([{"role": "user", "content": prompt}], system=JUDGE_SYSTEM,
                            tag=f"judge:{g}", max_tokens=400)
        obj = extract_json(r.text) or {}
        bm = [int(x) for x in obj.get("book_moves", []) if str(x).lstrip("-").isdigit()]
        return {"key": move_key(m), "book_variant": v, "book_moves": bm,
                "follows_book": obj.get("follows_book", "parse_error"),
                "rule": obj.get("rule", ""), "cost_usd": r.cost_usd}

    n = 0
    with open(out, "a") as f, ThreadPoolExecutor(threads) as ex:
        try:
            step = max(1, threads * 2)
            for i in range(0, len(todo), step):
                if stop_at is not None and time.time() >= stop_at:
                    print(f"  [judge] stopped at the deadline after {n}/{len(todo)}", flush=True)
                    break
                for rec in ex.map(one, todo[i:i + step]):
                    f.write(json.dumps(rec) + "\n")
                    f.flush()
                    n += 1
                if n % 100 < step:
                    print(f"  [judge] {n}/{len(todo)}", flush=True)
        except BudgetExceeded as e:
            print(f"  judge stopped: {e}")
    return out
