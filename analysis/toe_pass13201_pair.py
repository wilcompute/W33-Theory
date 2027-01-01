"""Pass 13201 F: light down quarks and leptons in the charm class.  one missing term gets size e, a second term (missing or kept) is solved for so that the Higgs pair stays.  scaling of all four tables."""
import json, sys
import numpy as np
import toe_pass13200_slope as Z
import toe_pass13201_shape as S
NM = S.NM
def point(seed, i, j, e, q4=1.):
    """i gets size e, term j is solved for, nearest to its old value (0 for a missing term)"""
    c, q = Z.coefs(seed); q[(0, 0, 0, 0, 5)] *= q4; old = 0 if j in S.Z3 else c[j]
    for t in S.Z3: c[t] = c[t] * e if t == i else 0
    z = Z.solve(c, q, j)
    if not z: return None
    x = min(z, key=lambda v: abs(v - old)); c[j] = x; T = Z.tables(c, q)
    if T["up_gap"][0] > 1e-8 or T["down_gap"][0] > 1e-8: return None
    return dict(shift=float(abs(x - old)), **{n: T[n].tolist() for n in NM})
if __name__ == "__main__":
    o = []; K = [t for t in Z.TT if t not in S.Z3]
    for i in S.Z3:
        for j in [t for t in S.Z3 if t != i] + K:
            v = {e: [point(s, i, j, e) for s in range(20, 25)] for e in (1e-2, 1e-3)}; g = [k for k in range(5) if v[1e-2][k] and v[1e-3][k]]
            if len(g) < 3: continue
            m = {e: {n: np.median([v[e][k][n] for k in g], axis=0) for n in NM + ("shift",)} for e in v}; o.append(dict(on=S.Z3.index(i), solved=str(j), n=len(g), shift=[float(m[1e-2]["shift"]), float(m[1e-3]["shift"])], value={n: m[1e-2][n].tolist() for n in NM}, slope={n: np.log10(np.maximum(m[1e-2][n], 1e-14) / np.maximum(m[1e-3][n], 1e-14)).tolist() for n in NM}))
            x = o[-1]; print(x["on"], x["solved"], len(g), "shift %.0e %.0e |" % tuple(x["shift"]), " | ".join(n[:2] + " " + " ".join("%.0e(%.1f)" % z if z[0] > 1e-12 else "0" for z in zip(x["value"][n], x["slope"][n])) for n in NM), flush=True)
    json.dump(o, open("../data/toe_pass13201_pair.json", "w"), indent=1)
