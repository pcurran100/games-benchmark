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
    # batch 2 alternate, implemented 13 Dec 2026 (adds price discovery + simultaneous commitment)
    "notch_foil",
    # batch 3 (13-14 Dec 2026), judge rank order; see designs/judged/judge_report_batch3.md
    "firn_line",          # cand_47 network over hidden terrain
    "homing_season",      # cand_30 campaign with delayed return
    "saros_seals",        # cand_35 prediction staking
    "ferrymans_assay",    # cand_36 price discovery
    "monsoon_ropewalk",   # cand_27 player-authored hidden hazard queue
    "hock_thaw",          # cand_32 campaign, shared-capacity sabotage lanes
    "waggle_toll",        # cand_24 deduction race
    "ink_interdict",      # cand_45 drafting
    "tollwater_delta",    # cand_44 action programming
    "meridian_ledger",    # cand_39 hidden-income economy
    "monsoon_forwards",   # cand_41 contracts
    "slag_ledger",        # cand_21 engine building
    "brimful",            # cand_49 asymmetric roles
    "lanternwalk",        # cand_48 race with interference
    "shelfmark",          # cand_50 spatial packing
    # v0.2 batch 4, creativity track (31 Dec 2026); see designs/judged/judge_report_batch4.md
    "night_dial",         # cand4_25 multi-path tableau, dial-timed hidden logs
    "heartnote",          # cand4_28 layered set building, shared decaying claim ladders
    "crevasse_splay",     # cand4_26 hidden levees, deterministic flood cascade (judge's revision applied)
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


# Frozen benchmark game sets. Use `--games v0.1` or `games: [v0.1]` in a config.
# Tidepress is kept with a flag (skill depth 306 Elo < 400); see results/SUMMARY.md.
BENCHMARK_SETS = {
    "v0.1": ["turning_point", "mirror_locks", "lamplight_ledger", "gaffers_frontier", "silt_stargazers",
             "slag_ledger", "ferrymans_assay", "meridian_ledger", "monsoon_ropewalk", "saros_seals",
             "tidepress"],
}
