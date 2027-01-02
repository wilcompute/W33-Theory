"""Pass 13208 F: (1) the price of the loop solution for the meeting of the forces.  two loop gap of 13206 with all partners at m, corrected at one loop for gluino, wino (one third of the gluino) and higgsino (mu) at other masses:
   d_i = b_i/(2 pi) ln(m'/m),   gap shift = d_3 + (4 d_1 - 9.6 d_2)/5.6   (b = 6.6, 1, -3 above m).
 (2) five separate line fields: H_u sits at two different line fields a, b, so the tree table of the up quarks is [[0, v], [v^T, 0]]: its sizes come in equal pairs, top = charm, for every length matrix that respects the five charges."""
import json
import numpy as np
import toe_pass13206_twoloop as W
def shift(r, mu):
    l = np.log; d1, d2, d3 = .4 * l(mu), 4 / 3 * l(r / 3) + 2 / 3 * l(mu), 2 * l(r); return float((d3 + (4 * d1 - 9.6 * d2) / 5.6) / 2 / np.pi)
def pairs(n, m, seed=0):
    r = np.random.default_rng(seed); c = lambda *s: r.normal(size=s) + 1j * r.normal(size=s); v = c(n, m); A, B = c(n, n), c(m, m); v = A @ v @ B.T; U = np.block([[np.zeros((n, n)), v], [v.T, np.zeros((m, m))]]); return np.linalg.svd(U, compute_uv=False)
if __name__ == "__main__":
    o = []
    for q in [x for x in json.load(open("../data/toe_pass13208_loops.json"))["rows"] if x["ok"]]:
        M, a, g = W.meet(q["m"], q["m"], q["tanb"]); s = shift(q["gluino"], q["mu"]); o.append(dict(m=q["m"], gluino=q["gluino"], mu=q["mu"], base=g, gap=g + s, percent=100 * abs(g + s) / a)); print({k: float("%.3g" % v) for k, v in o[-1].items()})
    print("up sizes, families 2 + 1:", pairs(2, 1)); json.dump(dict(rows=o, pairs=pairs(2, 1).tolist()), open("../data/toe_pass13208_price.json", "w"), indent=1)
