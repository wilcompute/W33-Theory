"""Pass 12763 add-on: minimal logical errors of the SM qutrit code as four-fermion operators WITH field/conjugate signs: a pattern value 1 = psi,
2 = psi-dagger; the logical power (weighted inner product with the logical row) gives the sign of nu^c.  Charges summed with these signs: are the
operators gauge-neutral (Y = Q = 0, T3L = 0, colour-neutral by SU(3) weight sum), and what are Delta B, Delta L?
usage: py -3 analysis/explore_pass12763_ops.py"""
import json, os, sys, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12763_round.py"), encoding="utf-8").read().split("# ---------------------------------------------------------------- (3)")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12763_round.py"), "__name__": "x"}
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
vecs, logical, wt, dist, c, Gm, W15, nuc, field = G["vecs"], G["logical"], G["wt"], G["dist"], G["c"], G["G"], G["W15"], G["nuc"], G["field"]
def charges(w):
    f = field(w); q1, q2, q3 = w[:3]
    col = np.array([q1 - q2, q1 + q2 - 2 * q3]) / 2.0  # SU(3) weight proxy from the colour signs
    return f, col
rows = []
for v in vecs[logical & (wt == dist)]:
    lp = int(((v * c) @ Gm[-1]) % 3)
    sign_nu = 1 if lp == 1 else -1
    tot = dict(Y=0.0, Q=0.0, T3L=0.0, B=0.0, L=0.0, BL=0.0); colw = np.zeros(2); names = []
    for i in np.nonzero(v)[0]:
        sg = 1 if v[i] == 1 else -1; f, col = charges(W15[i])
        for k in tot:
            tot[k] += sg * f[k if k != "BL" else "BL"]
        colw += sg * col; names.append(("" if sg == 1 else "~") + f["field"])
    f, col = charges(nuc)
    for k in tot:
        tot[k] += sign_nu * f[k if k != "BL" else "BL"]
    colw += sign_nu * col; names.append(("" if sign_nu == 1 else "~") + "nu^c")
    rows.append(dict(op=" ".join(sorted(names)), **{k: round(v_, 6) for k, v_ in tot.items()}, colour=colw.round(6).tolist()))
classes = {}
for r in rows:
    key = (r["op"], r["Y"], r["Q"], r["T3L"], r["B"], r["L"], tuple(r["colour"]))
    classes[key] = classes.get(key, 0) + 1
neutral = sum(1 for r in rows if abs(r["Y"]) < 1e-9 and abs(r["Q"]) < 1e-9)
out = dict(patterns=len(rows), gauge_neutral_patterns=neutral, classes=[dict(op=k[0], Y=k[1], Q=k[2], T3L=k[3], dB=k[4], dL=k[5], colour=list(k[6]), count=v) for k, v in classes.items()])
for k, v in classes.items():
    print(f"{k[0]:34s} x{v}: Y {k[1]:+.3f} Q {k[2]:+.3f} T3L {k[3]:+.3f} dB {k[4]:+.3f} dL {k[5]:+.3f} colour {list(k[6])}")
print(f"gauge-neutral (Y = Q = 0) patterns: {neutral}/{len(rows)}")
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12763_ops.json"), "w"), indent=1)
