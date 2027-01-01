"""Pass 13194 D: check of the main case with a large prime and several seeds.  (1) stability input h0(V)=h0(V*)=h0(wedge2 V)=0 (Hoppe, Pic = Z), (2) the bad set of the maps is one fat point at the fixed point e_0, not on the quintic, (3) spectrum, (4) couplings."""
import json
import numpy as np
import toe_pass13194_four as F
import toe_pass13194_higgs as H
import toe_pass13194_fixed as X
def local(b, K=3):
    """cokernel of f in degree K+2: length, and is it supported at e_0 only?  multiply by z_i (i>0) six times: zero means support at e_0"""
    B = [(b.db[j], b.sb[j]) for j in range(8)]; C = [(2, t) for t in b.ga]; D = [[(i, b.f[i][j]) for i in range(3)] for j in range(8)]; A, _, T = b.linear(B, C, D, K); N = F.null(A, len(T)); L = []
    for i in range(1, 5):                                                  # functionals that vanish on everything except powers of z_0 times low powers
        L.append(max([sum(m[1:]) for (a, m), n in T.items() if N[:, n].any()]))
    return len(N), max(L)
if __name__ == "__main__":
    out = []
    for p, seeds in ((32003, 3), (101, 3)):
        F.P = H.P = X.F.P = X.H.P = p
        for s in range(seeds):
            b = X.forced([(0, 0)], np.random.default_rng(1000 + s)); r = X.report(b); z = b.onto(4)[1]; r.update(p=p, seed=s, relation=b.check(), g_ideal=z, length=[local(b, k) for k in (2, 3, 4)], free=len(b.K)); Y = H.yukawa(b, 2, 0); print({k: r[k] for k in ("p", "relation", "by", "coker", "h0", "fam", "Y", "g_ideal", "length", "free")}); out.append(r)
    json.dump(out, open("../data/toe_pass13194_top.json", "w"), indent=1)
