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
    cheat:<sims>:h    same search, but it sees the true hidden information
                      (no determinization). Only used by filter (e), which asks
                      whether hidden information matters in a game.
    gmcts:<sims>      guided IS-MCTS (14 Dec 2026, the reference search agent):
                      PUCT selection with priors from a softmax over one-ply
                      heuristic values (no forced visit of every child), and
                      leaf values on the score-margin scale instead of win/loss
                      (see GuidedEvaluator). Rollouts stop after 20 decisions and
                      are scored with the heuristic (gmcts:<sims>:d<k> to change;
                      d0 = heuristic only). Also :c<x> (PUCT constant, 1.5) and
                      :t<x> (prior temperature in margin units, 0.25).
    gcheat:<sims>     gmcts that sees the true hidden information (filter e).
    gmcts:<sims>:b    belief leaves (v0.2, info-search): at each leaf every player gets a world drawn
                      from that player's own information there; the expansion prior and that player's
                      rollout moves are chosen in it, outcomes come from the search's world. Without
                      it, rollouts and priors read the sampled world's hidden facts (clairvoyant), so
                      deferring a decision past an information move looks free and future play
                      looks perfect. See GuidedEvaluator.belief.
"""

from __future__ import annotations

import math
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
                 name: Optional[str] = None, cheat: bool = False):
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
        if cheat:  # perfect information: every "sampled" world is the true state
            self.bot.set_resampler(lambda st, pl: st.clone())
        else:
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


# ---------------- guided IS-MCTS (reference search agent since 14 Dec 2026) ----------------
# Why: plain OpenSpiel IS-MCTS (a) expands every child once in random order, so with factored
# decisions (pick a target, then a type) the second step is averaged almost uniformly and good
# lines look no better than bad ones; (b) backs up only win/loss, so in long games, once one
# side leads, every move looks equal and the search plays almost at random. In 6 of 9 batch-3
# games a one-ply greedy player kept pace with ismcts:200:h. Guided IS-MCTS fixes both.

_MARGIN_SCALES = None


def margin_scale(game_name: str) -> float:
    """Typical final score margin (points) from configs/default.yaml -> novelty.margin_scale."""
    global _MARGIN_SCALES
    if _MARGIN_SCALES is None:
        import yaml
        from pathlib import Path
        cfg = Path(__file__).resolve().parent.parent / "configs" / "default.yaml"
        try:
            _MARGIN_SCALES = (yaml.safe_load(cfg.read_text()) or {}).get("novelty", {}).get("margin_scale", {}) or {}
        except FileNotFoundError:
            _MARGIN_SCALES = {}
    return float(_MARGIN_SCALES.get(game_name, 5.0))


class GuidedEvaluator(HeuristicRolloutEvaluator):
    """Leaf value = 0.5 * result + 0.5 * clip(margin / S, -1, 1), from each player's view,
    after an epsilon-greedy heuristic rollout (optionally truncated after `depth` decisions,
    then scored by the heuristic alone). Prior = softmax of one-ply heuristic values with
    temperature tau * S, mixed with 25% uniform."""

    def __init__(self, rng, scale, eps=0.15, max_candidates=6, depth=None, tau=0.25, mix=0.25, belief=False):
        super().__init__(rng, eps=eps, max_candidates=max_candidates)
        self.S = scale
        self.depth = depth
        self.tau = tau
        self.mix = mix
        self.base = 0.0      # score margin (Player 0) at the root; see GuidedISMCTSAgent(relative=True)
        # belief leaves (gmcts:...:b). Inside a sampled world W the hidden facts are fixed, so a rollout
        # policy or prior that looks one ply ahead *in W* plays as if it knew them: a decision put off
        # behind an enquiry is then taken with perfect knowledge (information looks free or better),
        # and every future decision of both players looks perfect (values of the current move are
        # flattened). With belief=True each player q gets, at every leaf, a world B_q drawn from q's own
        # information at that leaf (which includes answers obtained inside the tree); q's moves in the
        # rollout, and the prior of a node where q moves, are chosen by the same one-ply rule in B_q.
        # Actions and chance outcomes of W are replayed in B_q, so B_q follows the public course of the
        # game; B_q does not learn W's answers obtained during the rollout (rollout information has no
        # value, tree information does). A chance outcome of W that is impossible in B_q is replaced by
        # B_q's own draw; if B_q then cannot follow W (a player action illegal in B_q, or different
        # legal moves when q is to move) q falls back to choosing in W for the rest of that rollout.
        # All of this is counted in bstats. Known residual: a hidden chance outcome drawn *during* the
        # rollout that is also possible in B_q is copied into B_q (the evaluator cannot tell hidden
        # outcomes from public ones), so rollouts still see such draws; information that exists at
        # the leaf is handled exactly as the game's own sampler handles it.
        self.belief = belief
        self.belief_draw = None   # optional callable (state, player) -> world, e.g. a memory condition
        self._leaf = None
        self.bstats = {"leaves": 0, "draw_fail": 0, "desync": 0, "chance_redraw": 0, "belief_moves": 0,
                       "world_moves": 0}

    def value(self, s):
        """Margin-aware value vector [v0, v1] of a (terminal or truncated) state."""
        m = (s.heuristic(0) - self.base) / self.S
        m = -1.0 if m < -1 else (1.0 if m > 1 else m)
        if s.is_terminal():
            r = s.returns()[0]
            v0 = 0.5 * r + 0.5 * m
        else:
            v0 = m
        return np.array([v0, -v0])

    def evaluate(self, state):
        if self.belief:
            return self._belief_evaluate(state)
        s = state.clone()
        k = 0
        while not s.is_terminal():
            if s.is_chance_node():
                o, pr = zip(*s.chance_outcomes())
                s.apply_action(self.rng.choices(o, pr)[0])
                continue
            if self.depth is not None and k >= self.depth:
                break
            s.apply_action(self._pick(s))
            k += 1
        return self.value(s)

    def prior(self, state):
        if state.is_chance_node():
            return state.chance_outcomes()
        if self.belief:
            b = self._beliefs(state)[state.current_player()]
            if b is not None and b.legal_actions() == state.legal_actions():
                return self.prior_over([b])
        return self.prior_over([state])

    # ---- belief leaves
    @staticmethod
    def _light(s):
        nc = getattr(s, "nolog_clone", None)
        return nc() if nc is not None and not getattr(s, "_nolog", False) else s.clone()

    def _draw(self, s, q):
        try:
            if self.belief_draw is not None:
                w = self.belief_draw(s, q)
            else:
                f = getattr(s, "_fast_resample", None)
                w = f(q, self.rng) if f is not None else None
                if w is None and not hasattr(s, "nolog_clone"):   # short scbench games: generic sampler
                    w = s.resample(q, self.rng)
        except Exception:
            w = None
        if w is None:
            self.bstats["draw_fail"] += 1
            return None
        return self._light(w)

    def _beliefs(self, state):
        """[B_0, B_1] for this leaf (drawn once per leaf; prior and rollout share them)."""
        if self._leaf is not None and self._leaf[0] is state:
            return self._leaf[1]
        self.bstats["leaves"] += 1
        bs = [self._draw(state, q) for q in (0, 1)]
        self._leaf = (state, bs)
        return bs

    def _follow(self, b, a):
        """Replay W's action a in belief world b; None if b cannot follow. A chance outcome that is
        impossible in b (e.g. a card that b's hidden deck does not hold) is replaced by b's own draw."""
        if b is None:
            return None
        if b.is_terminal():
            self.bstats["desync"] += 1
            return None
        if b.is_chance_node():
            outs = b.chance_outcomes()
            if not any(o == a for o, _ in outs):
                o, pr = zip(*outs)
                a = self.rng.choices(o, pr)[0]
                self.bstats["chance_redraw"] += 1
        elif a not in b.legal_actions():
            self.bstats["desync"] += 1
            return None
        b.apply_action(a)
        return b

    def _belief_evaluate(self, state):
        bs = list(self._beliefs(state))
        self._leaf = None
        s = self._light(state)
        k = 0
        while not s.is_terminal():
            if s.is_chance_node():
                o, pr = zip(*s.chance_outcomes())
                a = self.rng.choices(o, pr)[0]
            else:
                if self.depth is not None and k >= self.depth:
                    break
                p = s.current_player()
                b = bs[p]
                if b is not None and not b.is_chance_node() and b.current_player() == p:
                    legal = s.legal_actions()
                    if b.legal_actions() == legal:
                        a = self._pick(b)
                        self.bstats["belief_moves"] += 1
                    else:
                        self.bstats["desync"] += 1
                        bs[p] = None
                        a = self._pick(s)
                        self.bstats["world_moves"] += 1
                else:
                    if b is not None:
                        self.bstats["desync"] += 1
                        bs[p] = None
                    a = self._pick(s)
                    self.bstats["world_moves"] += 1
                k += 1
            s.apply_action(a)
            bs = [self._follow(b, a) for b in bs]
        return self.value(s)

    def prior_over(self, worlds):
        """Prior from one-ply values averaged over several worlds with the same legal moves."""
        legal = worlds[0].legal_actions()
        if len(legal) == 1:
            return [(legal[0], 1.0)]
        per_world = [self._one_ply(w, legal) for w in worlds]
        vals = [sum(v) / len(v) for v in zip(*per_world)]
        t = max(self.tau, 1e-6)
        mx = max(vals)
        w = [math.exp((v - mx) / t) for v in vals]
        z = sum(w)
        u = 1.0 / len(legal)
        return [(a, (1 - self.mix) * wi / z + self.mix * u) for a, wi in zip(legal, w)]

    def _one_ply(self, state, legal):
        p = state.current_player()
        vals = []
        for a in legal:
            c = state.clone()
            c.apply_action(a)
            while c.is_chance_node():
                o, pr = zip(*c.chance_outcomes())
                c.apply_action(self.rng.choices(o, pr)[0])
            vals.append(self.value(c)[p] if c.is_terminal() else (c.heuristic(p) - (self.base if p == 0 else -self.base)) / self.S)
        return vals


class _GuidedISMCTSBot(_StatsISMCTSBot):
    """PUCT IS-MCTS: all children are created with their prior when a node is first
    expanded; unvisited children use a first-play value (parent mean - fpu)."""

    def __init__(self, *a, fpu=0.1, root_worlds=1, **kw):
        super().__init__(*a, **kw)
        self._fpu = fpu
        # The root is expanded by the first simulation, so with root_worlds = 1 the priors of all root
        # moves rest on ONE guess of the hidden information. More worlds remove that noise (v0.2).
        self._root_worlds = root_worlds

    def _pick_child(self, node, legal_actions):
        tot = max(1, node.total_visits)
        vis = sum(node.child_info[a].visits for a in legal_actions)
        ret = sum(node.child_info[a].return_sum for a in legal_actions)
        fpu = (ret / vis if vis else 0.0) - self._fpu
        best, best_v = [], -1e18
        sq = math.sqrt(tot)
        for a in legal_actions:
            ch = node.child_info[a]
            q = ch.return_sum / ch.visits if ch.visits else fpu
            v = q + self._uct_c * ch.prior * sq / (1 + ch.visits)
            if v > best_v + 1e-12:
                best, best_v = [a], v
            elif abs(v - best_v) <= 1e-12:
                best.append(a)
        return best[self._random_state.randint(len(best))]

    def run_simulation(self, state):
        if state.is_terminal():
            return self._evaluator.value(state)
        if state.is_chance_node():
            action_list, prob_list = zip(*state.chance_outcomes())
            state.apply_action(self._random_state.choice(action_list, p=prob_list))
            return self.run_simulation(state)
        legal = state.legal_actions()
        cur = state.current_player()
        node = self.lookup_or_create_node(state)
        if node.total_visits == os_ismcts.UNEXPANDED_VISIT_COUNT:
            node.total_visits = 0
            if node is self._root_node and self._root_worlds > 1:
                prior = self._evaluator.prior_over(
                    [state] + [self.resample_from_infostate(state) for _ in range(self._root_worlds - 1)])
            else:
                prior = self._evaluator.prior(state)
            for action, prob in prior:
                node.prior_map[action] = prob
            for a in legal:
                node.child_info[a] = os_ismcts.ChildInfo(0.0, 0.0, node.prior_map.get(a, 1.0 / len(legal)))
            return self._evaluator.evaluate(state)
        for a in legal:  # an action set can differ across worlds only if a game is buggy; be safe
            if a not in node.child_info:
                node.child_info[a] = os_ismcts.ChildInfo(0.0, 0.0, 1.0 / len(legal))
        a = self._pick_child(node, legal)
        node.total_visits += 1
        node.child_info[a].visits += 1
        state.apply_action(a)
        returns = self.run_simulation(state)
        node.child_info[a].return_sum += returns[cur]
        return returns


class GuidedISMCTSAgent(ISMCTSAgent):
    def __init__(self, game, sims, seed=0, c=1.5, depth=20, tau=0.25, cheat=False, name=None,
                 root_worlds=1, scale=None, relative=False, belief=False):
        """relative: value = change of the margin since the root, not the absolute margin. In long games
        the accumulated lead otherwise saturates the [-1, 1] value range and hides the current move.
        scale: overrides the game's margin scale (points)."""
        self.relative = relative
        self.sims = sims
        self.name = name or f"gmcts:{sims}"
        self.rng = random.Random(seed)
        self.np_rng = np.random.RandomState(seed)
        gname = game.get_type().short_name
        ev = GuidedEvaluator(random.Random(seed + 1), scale or margin_scale(gname), depth=depth, tau=tau,
                             belief=belief)
        self.bot = _GuidedISMCTSBot(
            game, ev, c, sims, random_state=self.np_rng,
            final_policy_type=os_ismcts.ISMCTSFinalPolicyType.MAX_VISIT_COUNT,
            child_selection_policy=os_ismcts.ChildSelectionPolicy.PUCT, root_worlds=root_worlds)
        if cheat:
            self.bot.set_resampler(lambda st, pl: st.clone())
        else:
            self.bot.set_resampler(lambda st, pl: st.resample(pl, self.rng))
        self._last = None

    def analyze(self, state):
        if self.relative and len(state.legal_actions()) > 1:
            ws = [self.bot.resample_from_infostate(state) for _ in range(8)]
            self.bot._evaluator.base = sum(w.heuristic(0) for w in ws) / len(ws)
        return super().analyze(state)


def make_agent(spec: str, game, seed: int = 0, **kw) -> Agent:
    """Build an agent from a spec string (see module docstring)."""
    if spec == "random":
        return RandomAgent(seed)
    if spec == "first":
        return FirstLegalAgent(seed)
    if spec == "greedy":
        return GreedyAgent(seed)
    if spec.startswith("ismcts:") or spec.startswith("cheat:"):
        parts = spec.split(":")
        sims = int(parts[1])
        rollout = "heuristic" if len(parts) > 2 and parts[2] == "h" else "random"
        return ISMCTSAgent(game, sims, seed=seed, rollout=rollout, name=spec,
                           cheat=parts[0] == "cheat", **kw)
    if spec.startswith("gmcts:") or spec.startswith("gcheat:"):
        parts = spec.split(":")
        opts = {}
        for o in parts[2:]:
            if o.startswith("d"):
                opts["depth"] = int(o[1:]) if o[1:] != "inf" else None
            elif o.startswith("c"):
                opts["c"] = float(o[1:])
            elif o.startswith("t"):
                opts["tau"] = float(o[1:])
            elif o.startswith("w"):
                opts["root_worlds"] = int(o[1:])
            elif o.startswith("s"):
                opts["scale"] = float(o[1:])
            elif o == "rel":
                opts["relative"] = True
            elif o == "b":
                opts["belief"] = True
            else:
                raise ValueError(f"unknown gmcts option {o!r} in {spec!r}")
        return GuidedISMCTSAgent(game, int(parts[1]), seed=seed, cheat=parts[0] == "gcheat", name=spec, **opts, **kw)
    if spec.startswith("llm"):
        from scbench.harness.llm_player import make_llm_agent
        return make_llm_agent(spec, game, seed=seed, **kw)
    raise ValueError(f"unknown agent spec {spec!r}")
