"""Non-LLM agents: random, simple heuristics, and IS-MCTS at configurable budgets.

Agents are created from compact spec strings so they can be named in configs
and rebuilt inside worker processes:

    random            uniform random legal move
    first             always the lowest legal action id
    greedy            one-ply lookahead on the game's heuristic(), averaged over
                      a few determinizations
    ismcts:<sims>     OpenSpiel IS-MCTS with <sims> simulations / move,
                      random-rollout evaluator
    ismcts:<sims>:h   same, but rollouts use an epsilon-greedy one-ply
                      heuristic policy (HeuristicRolloutEvaluator)
"""

from __future__ import annotations

import random
from typing import Dict, Optional

import numpy as np
import pyspiel
from open_spiel.python.algorithms import ismcts as os_ismcts
from open_spiel.python.algorithms import mcts as os_mcts


class Agent:
    name = "agent"

    def reset(self):
        pass

    def step(self, state) -> int:
        raise NotImplementedError

    def info(self) -> dict:
        """Extra per-move information logged by the match runner."""
        return {}


class RandomAgent(Agent):
    def __init__(self, seed=0):
        self.rng = random.Random(seed)
        self.name = "random"

    def step(self, state):
        return self.rng.choice(state.legal_actions())


class FirstLegalAgent(Agent):
    name = "first"

    def __init__(self, seed=0):
        pass

    def step(self, state):
        return state.legal_actions()[0]


class GreedyAgent(Agent):
    """One-ply lookahead on the game's hand-written heuristic (a 'simple player')."""

    def __init__(self, seed=0, n_worlds=4):
        self.rng = random.Random(seed)
        self.n_worlds = n_worlds
        self.name = "greedy"

    def step(self, state):
        p = state.current_player()
        legal = state.legal_actions()
        worlds = []
        for _ in range(self.n_worlds):
            try:
                worlds.append(state.resample(p, self.rng))
            except Exception:
                worlds.append(state.clone())
        best, best_v = [], -1e18
        for a in legal:
            v = 0.0
            for w in worlds:
                c = w.clone()
                c.apply_action(a)
                # resolve chance nodes randomly
                while c.is_chance_node():
                    outs, probs = zip(*c.chance_outcomes())
                    c.apply_action(self.rng.choices(outs, probs)[0])
                if c.is_terminal():
                    v += 1000.0 * c.returns()[p]
                else:
                    v += c.heuristic(p)
            if v > best_v + 1e-9:
                best, best_v = [a], v
            elif abs(v - best_v) <= 1e-9:
                best.append(a)
        return self.rng.choice(best)


class HeuristicRolloutEvaluator:
    """OpenSpiel-style evaluator: play the (determinized) game out with an
    epsilon-greedy one-ply heuristic policy instead of uniformly random moves.

    At each rollout step, with prob. eps play a random move, otherwise look one
    ply ahead over at most `max_candidates` randomly chosen legal moves and
    pick the one maximising the mover's heuristic(). Much less noisy than
    random rollouts in games where random play is nearly meaningless.
    """

    def __init__(self, rng: random.Random, eps: float = 0.15, max_candidates: int = 6):
        self.rng = rng
        self.eps = eps
        self.k = max_candidates

    def _pick(self, s):
        legal = s.legal_actions()
        if len(legal) == 1 or self.rng.random() < self.eps:
            return self.rng.choice(legal)
        cands = legal if len(legal) <= self.k else self.rng.sample(legal, self.k)
        p = s.current_player()
        best, best_v = cands[0], -1e18
        for a in cands:
            c = s.clone()
            c.apply_action(a)
            while c.is_chance_node():
                o, pr = zip(*c.chance_outcomes())
                c.apply_action(self.rng.choices(o, pr)[0])
            v = 1000.0 * c.returns()[p] if c.is_terminal() else c.heuristic(p)
            v += 1e-6 * self.rng.random()  # random tie-break
            if v > best_v:
                best, best_v = a, v
        return best

    def evaluate(self, state):
        s = state.clone()
        while not s.is_terminal():
            if s.is_chance_node():
                o, pr = zip(*s.chance_outcomes())
                s.apply_action(self.rng.choices(o, pr)[0])
            else:
                s.apply_action(self._pick(s))
        return np.array(s.returns())

    def prior(self, state):
        if state.is_chance_node():
            return state.chance_outcomes()
        legal = state.legal_actions()
        return [(a, 1.0 / len(legal)) for a in legal]


class _StatsISMCTSBot(os_ismcts.ISMCTSBot):
    """IS-MCTS bot that keeps root statistics after each search."""

    def run_search(self, state):
        policy = super().run_search(state)
        root = self._root_node
        self.last_root_stats = {
            a: (c.visits, c.return_sum) for a, c in root.child_info.items()
        }
        return policy


class ISMCTSAgent(Agent):
    def __init__(self, game, sims: int, seed: int = 0, uct_c: float = 2.0,
                 max_world_samples: int = -1, rollouts: int = 1, rollout: str = "random",
                 name: Optional[str] = None):
        self.sims = sims
        self.name = name or f"ismcts:{sims}"
        self.rng = random.Random(seed)
        self.np_rng = np.random.RandomState(seed)
        if rollout == "heuristic":
            evaluator = HeuristicRolloutEvaluator(random.Random(seed + 1))
        else:
            evaluator = os_mcts.RandomRolloutEvaluator(n_rollouts=rollouts, random_state=self.np_rng)
        self.bot = _StatsISMCTSBot(
            game, evaluator, uct_c, sims,
            max_world_samples=max_world_samples,
            random_state=self.np_rng,
            final_policy_type=os_ismcts.ISMCTSFinalPolicyType.MAX_VISIT_COUNT,
        )
        self.bot.set_resampler(lambda st, pl: st.resample(pl, self.rng))
        self._last = None

    def analyze(self, state) -> dict:
        """Run a search and return per-action statistics (mover's perspective)."""
        legal = state.legal_actions()
        if len(legal) == 1:
            res = {"visits": {legal[0]: 1}, "values": {legal[0]: float("nan")},
                   "policy": {legal[0]: 1.0}, "root_value": float("nan")}
            self._last = res
            return res
        self.bot.run_search(state)
        stats = self.bot.last_root_stats
        total = sum(v for v, _ in stats.values()) or 1
        visits = {a: int(stats.get(a, (0, 0.0))[0]) for a in legal}
        values = {a: (stats[a][1] / stats[a][0]) if a in stats and stats[a][0] > 0 else float("nan")
                  for a in legal}
        policy = {a: visits[a] / total for a in legal}
        root_value = sum(r for _, r in stats.values()) / total
        res = {"visits": visits, "values": values, "policy": policy, "root_value": root_value}
        self._last = res
        return res

    def step(self, state):
        res = self.analyze(state)
        visits = res["visits"]
        m = max(visits.values())
        best = [a for a, v in visits.items() if v == m]
        if len(best) > 1:  # tie-break on value
            best.sort(key=lambda a: -np.nan_to_num(res["values"][a], nan=-9))
        return best[0]

    def info(self):
        if self._last is None:
            return {}
        r = self._last
        return {"root_value": r["root_value"],
                "visits": {str(a): v for a, v in r["visits"].items()},
                "values": {str(a): (None if v != v else round(v, 4)) for a, v in r["values"].items()}}


def flat_action_values(state, k: int = 24, seed: int = 0, eps: float = 0.15):
    """Value of every legal move, estimated independently of any search policy.

    For each legal action: k determinizations of the mover's information state,
    apply the action, then roll out with the epsilon-greedy heuristic policy.
    Every action gets the same budget, so (unlike UCT root statistics) the value
    estimate is not coupled to how often a search chose to visit the move.
    Same determinizations are reused across actions (common random numbers).
    """
    rng = random.Random(seed)
    p = state.current_player()
    ev = HeuristicRolloutEvaluator(rng, eps=eps)
    worlds = [state.resample(p, rng) for _ in range(k)]
    out = {}
    for a in state.legal_actions():
        tot = 0.0
        for w in worlds:
            c = w.clone()
            c.apply_action(a)
            tot += ev.evaluate(c)[p]
        out[a] = tot / k
    return out


def make_agent(spec: str, game, seed: int = 0, **kw) -> Agent:
    """Build an agent from a spec string (see module docstring)."""
    if spec == "random":
        return RandomAgent(seed)
    if spec == "first":
        return FirstLegalAgent(seed)
    if spec == "greedy":
        return GreedyAgent(seed)
    if spec.startswith("ismcts:"):
        parts = spec.split(":")
        sims = int(parts[1])
        rollout = "heuristic" if len(parts) > 2 and parts[2] == "h" else "random"
        return ISMCTSAgent(game, sims, seed=seed, rollout=rollout, name=spec, **kw)
    if spec.startswith("llm"):
        from scbench.harness.llm_player import make_llm_agent
        return make_llm_agent(spec, game, seed=seed, **kw)
    raise ValueError(f"unknown agent spec {spec!r}")
