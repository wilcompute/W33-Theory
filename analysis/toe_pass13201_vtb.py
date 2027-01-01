"""Pass 13201 O: do top and bottom share a doublet?  orthonormal families as in toe_pass13200_slope (trial metric).  V_tb = overlap of the left handed top with the left handed bottom, for class N, the charm class at full strength and with light charm."""
import json
import numpy as np
import toe_pass13200_class as C
import toe_pass13200_slope as Z
import toe_pass13201_shape as S
import toe_pass13201_sizes as K
def vtb(seed, zero, mod={}):
    c, q = Z.coefs(seed)
    for t in zero: c[t] = 0
    for t, v in mod.items(): c[t] *= v
    k = Z.quotient(c); U = {}
    for nm in ("up", "down"):
        x, y, s = Z.CH[nm]; ix, R = Z.rel(c, q, s * Z.HH + 2 * Z.SH); l = np.linalg.svd(R)[2][-1].conj(); T = np.array([[l[ix[Z.add(a, b)]] for b in Z.BAS[y]] for a in Z.BAS[x]]); u, sv, _ = np.linalg.svd(k[x].T @ T @ k[y]); U[nm] = u
    return float(abs(U["up"][:, 0].conj() @ U["down"][:, 0])), float(abs(U["up"][:, 1].conj() @ U["down"][:, 0]))
if __name__ == "__main__":
    o = {}
    for nm, z, m in (("class N", C.FIVE, {C.SMALL: .03}), ("charm class", S.Z3, {}), *(("charm class, e = %g" % e, S.Z3, {t: e for t in K.PAIR2}) for e in (.3, .1, .03, .004))):
        v = np.array([vtb(s, z, m) for s in range(40, 80)]); o[nm] = dict(V_tb=np.percentile(v[:, 0], [10, 50, 90]).tolist(), V_cb=np.percentile(v[:, 1], [10, 50, 90]).tolist()); print(nm, "V_tb", np.round(o[nm]["V_tb"], 4), "V_cb", np.round(o[nm]["V_cb"], 4))
    json.dump(o, open("../data/toe_pass13201_vtb.json", "w"), indent=1)
