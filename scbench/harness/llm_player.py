"""LLM player: rules + optional book + information state + legal moves -> move.

Config (dict, usually from YAML):
    llm:          LLMConfig fields (provider, model, budget_usd, ...)
    book:         bool, include the strategy book
    book_variant: str, books/<game>/<variant>.md (default "default")
    strict_book:  bool, instruct the model to follow the book strictly (baseline)
    cot:          bool, ask for step-by-step reasoning before the answer
    tools:        bool, allow text-protocol tool calls (book_search, rules)
    max_tool_calls: int
    memory:       memory-method spec applied to context parts (see memory.py)
    memory_aids:  bool, status shows remembered facts (upper-bound control; default off)
    keep_notes:   bool, keep the model's own reasoning from earlier moves in context
                  (context setup B); notes_mode "reason" (one line per move, default) or
                  "full" (the whole reasoning text; use with cot: true)
    carry_games:  bool, match mode: the records of the earlier games of the match stay in context
                  (part name "past_games", so memory methods can target it)
    carry_notes:  bool, match mode, the model's own notes (learning track): after each game the model
                  rewrites a notebook of lessons from that game's record and its previous notebook (at most
                  `notes_tokens`, default 1000); only the notebook is carried to the next game (part name
                  "past_games"). The calls are counted in the game record (between_game_*_tokens).
    library:      dict, context setup D: a library of complete annotated games of the same game
                  (gmcts:1000 self-play) placed after the book and before the current game's history,
                  in the compressible context (part name "library"); see scbench/library.py.
                  e.g. {size_tokens: 32000, alternatives: 3}
    prefix_cache: bool or {mode: stable|incremental, require_check: true, tolerance: ...}: hf provider only,
                  reuse the model's KV state for the part of the prompt that is unchanged during a game
                  (system, rules, book, carried records/notebook, library); refused (runs as before) with a KV
                  press or a text memory method; see scbench/llm/prefix_cache.py

The engine analysis (values of all legal moves, strongest agent's policy) and
book-adherence labels are NOT computed here; the experiment runner computes
them for every move of every condition, so all conditions are scored alike.
"""

from __future__ import annotations

import json
import random
import re
from pathlib import Path
from typing import Dict, List, Optional

from scbench.agents import Agent
from scbench.harness.memory import make_memory
from scbench.llm.client import client_from_dict, extract_json

ROOT = Path(__file__).resolve().parents[2]

SYSTEM = (
    "You are an expert player of abstract strategy games with hidden information. "
    "You are playing a newly invented two-player, zero-sum game. Play to win."
)

FORMAT_COT = (
    "Think through the position step by step (what the opponent likely holds or intends, "
    "what your move reveals, what it sets up). Then, on the last line, output a JSON object "
    '{"move": <move id>, "reason": "<one or two sentences>"}.'
)
FORMAT_DIRECT = (
    'Reply with ONLY a JSON object {"move": <move id>, "reason": "<one sentence>"} and nothing else.'
)
TOOLS_TEXT = (
    "You may consult tools before answering by replying with ONLY a JSON object of the form "
    '{"tool": "book_search", "query": "<keywords>"} (returns the most relevant book passages) or '
    '{"tool": "rules", "query": "<keywords>"} (returns matching rule lines). '
    "You have at most {n} tool calls; after that you must answer with a move."
)
STRICT_TEXT = (
    "IMPORTANT: Follow the strategy book strictly. Choose the move that the book's advice "
    "recommends for this situation; do not deviate from the book's principles even if "
    "you see another idea. If the book gives no specific advice, apply its general principles."
)


def load_book(game_name: str, variant: str = "default") -> str:
    p = ROOT / "books" / game_name / f"{variant}.md"
    return p.read_text(encoding="utf-8") if p.exists() else ""


def _search(text: str, query: str, k: int = 3) -> str:
    """Tiny keyword retrieval over paragraphs (used by the tools option)."""
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    q = set(w.lower() for w in re.findall(r"\w+", query) if len(w) > 2)
    scored = sorted(paras, key=lambda p: -len(q & set(w.lower() for w in re.findall(r"\w+", p))))
    return "\n\n".join(scored[:k]) if scored else "(no match)"


def _parse_move(mv, legal, state, player):
    """Move id from the model's answer. Accepts an integer id, a string starting with an id ("12",
    "[12] ..."), or the exact description of a legal move (smaller open models often answer with the
    description instead of the id)."""
    if isinstance(mv, bool):
        return None
    if isinstance(mv, (int, float)) and int(mv) == mv:
        return int(mv)
    if isinstance(mv, str):
        t = mv.strip()
        m = re.match(r"^\[?(\d+)\]?", t)
        if m and int(m.group(1)) in legal:
            return int(m.group(1))
        low = t.lower().rstrip(".")
        for a in legal:
            if state.action_to_string(player, a).strip().lower().rstrip(".") == low:
                return a
    return None


class LLMAgent(Agent):
    def __init__(self, game, cfg: dict, seed: int = 0, label: Optional[str] = None):
        self.game = game
        self.game_name = game.get_type().short_name
        self.cfg = cfg
        self.client = client_from_dict(cfg.get("llm"))
        from scbench.harness.tokens import token_counter, tokenizer_for
        self.tokenizer_name = tokenizer_for(cfg)
        self.count = token_counter(self.tokenizer_name)          # tested model's tokens (compression level)
        self.memory = make_memory(cfg.get("memory", "identity")).bind(self.tokenizer_name, cfg.get("llm"))
        self.book = load_book(self.game_name, cfg.get("book_variant", "default")) if cfg.get("book") else ""
        if cfg.get("book") and not self.book:
            raise FileNotFoundError(f"no book for {self.game_name}/{cfg.get('book_variant', 'default')}")
        self.rules = game.RULES
        self.rng = random.Random(seed)
        self.seed = seed
        self.name = label or cfg.get("label", "llm")
        self._info = {}
        self.move_index = 0
        self.notes: List[str] = []
        self.past_games: List[str] = []
        self.notebook = ""
        self.games_played = 0
        self.between_game_tokens = (0, 0)    # (in, out) of the last end_game call (own notes)
        self._mem_spent = (0, 0)
        from scbench.llm import prefix_cache
        ok, self.prefix_cache_reason = prefix_cache.eligibility(cfg)
        self.prefix_cache = prefix_cache.settings(cfg)["mode"] if ok else None
        self._stable_chars = None
        self.library = None
        if cfg.get("library"):
            from scbench.library import build_library
            self.library = build_library(self.game_name, game, cfg["library"])

    def reset(self):
        """Start of a game. Records of earlier games of a match are kept (one agent per match)."""
        self.move_index = 0
        self.notes = []

    NOTEBOOK_PROMPT = (
        "# Game rules\n{rules}\n\n# Your notebook so far\n{notebook}\n\n# Record of the game you just played\n"
        "{record}\n\n# Task\nYou will play more games of this match (the earlier records show who you played). Rewrite your "
        "notebook so that it helps you win the next games: how the opponents play, what worked and what did "
        "not, mistakes to avoid, concrete plans. Keep what is still useful from the old notebook. At most {n} "
        "tokens. Output only the new notebook.")

    def end_game(self, state, player):
        """Called by the experiment runner after each game: store what this player observed."""
        self.between_game_tokens = (0, 0)
        self.games_played += 1
        if not (self.cfg.get("carry_games") or self.cfg.get("carry_notes")):
            return
        r = state.returns()[player]
        res = "you WON" if r > 0 else ("you LOST" if r < 0 else "DRAW")
        rec = [f"### Game {self.games_played} of this match: you were Player {player}; result: {res}"]
        rec += state.observation_log(player)
        if self.cfg.get("keep_notes") and self.notes:
            rec += ["Your notes from that game:"] + self.notes
        if not self.cfg.get("carry_notes"):
            self.past_games.append("\n".join(rec))
            return
        n = int(self.cfg.get("notes_tokens", 1000))
        prompt = self.NOTEBOOK_PROMPT.format(rules=self.rules, notebook=self.notebook or "(empty: first game)",
                                             record="\n".join(rec), n=n)
        r = self.client.complete([{"role": "user", "content": prompt}], system=SYSTEM,
                                 tag=f"notes:{self.game_name}", max_tokens=int(n * 1.3) + 50,
                                 seed=hash((self.seed, "notes", self.games_played)) % (2**31))
        self.between_game_tokens = (r.input_tokens, r.output_tokens)
        text = r.text.strip()
        cap = n * 4                                       # characters; the model may overrun its budget
        self.notebook = text if len(text) <= cap else text[:cap] + " [...]"
        self.past_games = [f"### Your notebook after game {self.games_played} (written by you)\n{self.notebook}"]

    # ---------------- prompt -----------------
    def context_parts(self, state, player) -> Dict[str, str]:
        legal = state.legal_actions()
        moves = "\n".join(f"[{a}] {state.action_to_string(player, a)}" for a in legal)
        return {
            "rules": self.rules,
            "book": self.book,
            "past_games": "\n\n".join(self.past_games),
            "library": self.library["text"] if self.library else "",
            "state": self._status(state, player),
            "history": "\n".join(state.observation_log(player)),
            "notes": "\n".join(self.notes) if self.cfg.get("keep_notes") else "",
            "moves": moves,
        }

    def _status(self, state, player) -> str:
        """Current situation. Memory aids (facts recalled from history) are off unless the condition
        sets memory_aids: true; see SCState.memory_aids."""
        aids = bool(self.cfg.get("memory_aids", False))
        if getattr(state, "memory_aids", False) == aids:
            return state.status_text(player)
        s = state.clone()
        s.memory_aids = aids
        return s.status_text(player)

    def build_prompt(self, state, player) -> str:
        raw_parts = self.context_parts(state, player)
        parts = self.memory.apply(raw_parts)
        self._sizes = {"before": sum(len(v) for v in raw_parts.values() if v) // 4,
                       "after": sum(len(v) for v in parts.values() if v) // 4}
        prompt = self._render(parts, player)
        self._compression = self._measure(self._render(raw_parts, player), prompt)
        return prompt

    def _measure(self, raw_prompt: str, prompt: str) -> dict:
        """Achieved compression of the compressible context (system text + everything before the current
        decision, exactly what a KV press compresses), in the tested model's tokens. keep_ratio = text method
        keep x KV press keep; this is the number that must match across methods (31 Dec 2026)."""
        from scbench.llm.client import QUESTION_MARKER
        ctx = lambda p: SYSTEM + "\n\n" + p.split(QUESTION_MARKER, 1)[0]
        full = self.count(ctx(raw_prompt))
        after = full if prompt == raw_prompt else self.count(ctx(prompt))
        press = (self.cfg.get("llm") or {}).get("kv_press") or {}
        kv_keep = 1.0 - float(press["compression_ratio"]) if "compression_ratio" in press else (None if press else 1.0)
        text_keep = after / full if full else 1.0
        st = self.memory.last_stats or {}
        return {"tokenizer": self.tokenizer_name, "context_tokens": full, "after_text_method": after,
                "text_keep": round(text_keep, 4), "kv_keep": kv_keep,
                "keep_ratio": None if kv_keep is None else round(text_keep * kv_keep, 4),
                "memory": {k: v for k, v in st.items() if k != "method"} if st else None}

    def _render(self, parts: Dict[str, str], player) -> str:
        cfg = self.cfg
        from scbench.llm.client import QUESTION_MARKER
        # Context first (what memory methods may compress), then the current decision (never compressed).
        sec = [f"# Game rules\n{parts['rules']}"]
        if parts.get("book"):
            sec.append(f"# Strategy book\n{parts['book']}")
        if parts.get("past_games") and cfg.get("carry_notes"):
            sec.append("# Your notes from the earlier games of this match\nYou wrote these after each game, "
                       f"to learn how this opponent plays and what works.\n{parts['past_games']}")
        elif parts.get("past_games"):
            sec.append("# Earlier games of this match (oldest first)\nUse them to learn how "
                       f"this opponent plays and what works.\n{parts['past_games']}")
        if parts.get("library"):
            sec.append(f"# Library of annotated games ({self.library['n_games']} games)\n{parts['library']}")
        # everything so far is unchanged during a game (prefix caching boundary, in characters)
        self._stable_chars = len("\n\n".join(sec)) + 2
        sec.append(f"# You are Player {player}\n## Everything you have observed so far (oldest first)\n"
                   f"{parts['history'] or '(nothing yet)'}")
        if self.cfg.get("keep_notes"):
            sec.append(f"## Your own notes from earlier moves (oldest first)\n{parts.get('notes') or '(none yet)'}")
        sec.append(QUESTION_MARKER)
        sec.append(f"## Current situation (your view)\n{parts['state']}")
        sec.append(f"## Legal moves (id and description)\n{parts['moves']}")
        instr = []
        if cfg.get("strict_book") and parts.get("book"):
            instr.append(STRICT_TEXT)
        if cfg.get("tools"):
            instr.append(TOOLS_TEXT.replace("{n}", str(cfg.get("max_tool_calls", 2))))
        instr.append(FORMAT_COT if cfg.get("cot") else FORMAT_DIRECT)
        sec.append("## Your task\n" + "\n".join(instr))
        return "\n\n".join(sec)

    # ---------------- acting -----------------
    def step(self, state):
        player = state.current_player()
        legal = state.legal_actions()
        prompt = self.build_prompt(state, player)
        messages = [{"role": "user", "content": prompt}]
        cost, tin, tout, tool_calls, pc_info = 0.0, 0, 0, [], []
        move, reason, raw, parse_ok = None, "", "", False
        max_tools = self.cfg.get("max_tool_calls", 2) if self.cfg.get("tools") else 0
        seed = hash((self.seed, self.move_index)) % (2**31)
        for attempt in range(max_tools + 2):
            r = self.client.complete(messages, system=SYSTEM, tag=f"move:{self.game_name}", seed=seed,
                                     prefix_cache=self.prefix_cache,
                                     prefix_chars=self._stable_chars if self.prefix_cache else None)
            if r.prefix_cache and not r.cached:
                pc_info.append({k: r.prefix_cache.get(k) for k in ("mode", "hit", "reused", "computed")})
            cost += r.cost_usd
            tin += r.input_tokens
            tout += r.output_tokens
            raw = r.text
            obj = extract_json(raw) or {}
            if "tool" in obj and len(tool_calls) < max_tools:
                src = self.book if obj["tool"] == "book_search" else self.rules
                result = _search(src, str(obj.get("query", "")))
                tool_calls.append({"tool": obj["tool"], "query": obj.get("query")})
                messages += [{"role": "assistant", "content": raw},
                             {"role": "user", "content": f"Tool result:\n{result}\n\nNow continue."}]
                continue
            mv = _parse_move(obj.get("move"), legal, state, player)
            if mv in legal:
                move, reason, parse_ok = mv, str(obj.get("reason", "")), True
                break
            messages += [{"role": "assistant", "content": raw},
                         {"role": "user", "content": "That was not a legal move id. " + FORMAT_DIRECT}]
        if move is None:
            move = self.rng.choice(legal)
            reason = "FALLBACK: unparseable/illegal answer; random legal move"
        self.move_index += 1
        spent = (self.memory.spent_in_tokens, self.memory.spent_out_tokens)
        mem_in, mem_out = spent[0] - self._mem_spent[0], spent[1] - self._mem_spent[1]
        self._mem_spent = spent
        if self.cfg.get("keep_notes"):
            note = raw.strip() if self.cfg.get("notes_mode") == "full" else reason
            self.notes.append(f"Move {self.move_index} ({state.action_to_string(player, move)}): {note}")
        self._info = {"reason": reason, "parse_ok": parse_ok, "cost_usd": round(cost, 6),
                      "in_tokens": tin, "out_tokens": tout, "tool_calls": tool_calls,
                      "raw": raw[-1500:], "context_tokens_before_memory": self._sizes["before"],
                      "context_tokens_after_memory": self._sizes["after"], "compression": self._compression,
                      "memory_in_tokens": mem_in, "memory_out_tokens": mem_out}
        if self.prefix_cache:
            self._info["prefix_cache"] = pc_info      # per model call; empty when served from the disk cache
        return move

    def info(self):
        return dict(self._info)


def make_llm_agent(spec: str, game, seed: int = 0, cfg: Optional[dict] = None, **kw):
    """spec 'llm' or 'llm:<label>'; the config dict is passed via agent_kw."""
    if cfg is None:
        raise ValueError("LLM agent needs cfg=... (pass via agent_kw in run_matches)")
    label = spec.split(":", 1)[1] if ":" in spec else cfg.get("label", "llm")
    return LLMAgent(game, cfg, seed=seed, label=label)
