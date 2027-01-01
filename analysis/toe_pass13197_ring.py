"""Pass 13197 A: the one rank four recipe with three families and no left over pair at all.   V = cohomology of  O(-1) -> O^5 + O(2) -> O(3)  on the quintic / Z5, c2 = 3.
 maps: g = (z0..z4, 0), f = (c_0..c_4, l), l = z_j, sum z_i c_i = 0.   modulo l everything is a ring in the four other variables x:
   R = C[x] / (c_i , quintic),   c_i = sum_k A_ik x_k (A antisymmetric, quadrics) for i != j,  c_j a free cubic.
   families: R_3 (15 = 3 per clock charge),   Higgs modes (Q u Hu, Q d Hd, L e Hd all alike): R_6,   every mass table is the multiplication R_3 x R_3 -> R_6."""
import itertools, json, sys
import numpy as np
import toe_pass13194_four as F
F.MO.update({d: F.mons(d) for d in range(9, 12)}); P = 32003; w, add, mul = F.w, F.add, F.mul
class R:
    def __init__(s, j, sh, seed=0, Q=None, zero=()):
        """j: the coordinate of l;  sh: c_i has charge sh - i"""
        F.P = P; r = np.random.default_rng(seed); s.j, s.sh = j, sh; X = [i for i in range(5) if i != j]; s.X = X; s.M = {d: [m for m in F.MO[d] if m[j] == 0] for d in range(len(F.MO))}; z = lambda i: {tuple(int(k == i) for k in range(5)): 1}
        rnd = lambda d, c: {m: int(r.integers(1, P)) for m in s.M[d] if w(m) == c % 5}
        s.A = {(a, b): rnd(2, sh - a - b) for a, b in itertools.combinations(X, 2)}; s.c = []
        for i in X: s.c.append(F.sum_([mul(s.A[i, k], z(k)) if i < k else {m: -v % P for m, v in mul(s.A[k, i], z(k)).items()} for k in X if k != i]))
        s.c.append(rnd(3, sh - j)); s.Q = rnd(5, 0) if Q is None else Q; s.ch = [(sh - i) % 5 for i in X] + [(sh - j) % 5]
    def piece(s, d, c, quintic=True):
        """relations of degree d and charge c, row reduced; free monomials are a basis of R"""
        T = [m for m in s.M[d] if w(m) == c % 5]; ix = {m: n for n, m in enumerate(T)}; rows = []
        for p, e in [(x, 3) for x in s.c] + ([(s.Q, 5)] if quintic else []):
            if d < e or not p: continue
            q = w(next(iter(p)))
            for m in s.M[d - e]:
                if (w(m) + q - c) % 5: continue
                v = np.zeros(len(T), np.int64)
                for k, a in p.items():
                    if a % P: v[ix[add(k, m)]] = a % P
                rows.append(v)
        A, p = F.rref(np.array(rows)) if rows else (np.zeros((0, len(T)), np.int64), []); fr = [k for k in range(len(T)) if k not in set(p)]; return T, ix, A, p, fr
    def dims(s, d): return [len(s.piece(d, c)[4]) for c in range(5)]
if __name__ == "__main__":
    for j in range(5):
        for sh in range(5): r = R(j, sh, 1); print(j, sh, [sum(r.dims(d)) for d in (3, 4, 5, 6)], "R3", r.dims(3), "R6", r.dims(6))
