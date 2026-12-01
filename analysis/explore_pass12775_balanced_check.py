r"""Pass 12775 extra: the other track's balanced SM-labelled code (fifth check r = c - a, a = (1,2,1) on sites 0,13,14) through the
Pass 12774 vertex-gauge statistics: distances, g_m/J range, deconfinement, holomorphic logicals and K/J classes.
usage: py -3 analysis/explore_pass12775_balanced_check.py"""
import json, os, sys, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12774_round.py"), encoding="utf-8").read().split("codes = []")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12774_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
W15, stats, nullspace_mod = G["W15"], G["stats"], G["nullspace_mod"]
W = np.array(W15); c = (-W[:, 4]) % 3
GX = (((1 - W[:, :4].T) // 2) * c) % 3
a = np.zeros(15, dtype=np.int64); a[[0, 13, 14]] = [1, 2, 1]
r = (c - a) % 3
SX = np.vstack([GX, r]) % 3
SZ = nullspace_mod(np.vstack([SX, c]) % 3, 3) % 3
with contextlib.redirect_stdout(io.StringIO()):
    st = stats(SX, SZ, "balanced r = c - a")
st0 = None
with contextlib.redirect_stdout(io.StringIO()):
    st0 = stats(GX, nullspace_mod(np.vstack([GX, c]) % 3, 3) % 3, "original SM")
out = dict(a_support=[0, 13, 14], a_coeffs=[1, 2, 1], r_weight=int((r != 0).sum()), balanced=st, original=st0)
print(json.dumps(out, indent=1, default=str))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12775_balanced_check.json"), "w"), indent=1, default=str)
