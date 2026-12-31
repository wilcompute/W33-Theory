"""Pass 13175 F: check of the parallel track's correction (interacting_slices_20261231): all 36 relative phases of the copies, how many meetings of three arrows from three copies, how many with three kinds?"""
import json
from itertools import product
import numpy as np
import toe_pass13173_matter as m
from toe_pass13174_meet import A, order, kind
rows = []
for a, b in product(range(6), repeat=2):
    D = np.abs(A[order[0]][:, None, None] + np.exp(1j * np.pi * a / 3) * A[order[1]][None, :, None] + np.exp(1j * np.pi * b / 3) * A[order[2]][None, None]).max(-1); h = np.argwhere(D < 1e-6); rows.append(dict(a=a, b=b, total=len(h), three_kinds=int(sum(len({kind[i] for i in t}) == 3 for t in h))))
from collections import Counter
print(Counter((r["total"], r["three_kinds"]) for r in rows)); json.dump(rows, open("../data/toe_pass13175_meet6.json", "w"), indent=1)
