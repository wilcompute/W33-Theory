r"""Pass 12779 (5): baryon-triality phenomenology of the SM code.  For every code-allowed gauge-neutral operator (Pass 12778 enumeration) record
its weight, chirality (holomorphic = no conjugated field), Delta L_15, the N power n_N = -sum c_i v_i (mod 3) fixed by the logical charge, and
the field-type content.  Questions: which superpotential-type (holomorphic) operators are allowed at lowest weight, do LLe^c and LQd^c appear
only dressed by N, is QQQL (dimension-5 proton decay, Delta B = 1) excluded, and which Delta L = 2 (Majorana-type) structures survive.
usage: py -3 analysis/explore_pass12779_rpv.py"""
import json, os, io, contextlib
import numpy as np
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12777_baryon.py"), encoding="utf-8").read().split("mons = []")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12777_baryon.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
q, B3, Lnum, charges, names = G["q"], G["B3"], G["Lnum"], G["charges"], G["names"]
qi = np.round(q * 6).astype(np.int64); QK, cc = charges(None)
types = ["Q", "u^c", "d^c", "L", "e^c"]
rows = []
for hi in range(3 ** 5):
    top = np.array([(hi // 3 ** (4 - j)) % 3 for j in range(5)]) - 1
    lo = np.indices([3] * 10).reshape(10, -1).T - 1
    V = np.hstack([np.tile(top, (lo.shape[0], 1)), lo]).astype(np.int64)
    V = V[~((V @ qi).any(1))]; V = V[~(((V @ QK.T) % 3).any(1))]
    for v in V:
        if not v.any():
            continue
        nN = int((-(v @ cc)) % 3); hol = bool((v >= 0).all()) or bool((v <= 0).all())
        cont = Counter(("~" if x < 0 else "") + names[i] for i, x in enumerate(v) if x)
        key = " ".join(f"{t}{'^'+str(n) if n > 1 else ''}" for t, n in sorted(cont.items()))
        rows.append(dict(w=int((v != 0).sum()), hol=hol, dB=int(v @ B3) // 3, dL15=int(v @ Lnum), nN=nN, content=key))
out = {}
by = defaultdict(Counter)
for r in rows:
    by[(r["w"], r["hol"])][(r["content"], r["dL15"], r["nN"])] += 1
for w in range(2, 7):
    for hol in (True, False):
        items = by[(w, hol)]
        if not items:
            continue
        lab = f"weight {w} {'holomorphic' if hol else 'mixed'}"
        out[lab] = [dict(content=k[0], dL15=k[1], nN=k[2], count=n) for k, n in items.most_common()]
        print(f"{lab}: {sum(items.values())} ops; types: " + "; ".join(f"{k[0]} (dL15={k[1]}, N^{k[2]}) x{n}" for k, n in items.most_common(8)), flush=True)
hol3 = [r for r in rows if r["w"] == 3 and r["hol"]]
out["all_weight3_holomorphic_need_N"] = all(r["nN"] != 0 for r in hol3)
out["QQQL_allowed"] = any(sorted(r["content"].split()) == ["L", "Q^3"] or r["content"] in ("L Q^3",) for r in rows)
print("every weight-3 holomorphic allowed operator carries N:", out["all_weight3_holomorphic_need_N"], flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12779_rpv.json"), "w"), indent=1)
