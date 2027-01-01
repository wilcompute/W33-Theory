"""Pass 13185 A: does the quark nine win without an extra assumption?  spinless 27 (phi) on the circle and height X at the point.  E6 exchange between two different carriers in the same point: g2 * (|<phi,X>|^2/2 - |J|^2/2 + const) (13181), cubic cost l2 |J|^2.
 cost matrix A = sum_f w_f [ (l2 - g2/2) D_f* D_f + g2/2 |X_f><X_f| ].  energy of the three choices as in 13184, for l2/g2 below and above 1/2; then with a spin-1/2 27 coupled by mu d(27,27,X)."""
import json
import numpy as np
import toe_pass13180_law as L
import toe_pass13184_scalar as S
import toe_pass13184_tie as T
w = json.load(open(__file__.replace("analysis", "data").replace("toe_pass13185_win.py", "toe_pass13181_force.json")))["free_amplitude"]["0.5"]["occupied"]; H = [((2, 2), w[0]), ((2, 1), w[1])]; CH = (("leptons", 0), ("antiquarks", 2), ("quarks", 1))
def costs(r):                                                             # r = l2/g2, in units of g2
    A = sum(q * ((r - .5) * (D := np.einsum("ijk,k->ij", L.d, L.e[L.ix(*x)])).conj().T @ D + .5 * np.outer(L.e[L.ix(*x)], L.e[L.ix(*x)])) for x, q in H); return [np.linalg.eigvalsh(A[9 * g:9 * g + 9, 9 * g:9 * g + 9]).round(12) for g in range(3)]
def fermion(s, mu):                                                       # two heights, one combination of family labels: still one direction, 2 and 3 pairs
    return T.energy(s, mu)
if __name__ == "__main__":
    o = dict(scan={}, tolerance={})
    for r in (0., .25, .45, .5, .55, .75, 1., 2., 5.):
        e = costs(r); m = 1.
        if min(x.min() for x in e) < -1e-9: o["scan"][str(r)] = dict(energy={}, cheapest="unstable: negative cost"); continue
        v = {k: S.energy(e, s, m) for k, s in CH}; o["scan"][str(r)] = dict(energy=v, cheapest=min(v, key=v.get))
    o["other_strengths"] = {"%g,%g" % (r, m): min(CH, key=lambda c: S.energy(costs(r), c[1], m))[0] for r in (.55, .75, 2.) for m in (.1, 1., 10., 100.)}
    for m in (1., 3., 10.):                                               # largest spin coupling mu (same units) for which quarks still win, at l2 = g2
        v = {k: S.energy(costs(1.), s, m) for k, s in CH}; mu = 0.
        while mu < 30 and min(CH, key=lambda c: v[c[0]] + fermion(c[1], mu))[0] == "quarks": mu += .02
        o["tolerance"][str(m)] = dict(mu=round(mu, 2), mu2_over_cost=mu * mu / m)
    [print(k, v["cheapest"], {a: "%.2e" % b for a, b in v["energy"].items()}) for k, v in o["scan"].items()]; print(o["other_strengths"], o["tolerance"]); json.dump(o, open("../data/toe_pass13185_win.json", "w"), indent=1)
