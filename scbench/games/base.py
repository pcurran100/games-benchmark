"""Shared machinery for benchmark games implemented as Python OpenSpiel games.

Design
------
* Every state keeps, for each player, an *observation log*: a list of
  human-readable tokens describing everything that player has observed so far
  (own private deals, own actions, public events, partial information about
  opponent actions).  ``information_state_string(p)`` is the concatenation of
  that log, so information states are perfect-recall by construction and are
  directly usable as LLM-readable history.
* Every history entry records which players *saw the action itself*
  (``visible``).  This drives a generic determinization sampler
  (``resample_from_infostate``): replay the history from the initial state,
  keep actions visible to the resampling player, resample everything else
  (chance outcomes according to their probabilities, opponent actions
  uniformly among legal ones), and reject/backtrack as soon as the replayed
  observation log of the player diverges from the real one.  Games can
  override ``_fast_resample`` with something cheaper.
* Subclasses implement a small set of underscore methods (see ``SCState``).

This works with OpenSpiel's Python IS-MCTS (``open_spiel.python.algorithms.
ismcts``), MCTS, CFR (Python implementations walk info-state strings) and the
exploitability tools (for small enough games).
"""

from __future__ import annotations

import random
from typing import Dict, List, Optional, Sequence, Tuple

import pyspiel


class ResampleError(RuntimeError):
    pass


def make_game_type(short_name: str, long_name: str) -> pyspiel.GameType:
    return pyspiel.GameType(
        short_name=short_name,
        long_name=long_name,
        dynamics=pyspiel.GameType.Dynamics.SEQUENTIAL,
        chance_mode=pyspiel.GameType.ChanceMode.EXPLICIT_STOCHASTIC,
        information=pyspiel.GameType.Information.IMPERFECT_INFORMATION,
        utility=pyspiel.GameType.Utility.ZERO_SUM,
        reward_model=pyspiel.GameType.RewardModel.TERMINAL,
        max_num_players=2,
        min_num_players=2,
        provides_information_state_string=True,
        provides_information_state_tensor=False,
        provides_observation_string=True,
        provides_observation_tensor=False,
        parameter_specification={},
    )


class SCGame(pyspiel.Game):
    """Base game. Subclasses set the class attributes below."""

    SHORT_NAME: str = ""
    LONG_NAME: str = ""
    NUM_DISTINCT_ACTIONS: int = 0
    MAX_CHANCE_OUTCOMES: int = 0
    MAX_GAME_LENGTH: int = 0
    STATE_CLS = None
    RULES: str = ""  # one-page rules text, shown to LLM players

    def __init__(self, params=None):
        info = pyspiel.GameInfo(
            num_distinct_actions=self.NUM_DISTINCT_ACTIONS,
            max_chance_outcomes=self.MAX_CHANCE_OUTCOMES,
            num_players=2,
            min_utility=-1.0,
            max_utility=1.0,
            utility_sum=0.0,
            max_game_length=self.MAX_GAME_LENGTH,
        )
        super().__init__(make_game_type(self.SHORT_NAME, self.LONG_NAME), info, params or {})

    def new_initial_state(self):
        return self.STATE_CLS(self)

    def make_py_observer(self, iig_obs_type=None, params=None):
        return StringObserver(iig_obs_type)


class StringObserver:
    """Minimal PyObserver providing strings only (no tensors yet)."""

    def __init__(self, iig_obs_type=None):
        self.iig_obs_type = iig_obs_type
        import numpy as np

        self.tensor = np.zeros(0, np.float32)
        self.dict = {}

    def set_from(self, state, player):
        pass

    def string_from(self, state, player):
        if self.iig_obs_type is not None and getattr(self.iig_obs_type, "perfect_recall", True):
            return state.information_state_string(player)
        return state.observation_string(player)


class SCState(pyspiel.State):
    """Base state.

    Subclasses must implement:
      _setup()                          initialise game-specific fields
      _cur_player() -> int              player id, pyspiel.PlayerId.CHANCE or TERMINAL
      _legal(player) -> list[int]       sorted legal actions for a decision node
      _chance() -> list[(a, p)]         chance outcomes at a chance node
      _visible(actor, action) -> (bool, bool)
                                        whether player 0 / 1 sees the action itself
      _do(actor, action)                apply; call self.emit(viewer, text) for every
                                        observation (use viewer=None for public)
      _returns() -> [float, float]      terminal returns in {-1, 0, 1}
      _action_str(player, action) -> str
      status_text(player) -> str        human-readable current situation for `player`
    Optional:
      heuristic(player) -> float        cheap evaluation used by heuristic baselines
      _fast_resample(player, rng)       faster determinization
    """

    # Memory aids (13-14 Dec 2026). status_text() must show only what is currently visible to the
    # player plus their own current private items. Facts that a player has to REMEMBER from the
    # history (peeks, surveys, things revealed then hidden, the opponent's past actions, counts
    # derived from history) are shown only when memory_aids is True. The default is False because
    # the benchmark measures memory: with aids on, compressing the history costs nothing. Turn
    # aids on (state.memory_aids = True, or the harness option) as an upper-bound control.
    memory_aids = False

    def __init__(self, game):
        super().__init__(game)
        self._obs: List[List[str]] = [[], []]
        self._obs_str: List[str] = ["", ""]
        self._hist: List[Tuple[int, int, Tuple[bool, bool]]] = []
        self._setup()

    # ---------------- fast cloning -----------------
    # pyspiel clones Python states with copy.deepcopy, which dominated IS-MCTS
    # runtime. We copy the instance dict structurally instead. Requirement for
    # subclasses: state attributes are immutables (int, str, None, tuples of
    # immutables, frozenset) or (nested) list/set/dict containers of those,
    # with homogeneous lists (all containers or all immutables).
    def clone(self):
        cls = self.__class__
        new = cls.__new__(cls)
        pyspiel.State.__init__(new, self.get_game())
        nd = new.__dict__
        for k, v in self.__dict__.items():
            nd[k] = _fast_copy(v)
        return new

    def __deepcopy__(self, memo):
        return self.clone()

    def history(self):
        return [a for _, a, _ in self._hist]

    def move_number(self):
        return len(self._hist)

    # ---------------- observation logging -----------------
    def emit(self, viewer: Optional[int], text: str):
        viewers = (0, 1) if viewer is None else (viewer,)
        for v in viewers:
            self._obs[v].append(text)
            self._obs_str[v] += text + "\n"

    def observation_log(self, player: int) -> List[str]:
        return list(self._obs[player])

    # ---------------- OpenSpiel API -----------------
    def current_player(self):
        return self._cur_player()

    def _legal_actions(self, player):
        return self._legal(player)

    def chance_outcomes(self):
        return self._chance()

    def _apply_action(self, action):
        actor = self._cur_player()
        vis = self._visible(actor, action)
        self._do(actor, action)
        self._hist.append((actor, action, vis))

    def _action_to_string(self, player, action):
        return self._action_str(player, action)

    def is_terminal(self):
        return self._cur_player() == pyspiel.PlayerId.TERMINAL

    def returns(self):
        if not self.is_terminal():
            return [0.0, 0.0]
        return self._returns()

    def information_state_string(self, player=None):
        if player is None:
            player = self.current_player()
        return f"P{player}\n" + self._obs_str[player]

    def observation_string(self, player=None):
        if player is None:
            player = self.current_player()
        return self.status_text(player)

    def __str__(self):
        return self.debug_string()

    def debug_string(self) -> str:
        return "\n".join(
            [f"history={[a for _, a, _ in self._hist]}", "P0 view:", self.status_text(0), "P1 view:", self.status_text(1)]
        )

    # ---------------- determinization -----------------
    def resample_from_infostate(self, player, sampler=None):
        if sampler is not None and not isinstance(sampler, random.Random):
            try:
                seed = int(sampler() * 2**31)
            except TypeError:
                seed = random.getrandbits(31)
            rng = random.Random(seed)
        else:
            rng = sampler or random.Random()
        return self.resample(player, rng)

    def resample(self, player: int, rng: random.Random):
        fast = self._fast_resample(player, rng)
        if fast is not None:
            return fast
        return self._replay_resample(player, rng)

    def _fast_resample(self, player: int, rng: random.Random):
        return None

    def history_actions(self) -> List[int]:
        return [a for _, a, _ in self._hist]

    def replay(self, actions: Sequence[int]):
        """Build a fresh state by applying `actions` from the initial state.

        Typical fast resampler: copy history_actions(), substitute the chance
        outcomes the resampling player never observed (e.g. relabel unseen
        tiles), then replay. Player actions are kept, so the result is
        consistent as long as the substitution only touches unobserved items.
        """
        st = self.get_game().new_initial_state()
        for a in actions:
            st.apply_action(a)
        return st

    def _replay_resample(self, player: int, rng: random.Random, max_nodes: int = 20000):
        """Depth-first replay with backtracking; see module docstring."""
        target = self._obs[player]
        hist = self._hist
        n = len(hist)
        root = self.get_game().new_initial_state()

        def candidates(st, k):
            actor, action, vis = hist[k]
            if actor != player and not vis[player]:
                if actor == pyspiel.PlayerId.CHANCE:
                    outs = st.chance_outcomes()
                    # weighted random order without replacement
                    keyed = [(rng.random() ** (1.0 / p) if p > 0 else 0.0, a) for a, p in outs]
                    keyed.sort(reverse=True)
                    return [a for _, a in keyed]
                acts = list(st.legal_actions())
                rng.shuffle(acts)
                return acts
            return [action]

        def consistent(st):
            o = st._obs[player]
            m = len(o)
            return m <= len(target) and o == target[:m]

        stack = [(root, 0, None)]
        nodes = 0
        while stack:
            st, k, cands = stack.pop()
            if k == n:
                if st._obs[player] == target:
                    return st
                continue
            if cands is None:
                cands = candidates(st, k)
            while cands:
                a = cands.pop()
                nodes += 1
                if nodes > max_nodes:
                    raise ResampleError(f"resample exceeded {max_nodes} nodes")
                child = st.clone()
                try:
                    child.apply_action(a)
                except Exception:  # illegal in this world
                    continue
                if consistent(child):
                    if cands:
                        stack.append((st, k, cands))
                    stack.append((child, k + 1, None))
                    break
        raise ResampleError("no consistent world found")

    # ---------------- defaults -----------------
    def heuristic(self, player: int) -> float:
        return 0.0

    def status_text(self, player: int) -> str:
        return self._obs_str[player]


_CONTAINERS = (list, set, dict)


def _fast_copy(v):
    t = type(v)
    if t is list:
        if v and type(v[0]) in _CONTAINERS:
            return [_fast_copy(x) for x in v]
        return v[:]
    if t is set:
        return set(v)
    if t is dict:
        return {k: (_fast_copy(x) if type(x) in _CONTAINERS else x) for k, x in v.items()}
    return v


def legal_action_names(state, player=None) -> Dict[int, str]:
    if player is None:
        player = state.current_player()
    return {a: state.action_to_string(player, a) for a in state.legal_actions()}
