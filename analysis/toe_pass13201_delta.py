"""Pass 13201 G: does the second small number d of class N (term A24 x1 x4, makes the coloured Higgs partner light) speed up proton decay?
 Q Q is a product in the charge of the coloured partner; without a massless partner it is exact, Q Q = sum f_n beta_n + quintic * l.  the size of the smallest beta is the inverse mass of what is exchanged.
 floating point, orthonormal families; the coupling QQQL itself is beta(Q,Q) Q - beta(Q,Q) Q modulo ambiguities, so its size is measured in the quotient (distance to the ambiguity space)."""
import json
import numpy as np
import scipy.linalg as sl
import toe_pass13200_class as C
import toe_pass13200_slope as Z
F = Z.F; M = {d: [m for m in F.MO[d] if m[0] == 0] for d in (1, 3, 6)}
def size(seed, d, eps=.01):
    c, q = Z.coefs(seed)
    for t in C.FIVE: c[t] = 0
    c[C.SMALL] *= eps; c[C.SECOND] *= d; K = Z.quotient(c)["Q"]; B = Z.BAS["Q"]; o = {}
    for nm, ch in (("coloured", 2 * Z.AA + 2 * Z.SH), ("doublet", Z.HH + 2 * Z.SH)):
        ix, R = Z.rel(c, q, ch); s = np.linalg.svd(R, compute_uv=False); n = len(ix); o[nm] = float(s[n - 1] / s[0]) if len(s) >= n else 0.; o[nm + "_next"] = float(s[n - 2] / s[0])
    ix, R = Z.rel(c, q, 2 * Z.AA + 2 * Z.SH); W = np.array([[sum(K[i, a] * K[j, b] * (np.arange(len(ix)) == ix[F.add(x, y)]) for i, x in enumerate(B) for j, y in enumerate(B)) for b in range(3)] for a in range(3)]); be = np.linalg.pinv(R.T, rcond=1e-13) @ W.reshape(9, -1).T; o["beta"] = float(np.linalg.norm(be)); o["residual"] = float(np.linalg.norm(R.T @ be - W.reshape(9, -1).T)); return o
if __name__ == "__main__":
    o = []
    for d in (1, .3, .1, .03, .01, .003): z = [size(s, d) for s in range(60, 80)]; o.append(dict(d=d, **{k: float(np.median([x[k] for x in z])) for k in z[0]})); print({k: "%.2e" % v for k, v in o[-1].items()})
    json.dump(o, open("../data/toe_pass13201_delta.json", "w"), indent=1)
