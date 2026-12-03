r"""Pass 12790 (5): matter parity P_M = (-1)^{3(B-L)}, exact once Delta_R (B-L = 2) condenses, applied to every code-allowed operator.
For each gauge-neutral code-allowed monomial (Pass 12779 enumeration, weights 2-6) with its required N power n_N (mod 3, realised by the
smallest non-negative power) compute B-L including N (B-L(N) = +1) and P_M.  Which code-allowed operators survive matter parity, in
particular the N-dressed RPV-type ones, the charged-scalar four-field ones, and anything coupling a P_M-odd dark-matter scalar?
usage: py -3 analysis/explore_pass12790_matterparity.py"""
import json, os, io, contextlib
import numpy as np
from fractions import Fraction as F
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
B = {"__file__": os.path.join(HERE, "explore_pass12777_baryon.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, "explore_pass12777_baryon.py"), encoding="utf-8").read().split("mons = []")[0], B)
q, B3, Lnum, charges, names = B["q"], B["B3"], B["Lnum"], B["charges"], B["names"]
qi = np.round(q * 6).astype(np.int64); QK, cc = charges(None)
BmL3 = np.array([int(b) - 3 * int(l) for b, l in zip(B3, Lnum)])        # 3(B-L) per site (integer)
stats = Counter(); examples = {}
for hi in range(3 ** 5):
    top = np.array([(hi // 3 ** (4 - j)) % 3 for j in range(5)]) - 1
    lo = np.indices([3] * 10).reshape(10, -1).T - 1
    V = np.hstack([np.tile(top, (lo.shape[0], 1)), lo]).astype(np.int64)
    V = V[~((V @ qi).any(1))]; V = V[~(((V @ QK.T) % 3).any(1))]
    for v in V:
        if not v.any(): continue
        w = int((v != 0).sum()); hol = bool((v >= 0).all()) or bool((v <= 0).all())
        nN = int((-(v @ cc)) % 3)
        # choose the N realisation: holomorphic ops use N^{nN} with the same chirality as the fields; conjugate-chirality ops use N^{-nN}
        sgn = 1 if (v >= 0).all() else -1
        for label, power in (("N^+", nN), ("N^-", -((3 - nN) % 3))):        # both mod-3 representatives: N^{nN} or N^{nN-3}
            BL3 = int(v @ BmL3) + 3 * power
            PM = 1 if (BL3 % 2 == 0) else -1
            dB = int(v @ B3) // 3
            key = (w, hol, label, PM)
            stats[key] += 1
            cont = " ".join(sorted(("~" if x < 0 else "") + names[i] for i, x in enumerate(v) if x))
            examples.setdefault(f"w{w} {'hol' if hol else 'mixed'} {label} P_M={PM}", set()).add(f"{cont} N^{power}")
rows = [dict(weight=k[0], holomorphic=k[1], N_realisation=k[2], P_M=k[3], count=n) for k, n in sorted(stats.items())]
for r in rows:
    if r["weight"] <= 4: print(r, flush=True)
ex = {k: sorted(v)[:4] for k, v in examples.items() if k.startswith(("w3", "w4"))}
for k, v in sorted(ex.items()): print(k, "->", v, flush=True)
json.dump(dict(rows=rows, examples=ex), open(os.path.join(ROOT, "data", "explore_pass12790_matterparity.json"), "w"), indent=1)
