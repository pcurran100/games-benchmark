"""Forgetful determinization and the forgetful search player (``fmcts``).

Why
---
The memory-dependence test asks: how much does a strong search player lose if it forgets the game
history and keeps only the present? The full-memory reference is scbench's guided IS-MCTS
(``gmcts:N``), whose determinizations are consistent with the player's *whole* observation log.
The forgetful player ``fmcts:N:kK`` runs the *same* search; only the determinization differs:
sampled worlds must agree with

  * the player's current status text (what is visible now, plus own current holdings; memory aids
    off, see SCState.memory_aids),
  * the current legal moves, and
  * the last K entries of the observation log (rounded up to whole actions); K = 0 remembers
    nothing but the present, K = "all" remembers everything (control).

Everything older than the window is forgotten: chance outcomes the player saw, the opponent's moves
(visible or not) and, by default, the player's own moves (``forget_own``).

How (generic, works for every SCGame)
-------------------------------------
Rejection sampling from the prior is hopeless in long games (the current status is matched only at
the end), so the sampler is a Metropolis-Hastings chain over *histories*:

  state of the chain   a full action history h (same length and same actor sequence as the real
                       one) whose replay is consistent with the constraints above;
  target               pi(h) ~ prod(chance probabilities) * prod(1/|legal|) over player decisions
                       (the usual IS-MCTS assumption of a uniform model of unknown moves);
  proposals            (a) single site: redraw one forgotten / hidden site (chance outcome from
                       its distribution, a move uniformly from the legal moves, old value excluded);
                       (b) swap the outcomes of two forgotten / hidden chance sites (keeps deck
                       compositions);
                       after a change, later *mutable* sites that became illegal are repaired by a
                       fresh draw; fixed sites that become illegal, or an inconsistent end state,
                       reject the proposal.
  start                a full-memory determinization (the game's own fast sampler), followed by
                       a burn-in; then ``thin`` proposals between successive sampled worlds.

The repair step makes the MH correction approximate (it assumes the reverse move would repair the
same sites); the "kall" control (same chain, full log) measures any bias this introduces.

Search-tree keys: OpenSpiel IS-MCTS keys nodes by the information-state string, i.e. the full log,
which differs between forgetful worlds. For the searching player's own nodes, ``fmcts`` uses
(status text + observations made since the root) instead, which is what a forgetful player knows.
"""

from __future__ import annotations

import math
import random
import time
from typing import List, Optional

import numpy as np
import pyspiel
from open_spiel.python.algorithms import ismcts as os_ismcts

from scbench.agents import GuidedEvaluator, GuidedISMCTSAgent, _GuidedISMCTSBot, margin_scale

CHANCE = pyspiel.PlayerId.CHANCE


class ForgetfulSampler:
    """MCMC determinization for a player who remembers only the last ``k`` log entries.

    k: int >= 0, or None for full memory (the MCMC control).
    """

    def __init__(self, k: Optional[int], rng: random.Random, burn: float = 3.0, min_burn: int = 100,
                 max_burn: int = 1500, thin: int = 2, forget_own: bool = True, p_swap: float = 0.5,
                 burn_seconds: float = 2.0, start_tries: int = 40, policy_prior: bool = True):
        self.k = k
        self.policy_prior = policy_prior  # False: uniform over consistent histories (no 1/|legal| terms)
        self.start_tries = start_tries
        self.rng = rng
        self.burn = burn
        self.min_burn = min_burn
        self.max_burn = max_burn
        self.thin = thin
        self.forget_own = forget_own
        self.p_swap = p_swap
        self.burn_seconds = burn_seconds
        self.stats = {"moves": 0, "proposals": 0, "accepted": 0, "invalid": 0, "mh_reject": 0,
                      "fallback_moves": 0, "seconds": 0.0, "mutable_sites": 0, "sites": 0,
                      "forgotten_seen": 0, "truth_used": 0}
        self.fallback = None

    # ------------------------------------------------------------------ setup
    def begin(self, state, player: int):
        t0 = time.time()
        self.p = player
        hist = state._hist
        n = self.n = len(hist)
        self.actors = [h[0] for h in hist]
        self.target = state._obs[player]
        L = len(self.target)
        self.status = state.status_text(player)
        self.legal = list(state.legal_actions())
        self.root = state.get_game().new_initial_state()
        # observation counts of the real history (player's view) after each site
        st = self.root.clone()
        obs_after = []
        for _, a, _ in hist:
            st.apply_action(a)
            obs_after.append(len(st._obs[player]))
        if self.k is None:
            remembered = [True] * n
        else:
            cut = max(0, L - self.k)
            remembered = [oa > cut for oa in obs_after]
        self.k0 = next((j for j in range(n) if remembered[j]), n)
        self.base_t = obs_after[self.k0 - 1] if self.k0 > 0 else 0
        mut = []
        for j, (actor, _, vis) in enumerate(hist):
            if actor == player:
                m = self.forget_own and not remembered[j]
            else:
                m = not (remembered[j] and vis[player])
            mut.append(m)
        self.mut = mut
        self.mut_sites = [j for j in range(n) if mut[j]]
        self.mut_chance = [j for j in self.mut_sites if self.actors[j] == CHANCE]
        # sites the player had observed but has now forgotten (diagnostic)
        self.forgotten_seen = [j for j in self.mut_sites if hist[j][2][player] or self.actors[j] == player]
        self.stats["moves"] += 1
        self.stats["sites"] += n
        self.stats["mutable_sites"] += len(self.mut_sites)
        self.stats["forgotten_seen"] += len(self.forgotten_seen)
        # start: a full-memory determinization (consistent with the whole log, hence with the window)
        self.fallback = None
        self.state = state
        chain = None
        for _ in range(self.start_tries):
            w = self._full_memory_world(state, player)
            if w is None:
                continue
            acts = w.history_actions()
            if len(acts) != n:
                continue
            chain = self._replay(acts)
            if chain is not None:
                break
        if chain is None:  # should not happen; play on with full-memory worlds and count it
            self.fallback = state
            self.stats["fallback_moves"] += 1
            self.stats["seconds"] += time.time() - t0
            return
        self.acts, self.lp, self.world = chain[0], chain[1], chain[2]
        if self.mut_sites:
            nb = int(min(self.max_burn, max(self.min_burn, self.burn * len(self.mut_sites))))
            for i in range(nb):
                self.step()
                if (i & 15) == 0 and time.time() - t0 > self.burn_seconds:
                    break
        self.stats["seconds"] += time.time() - t0

    def _full_memory_world(self, state, player):
        """A full-memory determinization whose status text matches (some games' own samplers ignore
        information that leaks through status_text, e.g. Turning Point's opponent Gust counts)."""
        try:
            w = state.resample(player, self.rng)
        except Exception:
            try:
                w = state._replay_resample(player, self.rng)
            except Exception:
                return None
        if w.status_text(player) != self.status:
            return None
        return w

    # ------------------------------------------------------------------ replay
    def _replay(self, acts: List[int], k: Optional[int] = None):
        """Replay `acts`; if k is given, redraw site k (old value excluded).

        Returns (acts, lp, world, repaired, extra_log_alpha) or None if inconsistent.
        """
        rng = self.rng
        p = self.p
        n = self.n
        tgt = self.target
        k0, bt = self.k0, self.base_t
        room = len(tgt) - bt
        mut = self.mut
        actors = self.actors
        acts = list(acts)
        lp = [0.0] * n
        repaired = []
        extra = 0.0
        st = self.root.clone()
        bw = None
        last_m = 0
        for j in range(n):
            if j == k0:
                bw = len(st._obs[p])
            actor = st._cur_player()
            if actor != actors[j]:
                return None
            a = acts[j]
            if actor == CHANCE:
                outs = st._chance()
                if j == k:
                    others = [(o, q) for o, q in outs if o != a and q > 0]
                    if not others:
                        return None
                    p_old = next((q for o, q in outs if o == a), 0.0)
                    tot = sum(q for _, q in others)
                    r = rng.random() * tot
                    for o, q in others:
                        r -= q
                        if r <= 0:
                            break
                    a = o
                    acts[j] = a
                    extra = math.log(max(1e-12, 1.0 - p_old)) - math.log(max(1e-12, 1.0 - q))
                pa = 0.0
                for o, q in outs:
                    if o == a:
                        pa = q
                        break
                if pa <= 0.0:
                    if not mut[j]:
                        return None
                    os_, ps_ = zip(*outs)
                    a = rng.choices(os_, ps_)[0]
                    acts[j] = a
                    pa = dict(outs)[a]
                    repaired.append(j)
                lp[j] = math.log(pa)
            else:
                legal = st._legal(actor)
                if j == k:
                    others = [x for x in legal if x != a]
                    if not others:
                        return None
                    a = rng.choice(others)
                    acts[j] = a
                if a not in legal:
                    if not mut[j]:
                        return None
                    a = rng.choice(legal)
                    acts[j] = a
                    repaired.append(j)
                lp[j] = -math.log(len(legal)) if self.policy_prior else 0.0
            try:
                st.apply_action(a)
            except Exception:
                return None
            if bw is not None:
                o = st._obs[p]
                m = len(o) - bw
                if m > room:
                    return None
                for i in range(last_m, m):
                    if o[bw + i] != tgt[bt + i]:
                        return None
                last_m = m
        if st._cur_player() != p:
            return None
        if bw is not None and len(st._obs[p]) - bw != room:
            return None
        if st.status_text(p) != self.status:
            return None
        if list(st.legal_actions()) != self.legal:
            return None
        return acts, lp, st, repaired, extra

    # ------------------------------------------------------------------ MCMC
    def step(self):
        s = self.stats
        s["proposals"] += 1
        rng = self.rng
        if len(self.mut_chance) >= 2 and rng.random() < self.p_swap:
            j1, j2 = rng.sample(self.mut_chance, 2)
            if self.acts[j1] == self.acts[j2]:
                s["invalid"] += 1
                return
            new = list(self.acts)
            new[j1], new[j2] = new[j2], new[j1]
            res = self._replay(new)
            skip = set()
        else:
            k = rng.choice(self.mut_sites)
            res = self._replay(self.acts, k=k)
            skip = {k}
        if res is None:
            s["invalid"] += 1
            return
        acts, lp, world, repaired, extra = res
        skip.update(repaired)
        old = self.lp
        la = extra
        for j in range(self.n):
            if j not in skip:
                la += lp[j] - old[j]
        if la >= 0 or rng.random() < math.exp(la):
            self.acts, self.lp, self.world = acts, lp, world
            s["accepted"] += 1
        else:
            s["mh_reject"] += 1

    def sample(self):
        t0 = time.time()
        if self.fallback is not None:
            w = None
            for _ in range(self.start_tries):
                w = self._full_memory_world(self.fallback, self.p)
                if w is not None:
                    break
            if w is None:  # last resort: the true state (counted; should be ~never)
                w = self.fallback.clone()
                self.stats["truth_used"] += 1
        else:
            for _ in range(self.thin):
                if self.mut_sites:
                    self.step()
            w = self.world.clone()
        w._mb_root = [len(w._obs[0]), len(w._obs[1])]
        self.stats["seconds"] += time.time() - t0
        return w

    def agreement(self, true_actions) -> Optional[float]:
        """Share of forgotten-but-once-seen sites where the current world equals the truth."""
        if not self.forgotten_seen or self.fallback is not None:
            return None
        return sum(self.acts[j] == true_actions[j] for j in self.forgotten_seen) / len(self.forgotten_seen)


# ---------------------------------------------------------------------- search player
class _ForgetfulBot(_GuidedISMCTSBot):
    """Guided IS-MCTS whose own-node keys are (status text + observations since the root)."""

    me = None

    def get_state_key(self, state):
        p = state.current_player()
        if p == self.me:
            r = state.__dict__.get("_mb_root")
            if r is not None:
                return p, "F|" + state.status_text(p) + "\x00" + "\n".join(state._obs[p][r[p]:])
        return p, state.information_state_string()


class FMCTSAgent(GuidedISMCTSAgent):
    """``fmcts:<sims>:k<K>``: gmcts:<sims> with forgetful determinization (K int or 'all')."""

    def __init__(self, game, sims, k, seed=0, c=1.5, depth=20, tau=0.25, name=None, sampler_kw=None,
                 root_worlds=1, relative=False, belief=False):
        self.relative = relative
        self.sims = sims
        self.name = name or f"fmcts:{sims}:k{'all' if k is None else k}"
        self.rng = random.Random(seed)
        self.np_rng = np.random.RandomState(seed)
        gname = game.get_type().short_name
        ev = GuidedEvaluator(random.Random(seed + 1), margin_scale(gname), depth=depth, tau=tau, belief=belief)
        self.bot = _ForgetfulBot(
            game, ev, c, sims, random_state=self.np_rng,
            final_policy_type=os_ismcts.ISMCTSFinalPolicyType.MAX_VISIT_COUNT,
            child_selection_policy=os_ismcts.ChildSelectionPolicy.PUCT, root_worlds=root_worlds)
        self.sampler = ForgetfulSampler(k, random.Random(seed + 2), **(sampler_kw or {}))
        self.bot.set_resampler(lambda st, pl: self.sampler.sample())
        self._last = None

    def analyze(self, state):
        legal = state.legal_actions()
        if len(legal) == 1:
            return super().analyze(state)
        s = state.clone()
        p = s.current_player()
        s._mb_root = [len(s._obs[0]), len(s._obs[1])]
        self.bot.me = p
        self.sampler.begin(s, p)
        return super().analyze(s)

    @property
    def stats(self):
        return dict(self.sampler.stats)


class ExactSampler:
    """Forgetful determinization by the game's own exact sampler (``resample_forgetful``). Full memory
    (k = None) and any window k run the same code, so the comparison isolates forgetting. The generic
    MCMC chain starts from a full-memory world and replays the whole game per proposal: in games with
    hundreds of moves it would be slow and would not have time to forget."""

    def __init__(self, k, rng):
        self.k, self.rng = k, rng
        self.stats = {"moves": 0, "proposals": 0, "accepted": 0, "fallback_moves": 0, "seconds": 0.0,
                      "truth_used": 0}

    def begin(self, state, player):
        self.s, self.p = state, player
        self.stats["moves"] += 1

    def sample(self):
        t0 = time.time()
        w = self.s.resample_forgetful(self.p, self.rng, self.k)
        w._mb_root = [len(w._obs[0]), len(w._obs[1])]
        self.stats["seconds"] += time.time() - t0
        return w


class ExactFMCTSAgent(FMCTSAgent):
    def __init__(self, game, sims, k, seed=0, name=None, **opts):
        super().__init__(game, sims, k, seed=seed, name=name, **opts)
        self.sampler = ExactSampler(k, random.Random(seed + 2))


def parse_fmcts(spec: str):
    """'fmcts:<sims>:k<K|all>[:b<burn>][:n<thin>][:own<0|1>][:pol<0|1>][:d<depth>][:c<x>][:t<x>]'."""
    parts = spec.split(":")
    sims = int(parts[1])
    k = 0
    skw, opts = {}, {}
    for o in parts[2:]:
        if o.startswith("own"):
            skw["forget_own"] = bool(int(o[3:]))
        elif o.startswith("pol"):
            skw["policy_prior"] = bool(int(o[3:]))
        elif o.startswith("k"):
            k = None if o[1:] == "all" else int(o[1:])
        elif o.startswith("b"):
            skw["burn"] = float(o[1:])
        elif o.startswith("n"):
            skw["thin"] = int(o[1:])
        elif o.startswith("d"):
            opts["depth"] = int(o[1:]) if o[1:] != "inf" else None
        elif o.startswith("c"):
            opts["c"] = float(o[1:])
        elif o.startswith("t"):
            opts["tau"] = float(o[1:])
        elif o.startswith("w"):
            opts["root_worlds"] = int(o[1:])
        elif o == "rel":
            opts["relative"] = True
        else:
            raise ValueError(f"bad fmcts option {o!r} in {spec!r}")
    return sims, k, skw, opts
