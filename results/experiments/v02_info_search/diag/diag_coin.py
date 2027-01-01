"""Report-only diagnostic: Spurious Hands with the heuristic's coin value changed (both players)."""
import os, sys, json
coinv = float(sys.argv[1]); a, b, n, seed = sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
os.environ["LONGRUN_OUT"] = f"/mnt/c/Users/Patrick/.claude/jobs/bfccce2c/tmp/info-search/diag_coinv{coinv}"
import membench.games.spurious_hands as SH
SH.COINV = coinv
from membench import longrun
print(json.dumps(longrun.run_pair("spurious_hands_1", a, b, n, seed, processes=int(sys.argv[6]))))
