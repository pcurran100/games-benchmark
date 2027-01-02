"""membench game registry: importing this package registers the long games with pyspiel.

GAMES: Glacier March levels (first step, up to 13.8k tokens).
LONG_GAMES: the v0.2 long games (32k / 64k / 128k tokens of history at loads 1 / 2 / 3; the batch-4
memory games also have a short load 0 for cheap screening).
"""

import importlib
import warnings

import pyspiel

from membench.games.firn_long import LEVELS as _FL
from membench.games.glacier_march import LEVELS as _GM
from membench.games.waggle_long import LEVELS as _WL

GAMES = {g.SHORT_NAME: g for g in _GM.values()}
LONG_GAMES = {g.SHORT_NAME: g for g in list(_FL.values()) + list(_WL.values())}

# Batch-4 memory games (branches v02-memgames-a and v02-memgames-b), one module each with
# LEVELS = {0: .., 1: .., 2: .., 3: ..}.
NEW_MODULES = ("spurious_hands", "seedline", "turncoat_annals", "weighbridge_night")
BATCH4_MODULES = ("harbour_cant", "canker_comb", "bonded_relay", "hearsay_hustings")
# Batch-5 memory games (branch v02-batch5-impl-a).
BATCH5_MODULES = ("ransom_assize", "scionwood_fair", "crossways_almanac")
NEW_GAMES = {}
BATCH4_FAILED = {}
for _m in NEW_MODULES + BATCH4_MODULES + BATCH5_MODULES:
    try:
        _mod = importlib.import_module(f"membench.games.{_m}")
    except ModuleNotFoundError as _e:
        if _e.name != f"membench.games.{_m}":
            raise
        continue
    except Exception as _e:  # a broken module must not break the other games; tests check BATCH4_FAILED
        BATCH4_FAILED[_m] = repr(_e)
        warnings.warn(f"membench.games.{_m} failed to import: {_e!r}")
        continue
    for _g in _mod.LEVELS.values():
        NEW_GAMES[_g.SHORT_NAME] = _g
LONG_GAMES.update(NEW_GAMES)

for _g in list(GAMES.values()) + list(LONG_GAMES.values()):
    try:
        pyspiel.register_game(_g().get_type(), _g)
    except Exception:
        pass  # already registered (re-import)
