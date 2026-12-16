"""membench game registry: importing this package registers the long games with pyspiel."""

import pyspiel

from membench.games.glacier_march import LEVELS as _GM

GAMES = {g.SHORT_NAME: g for g in _GM.values()}

for _g in GAMES.values():
    try:
        pyspiel.register_game(_g().get_type(), _g)
    except Exception:
        pass  # already registered (re-import)
