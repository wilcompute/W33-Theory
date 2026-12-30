"""Pass 13154c2: a count without exceptions?  For the lists of friends.py law: number of wrong-sign waves plus number of wrong-sign members of the inner block (clock times and slants of the layer).
By Haynsworth's rule the sum is the count of the whole layer, so a pole of the wave inertia cannot change it.     usage: count.py N FIRST LAST"""
import json
import sys

import numpy as np
from toe_pass13153_inertia import inertia
from toe_pass13154_ball import case

if __name__ == "__main__":
    N, rows = int(sys.argv[1]), []
    for seed in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
        try:
            Y, T, S, q, d, e = case(N, seed)
            a, b = inertia(Y, T), inertia(Y, S)
        except (UnboundLocalError, np.linalg.LinAlgError):
            continue
        if a["wrong_sign"]:
            continue
        rows.append([seed, a["wrong_sign"], b["wrong_sign"], b["inner"][0] - a["inner"][0], b["inner"][1] - a["inner"][1]])
        print(rows[-1], flush=True)
    json.dump(rows, open(f"../data/toe_pass13154_count_{N}_{sys.argv[2]}.json", "w"))
