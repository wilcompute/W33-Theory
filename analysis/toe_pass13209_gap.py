"""Pass 13209 C: do the forces meet at the point that the computed loops want?   scalars m and tan b from toe_pass13209_predict.py, gluino r m, wino r m/3, higgsino mu = X m/r.  gap from 13206 (two loops, all partners at m) with the one loop shifts of toe_pass13208_price.py.
 then: kaon when the mixing is made smaller (share s of the breaking in shape and field moduli, the rest in the size modulus): loop needs X s^2 = fixed, kaon ~ s^2, so kaon ~ 1/X;  X = r mu/m <= 3.
 and: how far below the meeting scale must ONE incomplete pair of heavy partners be to close the gap?   doublet pair: shift + 9.6 - 2.4 over 5.6 per ln/(2 pi);  triplet pair: - (1 + 1.6/5.6)."""
import json
import numpy as np
import toe_pass13208_price as P
W = P.W
def row(o, r, X):
    mu = X / r; M, a, g = W.meet(o["m"], o["m"], o["tanb"]); s = P.shift(r, mu); gap = g + s; return dict(seed=o["seed"], n=o["n"], m=o["m"], tanb=o["tanb"], r=r, X=X, mu=mu, gluino_TeV=r * o["m"] / 1e3, base=g, gap=gap, percent=100 * gap / a, kaon_re=o["kaon"] * o["X"] / X, doublet_factor=float(np.exp(-gap * 2 * np.pi / (7.2 / 5.6))))
if __name__ == "__main__":
    out = []
    for o in json.load(open("../data/toe_pass13209_predict.json")):
        if o["worst"] > 2.6: continue
        c = [row(o, r, X) for r in (.1, .2, .3) for X in (max(o["X"], .3), 1., 3.) if X >= o["X"] * .99 and X / r <= 10.01]; b = min(c, key=lambda q: max(q["kaon_re"], 1) * (1 + abs(q["gap"]))); out += c; print({k: float("%.2g" % v) for k, v in b.items()})
    json.dump(out, open("../data/toe_pass13209_gap.json", "w"), indent=1); G = [q["percent"] for q in out]; print("all gaps percent: %.2f to %.2f" % (min(G), max(G)), "| kaon real limit respected in", sum(q["kaon_re"] < 1 for q in out), "of", len(out), "settings,", len({(q["seed"], q["n"]) for q in out if q["kaon_re"] < 1}), "runs")
