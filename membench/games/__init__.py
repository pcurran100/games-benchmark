"""membench game registry: importing this package registers the long games with pyspiel.

GAMES: Glacier March levels (first step, up to 13.8k tokens).
LONG_GAMES: the v0.2 long games (32k / 64k / 128k tokens of history at loads 1 / 2 / 3).
"""

import pyspiel

from membench.games.firn_long import LEVELS as _FL
from membench.games.glacier_march import LEVELS as _GM
from membench.games.waggle_long import LEVELS as _WL

GAMES = {g.SHORT_NAME: g for g in _GM.values()}
LONG_GAMES = {g.SHORT_NAME: g for g in list(_FL.values()) + list(_WL.values())}

for _g in list(GAMES.values()) + list(LONG_GAMES.values()):
    try:
        pyspiel.register_game(_g().get_type(), _g)
    except Exception:
        pass  # already registered (re-import)
