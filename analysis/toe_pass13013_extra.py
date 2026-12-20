"""Pass 13013, part 4.  (a) v' needed by leptogenesis from nu_R2 (2506.20708: 4e12 to 1e13 GeV) against the top mass of Higgs Parity;  CP asymmetry limit at our v'.
 (b) action of the order-192 wall group on the three common octads of the parallel track (invariant_codes.py): which permutation group of three objects?  (c) delta_CP when charged leptons and neutrinos are both real."""
import io, contextlib, itertools, json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "research", "coherent_pencil_20261218"); sys.path.insert(0, os.path.join(ROOT, "analysis")); O = {}
src = open(os.path.join(ROOT, "analysis", "toe_pass12976_threshold.py"), encoding="utf-8").read().split("\nbase = predict(")[0]; G = {"__name__": "x", "__file__": os.path.join(ROOT, "analysis", "toe_pass12976_threshold.py")}
with contextlib.redirect_stdout(io.StringIO()): exec(src, G)
from scipy.optimize import brentq
def mt(v, a3, f=0.):
    g = lambda m: math.log(math.exp(G["vprime"](m, f, a3)) * (m - G["OFF3"]) / v); lo, hi = 170., 174.5
    ms = np.linspace(lo, hi, 60); ok = [m for m in ms if G["vprime"](m, f, a3)]; return brentq(g, ok[0], ok[-1])
for v in (9e10, 1e12, 4e12, 1e13):
    r = []
    for a3 in (.1171, .1180, .1189):
        try: r.append(mt(v, a3))
        except Exception as e: r.append(None)
    M2 = 1.06e-11 * (v / 174.)**2; eps = 3 * M2 * .0505e-9 / (16 * math.pi * 174.**2); O[f"{v:.0e}"] = dict(Mt=r, M_nuR2=M2, eps_max=eps); print(f"v' {v:.0e}: M_t for alpha_s .1171/.1180/.1189 {[round(x, 2) if x else None for x in r]}; nu_R2 {M2:.1e} GeV, largest asymmetry per decay {eps:.1e}")
inv = json.load(open(os.path.join(D, "invariant_codes.json"), encoding="utf-8-sig")); oc = json.load(open(os.path.join(D, "octa_action.json"), encoding="utf-8-sig")); gens = [tuple(i - 1 for i in g) for g in oc["generators"]]; blocks = [frozenset(frozenset(p) for p in b) for b in inv["common_anchors"]]
gp = {tuple(range(12))}; fr = list(gp)
while fr:
    nx = []
    for g in fr:
        for h in gens:
            k = tuple(h[i] for i in g)
            if k not in gp: gp.add(k); nx.append(k)
    fr = nx
im = {}
for g in gp:
    p = tuple(blocks.index(frozenset(frozenset(g[i] for i in q) for q in b)) if frozenset(frozenset(g[i] for i in q) for q in b) in blocks else -1 for b in blocks); im[p] = im.get(p, 0) + 1
O["octads"] = dict(order=len(gp), images={str(k): v for k, v in im.items()}); print("group of order", len(gp), "acts on the three common octads as", im)
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13013_extra.json"), "w"), indent=1)
