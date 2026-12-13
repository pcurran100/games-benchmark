"""Game registry. Importing this package registers every game with pyspiel.

To add a game: create scbench/games/<short_name>.py defining an SCGame
subclass, a rules file scbench/games/rules/<short_name>.md, and add the module
name to GAME_MODULES.
"""

import importlib

import pyspiel

GAME_MODULES = [
    "lamplight_ledger",
    "calving_season",
    "turning_point",
    "cinder_stacks",
    "index_fossil",
    "mirror_locks",
    "rumour_rose",
    # batch 2
    "switchyard_harvest",
    "gaffers_frontier",
    "fogbound_peal",
    "tidepress",
    "silt_stargazers",
]

GAMES = {}  # short_name -> game class


def _register():
    from scbench.games.base import SCGame
    for mod_name in GAME_MODULES:
        try:
            mod = importlib.import_module(f"scbench.games.{mod_name}")
        except ModuleNotFoundError as e:
            if e.name == f"scbench.games.{mod_name}":
                continue  # not implemented yet
            raise
        except Exception as e:  # a broken game must not take down every other game
            import sys
            print(f"WARNING: skipping game module {mod_name}: {type(e).__name__}: {e}", file=sys.stderr)
            continue
        for obj in vars(mod).values():
            if isinstance(obj, type) and issubclass(obj, SCGame) and obj is not SCGame and obj.SHORT_NAME:
                if obj.SHORT_NAME not in GAMES:
                    GAMES[obj.SHORT_NAME] = obj
                    try:
                        pyspiel.register_game(obj().get_type(), obj)
                    except Exception:
                        pass  # already registered (re-import)


_register()


def available_games():
    return sorted(GAMES)
