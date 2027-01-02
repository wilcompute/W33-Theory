"""Pass 13205 C: the strength of u u d e in the same ruler as the masses.
 beta(u,e) = the shortest solution of  d beta = u e  = sum over heavy partners (wave / mass).   C5[i,j,k,l] = top( beta(u_i,e_k) u_j d_l - beta(u_j,e_k) u_i d_l ).
 R = C5 * (typical heavy mass) / (y_t y_b), for light states turned to the mass basis:  C5 = R y_t y_b / M.  y_t and C5 use the same unit: the up Higgs is a unit vector among the same products."""
import sys, json
import numpy as np
import toe_pass13204_size as Z
import toe_pass13205_fast as Q
def beta(s, tu, te):
    (iu, U), (ie, E) = tu, te; G = s.BC; c = 1; ix = s.sp(G, c); i2 = s.sp([("cc", 4, 2 * s.ga)], c); w = np.array([Z.nr(m) for _, m in ix]); w2 = np.array([Z.nr(m) for _, m in i2]); I = np.array(s.rel([("cc", 4, 2 * s.ga)], c, i2, [], {})) * w2; A = np.zeros((len(ix), len(i2)))
    for (j, m), i in ix.items():
        for k, a in s.f[j].items(): A[i, i2["cc", Z.add(k, m)]] += a
    A = A * w2 / w[:, None]; B = Z.rowspace(I); P = lambda M: M - M @ B.T @ B; A = P(A); R = np.zeros((len(U), len(E), len(i2)))
    for (_, m), a in iu.items():
        for (_, n), b in ie.items(): R[:, :, i2["cc", Z.add(m, n)]] += np.einsum("x,y->xy", U[:, a], E[:, b])
    R = P((R * w2).reshape(-1, len(i2))); u, S, V = np.linalg.svd(A, full_matrices=False); k = 38; X = (R @ V[:k].T) / S[:k] @ u[:, :k].T; err = float(np.abs(X @ A - R).max() / np.abs(R).max()); return ix, (X / w).reshape(len(U), len(E), -1), S[:k], err
def strength(w, seed):
    o, d = Q.one(w, seed, True); s, t = d["s"], d["t"]; ixb, X, S, err = beta(s, t[1], t[0]); ix, lam = d["lam"]; C = np.zeros((3, 3, 3, 3)); ib1, D = d["b1"]
    for k in range(3):
        T = Z.table(s, t[1], (ixb, X[:, k]), d["b1"], ix, lam); C[:, :, k] = T.transpose(1, 0, 2) - T           # [i,j,l] = beta(u_i,e_k) u_j d_l - (i<->j)
    F = s.F; i2 = s.sp([("cc", 4, 2 * s.ga)], 0); ws = {m: Z.nr(m) for _, m in s.sp([("cc", 4, 2 * s.ga)], 0)}; ws.update({m: Z.nr(m) for c in range(3) for _, m in s.sp([("cc", 4, 2 * s.ga)], c)}); n = np.sqrt(sum((x / ws[m]) ** 2 for m, x in F.items())); yt = np.linalg.svd(d["U"])[1][0] / n
    Lu = np.linalg.svd(d["U"]); Ld = np.linalg.svd(d["dn"]); Ll = np.linalg.svd(d["lp"]); yb = Ld[1][0]; C = np.einsum("ijkl,ai,bj,ck,dl->abcd", C, Lu[2], Lu[2], Ll[0].T, Ld[2]); m = float(np.median(S)); R = C * m / (yt * yb)
    o.update(err=err, R_max=float(np.abs(R).max()), R_utTauS=float(abs(R[2, 0, 0, 1])), R_utTauB=float(abs(R[2, 0, 0, 0])), R_ucTauS=float(abs(R[2, 1, 0, 1])), R_d=float(np.abs(R[:, :, :, 2]).max()), light=float(S[-1] / m), yt=float(yt)); return o
if __name__ == "__main__":
    part, n = int(sys.argv[1]), int(sys.argv[2]); K = {"T": (0, -1.477, 2, 0, 0, 2, 0), "A": (0, 0, 0, 1, 1, 1, 1), "B": (0, 0, 1, 0, 0, 1, 0)}; o = []
    for a in sys.argv[3:]:
        v = []
        for i in range(n): x = strength([float(a[1:]) ** p for p in K[a[0]]], 700 * part + i); x.update(knob=a); v.append(x)
        o += v; q = lambda k: "%.1e" % np.median([x[k] for x in v]); print(a, {k: q(k) for k in ("R_max", "R_utTauS", "R_utTauB", "R_ucTauS", "R_d", "light", "yt", "err")}, flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/proton_%d.json" % part, "w"))
