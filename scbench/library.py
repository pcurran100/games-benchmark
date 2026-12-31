"""Library of annotated games (creativity track, context setup D; 31 Dec 2026).

The tested model sees, next to the rules and the strategy book, a library of complete annotated games of
the SAME game, played by the strong search player against itself (``gmcts:1000`` self-play, produced by
``scbench annotate``, stored in ``results/annotated/<game>.jsonl``). Its purpose is a genuinely long context
whose content is relevant to the decision, so that memory methods (KV presses, text methods) have real work
to do.

What a library game contains (rendered from the raw record, nothing summarised or filtered):
  * every observation each player received, in order (both players' views: a finished game with all
    hidden information revealed, which the book never has),
  * every decision: the move, the search's value of it for the mover (-1 sure loss .. +1 sure win),
    its visit share, and the ``alternatives`` strongest other moves with their values,
  * a marker on large value swings (the critical moments found by the search),
  * the final position from both sides and the result.

Which games: all games of the source file whose seeds are disjoint from the evaluation deals, ordered
so that outcomes alternate (Player 0 win, Player 1 win, ...) and then by seed; whole games are added until
the next one would exceed ``size_tokens`` (library tokens = characters / ``chars_per_token``, default 2.7,
calibrated so that they are close to real Qwen2.5 tokens; see docs/v0.2/logs/creativity-setups.md).

Leakage guard: ``check_no_leak`` (called by the experiment runner before any game is played) refuses a
library that contains a game whose deal seed is one of the evaluation deal seeds of that game.

Condition option (llm_player.py):
    library: {size_tokens: 32000, source: [results/annotated, results/annotated/extra], agent: "gmcts:1000",
              alternatives: 3, min_games: 1, exclude_seeds: [...], chars_per_token: 2.7}
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence

ROOT = Path(__file__).resolve().parents[1]

HEADER = (
    "Complete games of this game played by a strong search player against itself, all hidden information "
    "revealed. For every decision: what each player had observed, the move chosen, the search's value of "
    "that move for the player making it (-1 = certain loss, 0 = even, +1 = certain win), the share of the "
    "search spent on it, and the strongest alternatives with their values. '!' marks a large swing in the "
    "search's evaluation (a critical moment). These are different deals from the game you are playing."
)

# chars_per_token 2.7: library text (move lists, numbers, brackets) measured at 1.45-1.53 Qwen2.5 tokens per
# 4 characters (Turning Point, Lamplight Ledger, Saros Seals), so size_tokens is close to real Qwen2.5 tokens.
# It is a fixed constant, not a tokenizer call, so every tested model sees the SAME library.
DEFAULTS = {"size_tokens": 32000, "source": ["results/annotated", "results/annotated/extra"],
            "agent": "gmcts:1000", "alternatives": 3, "min_games": 1, "exclude_seeds": [],
            "chars_per_token": 2.7}


def approx_tokens(text: str, chars_per_token: float = 4.0) -> int:
    return int(len(text) / chars_per_token)


def load_records(game_name: str, source=("results/annotated",), agent: Optional[str] = None) -> List[dict]:
    """Annotated games of `game_name` from one or more source directories (duplicate seeds: first wins)."""
    sources = [source] if isinstance(source, (str, Path)) else list(source)
    recs, seen, found = [], set(), False
    for src in sources:
        p = Path(src)
        if not p.is_absolute():
            p = ROOT / p
        f = p / f"{game_name}.jsonl"
        if not f.exists():
            continue
        found = True
        for line in f.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if (agent is None or r.get("agent") == agent) and int(r["seed"]) not in seen:
                seen.add(int(r["seed"]))
                recs.append(r)
    if not found:
        raise FileNotFoundError(f"no annotated games for {game_name} in {sources} (run: scbench annotate {game_name})")
    return recs


def _history(rec: dict) -> List[int]:
    first = rec["final"].splitlines()[0]
    assert first.startswith("history="), "annotated record without history line"
    return json.loads(first[len("history="):])


def _fmt_value(v) -> str:
    return "n/a" if v is None else f"{v:+.2f}"


def render_game(rec: dict, game, index: int, alternatives: int = 3) -> str:
    """One annotated game as text. Replays the recorded actions to recover both players' complete
    observation logs; checks that the replay agrees with the annotation at every decision."""
    actions = _history(rec)
    moves = {m["ply"]: m for m in rec["moves"]}
    st = game.new_initial_state()
    seen = [0, 0]
    ret = rec["returns"]
    res = ("Player 0 won" if ret[0] > 0 else "Player 1 won" if ret[0] < 0 else "draw")
    out = [f"### Library game {index}: {res} (deal {rec['seed']})"]
    ply = 0

    def flush():
        for p in (0, 1):
            log = st.observation_log(p)
            for line in log[seen[p]:]:
                out.append(f"P{p} sees: {line}")
            seen[p] = len(log)

    for a in actions:
        if st.is_chance_node():
            st.apply_action(a)
            continue
        flush()
        pl = st.current_player()
        m = moves.get(ply)
        if m is None or m["action"] != a or m["player"] != pl:
            raise ValueError(f"annotated record {rec['game']} seed {rec['seed']} disagrees with replay at ply {ply}")
        alts = m.get("alternatives") or []
        total = sum(x["visits"] for x in alts) or 1
        chosen = next((x for x in alts if x["action"] == a), None)
        others = [x for x in alts if x["action"] != a][:alternatives]
        mark = "! " if m.get("swings") else ""
        line = f"{mark}Decision {ply + 1}, P{pl} plays: {m['action_str']}"
        if chosen is not None:
            line += f" [value {_fmt_value(chosen['value'])}, search share {chosen['visits'] / total:.0%}]"
        if others:
            line += "; alternatives: " + "; ".join(
                f"{x['action_str']} [{_fmt_value(x['value'])}, {x['visits'] / total:.0%}]" for x in others)
        if m.get("swings"):
            line += "; swing " + ", ".join(f"{s['delta']:+.2f}" for s in m["swings"])
        out.append(line)
        st.apply_action(a)
        ply += 1
    flush()
    if not st.is_terminal():
        raise ValueError(f"annotated record {rec['game']} seed {rec['seed']} does not reach the end of the game")
    final = rec["final"].split("\n", 1)[1]
    out.append(f"Final position (both views):\n{final}")
    out.append(f"Result: {res}.")
    return "\n".join(out)


def _balanced_order(recs: Sequence[dict]) -> List[dict]:
    """Alternate outcomes (P0 wins, P1 wins, draws), each group in seed order: any prefix of the library
    has varied results."""
    groups = [sorted([r for r in recs if (r["returns"][0] > 0, r["returns"][0] < 0) == key],
                     key=lambda r: r["seed"]) for key in ((True, False), (False, True), (False, False))]
    out, i = [], 0
    while any(groups):
        g = groups[i % 3]
        if g:
            out.append(g.pop(0))
        i += 1
    return out


_CACHE: Dict[str, Dict] = {}


def build_library(game_name: str, game, spec: Optional[dict] = None) -> Dict:
    """Returns {"text": ..., "seeds": [...], "tokens": size in library tokens, "n_games": ...}.
    Cached per (game, spec): the same library is used for every move of every game of a condition."""
    cfg = {**DEFAULTS, **(spec or {})}
    key = json.dumps([game_name, cfg], sort_keys=True, default=str)
    if key not in _CACHE:
        _CACHE[key] = _build(game_name, game, cfg)
    return _CACHE[key]


def _build(game_name: str, game, cfg: dict) -> Dict:
    cpt = float(cfg["chars_per_token"])
    excl = set(int(s) for s in cfg["exclude_seeds"])
    recs = [r for r in load_records(game_name, cfg["source"], cfg["agent"]) if int(r["seed"]) not in excl]
    budget = int(cfg["size_tokens"])
    blocks, seeds, used = [], [], approx_tokens(HEADER, cpt) + 2
    for r in _balanced_order(recs):
        b = render_game(r, game, len(blocks) + 1, int(cfg["alternatives"]))
        t = approx_tokens(b, cpt) + 1
        if used + t > budget:
            continue           # try the remaining (possibly shorter) games
        blocks.append(b)
        seeds.append(int(r["seed"]))
        used += t
    if len(blocks) < int(cfg["min_games"]):
        raise ValueError(f"library for {game_name}: only {len(blocks)} games fit in {budget} tokens")
    text = HEADER + "\n\n" + "\n\n".join(blocks)
    return {"text": text, "seeds": seeds, "tokens": approx_tokens(text, cpt), "n_games": len(blocks)}


def library_seeds(game_name: str, spec: Optional[dict] = None) -> List[int]:
    """Deal seeds of every game the library may draw on (cheap: no rendering)."""
    cfg = {**DEFAULTS, **(spec or {})}
    excl = set(int(s) for s in cfg["exclude_seeds"])
    return sorted(int(r["seed"]) for r in load_records(game_name, cfg["source"], cfg["agent"])
                  if int(r["seed"]) not in excl)


def check_no_leak(game_name: str, spec: Optional[dict], eval_seeds: Iterable[int]) -> None:
    """Raise if a library game uses an evaluation deal (same seed => same chance stream => same deal)."""
    bad = sorted(set(library_seeds(game_name, spec)) & set(int(s) for s in eval_seeds))
    if bad:
        raise ValueError(f"library for {game_name} contains evaluation deals (seeds {bad[:10]}); "
                         "use other annotation seeds or exclude_seeds")
