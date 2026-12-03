r"""Pass 12782: two structural checks behind the TOE breakthroughs map.
(A) The code's emergent charge lifts to the integer U(1) charge X = T3_L + T3_R (2X = +-1 on every site; X = Q_em - (B-L)/2).  A photon
from a spin-1 (qutrit) U(1) quantum link would couple to X.  Exact anomaly sums of U(1)_X with one SM generation (left-handed basis
Q, u^c, d^c, L, e^c, and optionally nu^c): X^3, X-grav^2, SU(3)^2 X, X^2 Y, X Y^2.  Which vanish, and is nu^c required?
(B) Colour filtering lemma: a colour holonomy cancels each coloured operator's orientations exactly iff the order-3 Cartan element has
trace zero on the relevant representations.  For SU(N), enumerate order-3 elements g = diag(omega^{k_i}) with det g = 1 and test
tr_fund(g) = 0 and tr_{Lambda^2}(g) = 0 (Q and QQ-type partners).  Claim: possible iff 3 | N.
usage: py -3 analysis/explore_pass12782_breakthroughs.py"""
import json, os, itertools
from fractions import Fraction as F
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
# (A) one generation, left-handed Weyl multiplets: (name, colour dim, list of (T3L, T3R, Y) components)
gen = [("Q", 3, [(F(1, 2), F(0), F(1, 6)), (F(-1, 2), F(0), F(1, 6))]),
       ("u^c", 3, [(F(0), F(-1, 2), F(-2, 3))]),
       ("d^c", 3, [(F(0), F(1, 2), F(1, 3))]),
       ("L", 1, [(F(1, 2), F(0), F(-1, 2)), (F(-1, 2), F(0), F(-1, 2))]),
       ("e^c", 1, [(F(0), F(1, 2), F(1))]),
       ("nu^c", 1, [(F(0), F(-1, 2), F(0))])]
def sums(include_nuc):
    s = dict(X3=F(0), Xgrav=F(0), SU3sqX=F(0), X2Y=F(0), XY2=F(0))
    for name, nc, comps in gen:
        if name == "nu^c" and not include_nuc: continue
        for (t3l, t3r, y) in comps:
            X = t3l + t3r
            s["X3"] += nc * X ** 3; s["Xgrav"] += nc * X; s["X2Y"] += nc * X * X * y; s["XY2"] += nc * X * y * y
            if nc == 3: s["SU3sqX"] += F(1, 2) * X
    return {k: str(v) for k, v in s.items()}
A = dict(with_nuc=sums(True), without_nuc=sums(False))
twoX = sorted({int(2 * (t3l + t3r)) for name, nc, comps in gen for (t3l, t3r, y) in comps if name != "nu^c"})
A["two_X_values_on_code_sites"] = twoX
print("(A) U(1)_X anomaly sums with nu^c:", A["with_nuc"], flush=True)
print("    without nu^c:", A["without_nuc"], "| 2X values on the 15 code sites:", twoX, flush=True)
# (B) colour filtering lemma
w = np.exp(2j * np.pi / 3); Bres = {}
for N in range(2, 10):
    ok = []
    for ks in itertools.combinations_with_replacement(range(3), N):
        if sum(ks) % 3: continue                                        # det = 1
        ev = w ** np.array(ks); trf = ev.sum()
        tr2 = (trf ** 2 - (ev ** 2).sum()) / 2                           # trace on Lambda^2
        if abs(trf) < 1e-9 and abs(tr2) < 1e-9: ok.append(ks)
    Bres[N] = dict(filtering_possible=bool(ok), example=list(ok[0]) if ok else None)
    print(f"(B) SU({N}): order-3 colour holonomy cancelling fundamental and Lambda^2 orientations: {bool(ok)}" + (f"  e.g. exponents {ok[0]}" if ok else ""), flush=True)
json.dump(dict(U1_X_anomalies=A, colour_filtering=Bres), open(os.path.join(ROOT, "data", "explore_pass12782_breakthroughs.json"), "w"), indent=1)
