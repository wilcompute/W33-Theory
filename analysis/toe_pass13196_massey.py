"""Pass 13196 B: four particle couplings (proton decay of the next order) as triple products.
 for tens c1, c2 whose product is exact in the triplet channel (charge 4):  c1 c2 = d beta , beta in B C ;  the heavy triplet exchange is  beta c3  in H2(wedge3 V'), dual to the five bars.
   Q Q Q L : (Q Q) -> charge 4, times Q -> charge 1 ;   u e u d : (u e) -> charge 4, times u -> charge 4.
 d(beta_ij c_k) = c_i c_j c_k is symmetric, so the closed combinations are  beta_ij c_k - beta_ik c_j  (the flavour symmetry of the real operators).
 well defined: the ambiguity of beta is a five bar class, and ten x five bar vanishes in the cases used."""
import itertools, json, sys
import numpy as np
import toe_pass13194_four as F
import toe_pass13195_five as G
import toe_pass13195_couple as C
import toe_pass13195_final as T
def solver(b, c):
    A, B, I, S, CC = b.mat(2, 1, c); n, m = A.shape; R, p = F.rref(np.c_[A.T, np.zeros((m, 0), np.int64)]); return A, B, I, S, {t: i for i, t in enumerate(CC)}
def solve(A, v):                                                           # x A = v mod p
    M = np.c_[A.T, v[:, None]]; R, p = F.rref(M); n = A.shape[0]
    if n in p: return None
    x = np.zeros(n, np.int64)
    for r, q in zip(R, p): x[q] = r[n]
    return x
def product(b, s, t, I, ix):
    (i, m), (j, q) = s, t; v = np.zeros(len(I), np.int64); v[I[ix[0, (), tuple(sorted((i, j)))], F.add(m, q)]] = 1; return v
def triple(b):
    Q, u, e = (C.tenmodes(b, c) for c in (2, 0, 4)); A, B, I, S, ix = solver(b, 4); W1, W4 = C.Three(b, 1), C.Three(b, 4); o = {}
    def beta(s, t):
        x = solve(A, product(b, s, t, I, ix)); assert x is not None; assert np.array_equal(x @ A % F.P, product(b, s, t, I, ix)); return {(S[B[k][0]], B[k][1]): int(x[k]) for k in np.nonzero(x)[0]}
    bq = {(i, j): beta(Q[i], Q[j]) for i in range(len(Q)) for j in range(i, len(Q))}; be = {(i, j): beta(u[i], e[j]) for i in range(len(u)) for j in range(len(e))}
    P = F.P; q3, q4 = C.Three(b, 1), C.Three(b, 4); A3 = {c: b.mat(3, 2, c) for c in (1, 4)}
    raw = lambda W, t, z: lift(W, t, z); cl = []
    def closed(v, c): return not (v @ A3[c][0] % P).any()
    qqq, uue = [], []
    for i, j, k in itertools.product(range(len(Q)), repeat=3):
        if j < k: v = (raw(W1, Q[k], bq[min(i, j), max(i, j)]) - raw(W1, Q[j], bq[min(i, k), max(i, k)])) % P; cl.append(closed(v, 1)); qqq.append((v[W1.free] - v[W1.p] @ W1.R[:, W1.free]) % P)
    for i, j in itertools.combinations(range(len(u)), 2):
        for k in range(len(e)): v = (raw(W4, u[j], be[i, k]) - raw(W4, u[i], be[j, k])) % P; cl.append(closed(v, 4)); uue.append((v[W4.free] - v[W4.p] @ W4.R[:, W4.free]) % P)
    return dict(QQQL=F.rank(np.array(qqq)), uude=F.rank(np.array(uue)), closed=all(cl), combos=[len(qqq), len(uue)]), np.array(qqq), np.array(uue)
def lift(W, t, z):
    v = np.zeros(len(W.T), np.int64); i, m = t
    for ((x, J, K), q), c in z.items(): k = W.T[W.ix[x, J, tuple(sorted(K + (i,)))], F.add(m, q)]; v[k] = (v[k] + c) % F.P
    return v
if __name__ == "__main__":
    F.P = int(sys.argv[2]); o = []
    for s in (1, 2): b = T.make(sys.argv[1], s); r, q, u = triple(b); r.update(case=sys.argv[1], p=F.P, seed=s); print(r, flush=True); o.append(r)
    f = "C:/Users/wiljd/AppData/Local/Temp/ma_%s_%d.json" % (sys.argv[1], F.P); json.dump(o, open(f, "w"))
