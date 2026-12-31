"""Shared machinery for the v0.2 long games (memory track, 32k-128k tokens of history).

Why a separate base: a 128k-token game has ~3,000 decisions and a per-player log of several thousand
entries. scbench's SCState copies every log on every clone and rebuilds the whole log string on every
emit and every information_state_string() call, so search cost would grow with the history. Here:

  * Logs and the action history are append-only ``Log`` objects: a shared immutable prefix (tuple)
    plus a short private suffix (list). Cloning copies only the suffix.
  * Private observations that depend on hidden values (surveys, probe results, scouted values) are
    emitted with a data tuple (``emit(p, text, pdata)``) from which ``_render(pdata)`` rebuilds the
    text. A determinized world rewrites the opponent's private observations by replacing that data
    only; the text is re-rendered lazily when ``observation_log`` is read. Recorded chance outcomes
    are rewritten the same way (``_hsub``, applied by ``history_actions``).
  * ``information_state_string(p)`` is a perfect-recall *key*: player id, log length, an incremental
    hash of the other entries and an incremental hash of the private data. Two states give the same
    string iff their logs are equal (up to hash collisions, ~2^-64). The readable history is
    ``observation_log(p)`` (used by the LLM harness), unchanged.
  * Memory views. ``memory_view(p, mode)`` returns what player p still holds under a memory
    condition, and ``world(p, rng, view)`` draws a full world consistent with the current status,
    the legal moves and that view. Modes (``parse_mode``):
        None            full memory (identical to the game's own full-memory sampler)
        ("k", K)        the last K log entries (K = 0: only the present position)
        ("r", T)        the most recent log entries that fit in T tokens
        ("s", B)        a perfect summary of at most B tokens, kept up to date as the game goes; when
                        facts no longer fit, the one needed furthest in the future (by the public
                        schedule) is dropped first, ties oldest first (Belady's rule)
    Every game keeps, per player, a list of facts with the log index where each was stated.
    Token budgets (T, B) are in Qwen2.5 tokens (the development test model), estimated in-game as
    TOK_RATIO x chars / 4 for log entries and a measured cost per fact for the summary.
"""

from __future__ import annotations

import heapq
from typing import List, Optional

import pyspiel

from scbench.games.base import SCState


class Log:
    """Append-only list with a shared immutable prefix; ``copy()`` is O(suffix)."""

    __slots__ = ("pre", "suf")
    FREEZE = 48

    def __init__(self, pre=(), suf=None):
        self.pre = pre
        self.suf = [] if suf is None else suf

    def append(self, x):
        self.suf.append(x)

    def copy(self):
        if len(self.suf) > self.FREEZE:
            self.pre = self.pre + tuple(self.suf)
            self.suf = []
        return Log(self.pre, self.suf[:])

    def __len__(self):
        return len(self.pre) + len(self.suf)

    def __getitem__(self, i):
        n = len(self.pre)
        if isinstance(i, slice):
            st = i.start or 0
            if i.step is None and st >= n and i.stop is None:
                return self.suf[st - n:]
            return self.tolist()[i]
        if i < 0:
            i += n + len(self.suf)
        return self.pre[i] if i < n else self.suf[i - n]

    def __iter__(self):
        yield from self.pre
        yield from self.suf

    def tolist(self):
        return list(self.pre) + self.suf

    def __eq__(self, other):
        if isinstance(other, Log):
            return len(self) == len(other) and self.tolist() == other.tolist()
        if isinstance(other, list):
            return self.tolist() == other
        return NotImplemented

    def __repr__(self):
        return f"Log(n={len(self)})"


class _Sink:
    """Stand-in for every log of a rollout state (see LongState.nolog_clone): appends vanish."""

    __slots__ = ()

    def append(self, x):
        pass

    def copy(self):
        return self

    def __len__(self):
        return 0

    def __iter__(self):
        return iter(())

    def tolist(self):
        return []


SINK = _Sink()


def parse_mode(s: str):
    """'all' -> None; 'k0' -> ('k', 0); 'r8000' -> ('r', 8000); 's1000' -> ('s', 1000)."""
    if s in ("all", "kall"):
        return None
    if s[0] in "krs" and s[1:].isdigit():
        return (s[0], int(s[1:]))
    raise ValueError(f"bad memory mode {s!r}")


def tok(text: str) -> float:
    """Token estimate used inside the games (chars / 4, one newline per entry)."""
    return (len(text) + 1) / 4.0


class LongState(SCState):
    """Base state for long games. Subclasses list their mutable containers:
    _MUT (flat lists), _NEST (pairs of flat lists), _DICT (flat dicts); everything else must be
    immutable or replaced (never changed in place). Subclasses implement _render(pdata)."""

    _MUT: tuple = ()
    _NEST: tuple = ()
    _DICT: tuple = ()
    _LOGS: tuple = ()      # append-only Log fields
    _LOGS2: tuple = ()     # pairs of append-only Log fields (one per player)
    TOK_RATIO = 1.0        # Qwen2.5 tokens per chars/4 of this game's log (measured per game)
    _nolog = False

    def __init__(self, game):
        pyspiel.State.__init__(self, game)
        self._obs = [Log(), Log()]
        self._pd = [Log(), Log()]          # (log index, private data) per player
        self._hist = Log()
        self._hsub = {}                     # history index -> rewritten chance outcome (worlds only)
        self._sub = (False, False)          # True: player's private texts must be re-rendered
        self._dig = [0, 0]
        self._pdig = [0, 0]
        self._ntok = [0.0, 0.0]             # history tokens (chars / 4) per player
        self._setup()

    def clone(self):
        new = self.__class__.__new__(self.__class__)
        pyspiel.State.__init__(new, self.get_game())
        nd = new.__dict__
        nd.update(self.__dict__)
        if self._nolog:                      # rollout state: logs are sinks, nothing to copy
            for k in self._MUT:
                nd[k] = nd[k][:]
            for k in self._NEST:
                a, b = nd[k]
                nd[k] = [a[:], b[:]]
            for k in self._DICT:
                nd[k] = dict(nd[k])
            return new
        nd["_obs"] = [self._obs[0].copy(), self._obs[1].copy()]
        nd["_pd"] = [self._pd[0].copy(), self._pd[1].copy()]
        nd["_hist"] = self._hist.copy()
        nd["_dig"] = self._dig[:]
        nd["_pdig"] = self._pdig[:]
        nd["_ntok"] = self._ntok[:]
        for k in self._MUT:
            nd[k] = nd[k][:]
        for k in self._NEST:
            a, b = nd[k]
            nd[k] = [a[:], b[:]]
        for k in self._DICT:
            nd[k] = dict(nd[k])
        for k in self._LOGS:
            nd[k] = nd[k].copy()
        for k in self._LOGS2:
            a, b = nd[k]
            nd[k] = [a.copy(), b.copy()]
        return new

    def nolog_clone(self):
        """A clone that keeps no logs, for search rollouts and one-ply evaluations: dynamics, legal
        moves, returns and heuristic are unchanged (none of them reads the logs), only faster. Its
        logs, history and fact lists are sinks; do not use it for keys, status texts or worlds."""
        c = self.clone()
        c._nolog = True
        c._obs = [SINK, SINK]
        c._pd = [SINK, SINK]
        c._hist = SINK
        for k in self._LOGS:
            setattr(c, k, SINK)
        for k in self._LOGS2:
            setattr(c, k, [SINK, SINK])
        return c

    # ------------------------------------------------------------ logging
    def emit(self, viewer: Optional[int], text: str, pdata=None):
        if self._nolog:
            return
        for v in ((0, 1) if viewer is None else (viewer,)):
            o = self._obs[v]
            if pdata is None:
                self._dig[v] = hash((self._dig[v], text))
            else:
                self._pd[v].append((len(o), pdata))
                self._pdig[v] = hash((self._pdig[v], len(o), pdata))
            o.append(text)
            self._ntok[v] += tok(text)

    def _render(self, pdata) -> str:
        raise NotImplementedError

    def observation_log(self, player: int) -> List[str]:
        out = self._obs[player].tolist()
        if self._sub[player]:
            for li, d in self._pd[player]:
                out[li] = self._render(d)
        return out

    def information_state_string(self, player=None):
        if player is None:
            player = self.current_player()
        return f"P{player}|{len(self._obs[player])}|{self._dig[player]}|{self._pdig[player]}"

    def history_tokens(self, player: int) -> float:
        return self._ntok[player]

    def history_actions(self):
        h = [a for _, a, _ in self._hist]
        for i, a in self._hsub.items():
            h[i] = a
        return h

    def history(self):
        return self.history_actions()

    def _rewrite_private(self, p: int, pd: list, hsub: dict):
        """World construction: player p's private observations become `pd` (same log indices)."""
        self._pd[p] = Log(tuple(pd))
        h = 0
        for li, d in pd:
            h = hash((h, li, d))
        self._pdig[p] = h
        s = list(self._sub)
        s[p] = True
        self._sub = tuple(s)
        if hsub:
            self._hsub = {**self._hsub, **hsub}

    # ------------------------------------------------------------ memory views
    def _window_cut(self, p: int, mode) -> int:
        """First log index still remembered under a ('k', K) or ('r', T) mode."""
        obs = self._obs[p]
        L = len(obs)
        if mode[0] == "k":
            return max(0, L - mode[1])
        budget = float(mode[1]) / self.TOK_RATIO       # mode in Qwen2.5 tokens, entries in chars / 4
        i = L
        while i > 0:
            c = tok(obs[i - 1])
            if c > budget:
                break
            budget -= c
            i -= 1
        return i

    def facts(self, p: int):
        """[(log index, fact id, cost in tokens, item)] in the order stated. item: what the fact is
        about (a section or block), used by the summary's retention rule."""
        raise NotImplementedError

    def next_use(self, item, t: int) -> int:
        """When (in schedule steps) the item is next needed, seen from schedule step t; smaller =
        sooner. Public information only."""
        raise NotImplementedError

    def starts(self, p: int):
        """Log indices (player p's log) where each schedule step (round / season) began."""
        raise NotImplementedError

    def time_of(self, p: int, li: int) -> int:
        import bisect
        return max(0, bisect.bisect_right(self.starts(p), li) - 1)

    def _clock(self, p: int):
        """Maps increasing log indices to schedule steps in O(1) amortised (facts come in log order)."""
        st = self.starts(p)
        state = [0]

        def t_of(li):
            i = state[0]
            while i + 1 < len(st) and st[i + 1] <= li:
                i += 1
            state[0] = i
            return i
        return t_of

    def summary_facts(self, p: int, budget: float):
        """Fact ids held by a perfect streaming summary of at most `budget` tokens (see module doc)."""
        held = {}                  # fid -> (cost, item, li)
        total = 0.0
        heap = []
        last_t = None
        t_of = self._clock(p)
        for li, fid, cost, item in self.facts(p):
            if fid in held:
                continue
            t = t_of(li)
            if t != last_t:            # schedule moved on: re-key everything held
                last_t = t
                heap = [(-self.next_use(it, t), l0, f) for f, (_, it, l0) in held.items()]
                heapq.heapify(heap)
            held[fid] = (cost, item, li)
            total += cost
            heapq.heappush(heap, (-self.next_use(item, t), li, fid))
            while total > budget and heap:
                _, _, f = heapq.heappop(heap)
                if f in held:
                    total -= held.pop(f)[0]
        return set(held)

    def summary_size(self, p: int) -> float:
        """Tokens of the complete (lossless) fact summary at present (sum of fact costs)."""
        seen = {}
        for _, fid, cost, _ in self.facts(p):
            seen[fid] = cost
        return sum(seen.values())
