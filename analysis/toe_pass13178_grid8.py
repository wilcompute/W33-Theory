"""Pass 13178 A3: longer walks (see toe_pass13178_grid.py): is the sum over masses long enough, is the grid large enough?  usage: L t masses"""
import json, sys
from toe_pass13178_grid import job
if __name__ == "__main__": L, t, n = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); o = job((L, t, n)); print(o, flush=True); json.dump(o, open(f"../data/toe_pass13178_long_{L}_{t:g}_{n}.json", "w"))
