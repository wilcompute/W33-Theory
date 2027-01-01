"""Pass 13199 B: the fourth order proton coupling on the massless quarks and leptons.  massless states are the kernels of the mass tables (a holomorphic statement).
 Q Q Q L : all Q in the common kernel of up and down tables;  u u d e : u in the kernel of up, e in the kernel of lepton."""
import itertools, json, sys
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13197_quartic as Q
import toe_pass13198_texture as X
P = H.P; PAIR = {("A", (1, 3), (0, 2, 0, 0, 0)), ("c", (0, 2, 0, 0, 1))}
def tensors(r, a, h):
    """triple products T[i,k,j] = class of (c_i c_j) c_k - (c_k c_j) c_i for QQQ (j, and i<k antisymmetric) and u e u"""
    s = Q.M4(r); off = s.off; B = lambda c: (lambda p: [p[0][i] for i in p[4]])(r.piece(3, c + off)); q = dict(Q=a, u=h - a, d=-h - a, e=3 * a - h, L=-3 * a); tim = lambda z, m: {(n, F.add(k, m)): v for (n, k), v in z.items()}; o = {}
    for nm, x, y in (("QQQ", "Q", "Q"), ("ueu", "u", "e")):
        A, C = B(q[x]), B(q[y]); W = s.BCC(2 * q[x] + q[y] + 3 * off); n = len(W[3]); T = np.zeros((3, 3, 3, n), np.int64)
        for i, j, k in itertools.product(range(3), repeat=3):
            if i != k:
                d = dict(tim(s.solve(F.add(A[i], C[j]), q[x] + q[y] + 2 * off), A[k]))
                for t, v in tim(s.solve(F.add(A[k], C[j]), q[x] + q[y] + 2 * off), A[i]).items(): d[t] = (d.get(t, 0) - v) % P
                T[i, j, k] = s.red(W, d)
        o[nm] = T
    return o
def light(r, a, h):
    T = H.tables(r, a, h); U, D, L = (T[k][:, :, 0] for k in ("up", "down", "lepton")); o = tensors(r, a, h); kQ = F.null(np.c_[U, D].T, 3); ku = F.null(U, 3); ke = F.null(L, 3); con = lambda A, x, y, z: np.einsum("ijkn,ai,bj,ck->abcn", A.astype(object), x.astype(object), y.astype(object), z.astype(object)) % P; I = np.eye(3, dtype=np.int64); rk = lambda A: F.rank(np.array(A.reshape(-1, A.shape[-1]), np.int64)) if A.size else 0
    return dict(dimQ=len(kQ), dimu=len(ku), dime=len(ke), QQQ=rk(o["QQQ"]), QQQ_one_heavy=rk(con(o["QQQ"], I, kQ, kQ)), QQQ_heavy_middle=rk(con(o["QQQ"], kQ, I, kQ)), QQQ_light=rk(con(o["QQQ"], kQ, kQ, kQ)), ueu=rk(o["ueu"]), ueu_light=rk(con(o["ueu"], ku, ke, ku)))
if __name__ == "__main__":
    o = []
    for s in (1, 2, 3): r = X.build(1, PAIR, s); o.append(dict(seed=s, **light(r, 2, 2))); print(o[-1], flush=True)
    json.dump(o, open("../data/toe_pass13199_proton.json", "w"), indent=1)
