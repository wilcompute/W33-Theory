"""Pass 13197 D: the same idea one dimension up.  X = two cubics in P5, folded by a three step clock (weights 0,1,2,0,1,2; no fixed points).
   V = cohomology of  O(-1) -> O^6 + O(1) -> O(2) ,  rank five, c1 = 0, c2 = 2 (of 6), index -9 : three families of SU(5), no anti families.
 exact linear algebra mod p on graded pieces of S/(p1,p2).   basis of the complex: a (O(-1)), b_0..b_5 (O), b_6 (O(1)), c (O(2)).
 tens: coker(B -> C).   fives (Hu, triplet): coker(BC -> C2) = H2(wedge2 V)*.   five bars: H(BC) = H1(wedge2 V).   ten x five bar: coker(wedge2B C + A C2 -> B C2) in H2(wedge3 V)."""
import itertools, json, sys
import numpy as np
import toe_pass13194_four as F
P = 32003; N = 6; W = (0, 1, 2, 0, 1, 2); MO = {d: F.mons(d, N) for d in range(0, 7)}; wt = lambda m: sum(a * b for a, b in zip(W, m)) % 3; add, rref = F.add, F.rref
def mul(f, g):
    o = {}
    for a, x in f.items():
        for b, y in g.items(): k = add(a, b); o[k] = (o.get(k, 0) + x * y) % P
    return {k: v for k, v in o.items() if v}
def plus(*fs):
    o = {}
    for s, f in fs:
        for k, v in f.items(): o[k] = (o.get(k, 0) + s * v) % P
    return {k: v for k, v in o.items() if v}
Z = lambda i: {tuple(int(k == i) for k in range(N)): 1}
class K:
    def __init__(s, lw=5, sh=0, seed=0, t=0, pe=(0, 0)):
        """l = z_lw, c_i of charge sh - W_i.  the free numbers are A0 + t A1."""
        F.P = P; r = np.random.default_rng(seed); r1 = np.random.default_rng(seed + 10 ** 6); s.lw, s.sh = lw, sh % 3
        rnd = lambda d, c: {m: (int(r.integers(1, P)) + t * int(r1.integers(0, P))) % P for m in MO[d] if wt(m) == c % 3}; rq = np.random.default_rng(seed + 77); s.p = [{m: int(rq.integers(1, P)) for m in MO[3] if wt(m) == e} for e in pe]
        X = [i for i in range(N) if i != lw]; A = {(a, b): rnd(1, sh - W[a] - W[b]) for a, b in itertools.combinations(X, 2)}; free = rnd(2, sh - W[lw]); f = [None] * 7
        for i in X: f[i] = plus(*[(1, mul(A[i, k], Z(k))) if i < k else (-1, mul(A[k, i], Z(k))) for k in X if k != i], (-1, mul(rl := rnd(1, sh - W[i] - W[lw]), Z(lw))), )
        # relation: sum z_i f_i = 0 fixes f_lw = sum of the added pieces;  the multiple of l in f_6 column absorbs a free quadric on l = 0: f_lw gets it, compensated by q = -free (O(-1) -> O(1))
        s.f = f; s.X = X; s.f[6] = Z(lw); add_ = {}
        for i in X: add_ = plus((1, add_), (-1, {k: v for k, v in s.lpart(f[i]).items()} and mul(s.lpart(f[i]), Z(i))))
        s.f[lw] = plus((1, add_), (1, free)); s.g = [Z(i) for i in range(6)] + [{k: -v % P for k, v in free.items()}]
        s.db = [0] * 6 + [1]; s.sb = [-w for w in W] + [None]; s.ga = -s.sh; s.sb[6] = W[lw] + s.ga; s.dt = W[lw] % 3      # twist by dt makes the determinant neutral
    def lpart(s, f): return {tuple(x - (i == s.lw) for i, x in enumerate(k)): v for k, v in f.items() if k[s.lw] and 1}
    def ok(s): return not plus(*[(1, mul(a, b)) for a, b in zip(s.f, s.g)])
    def space(s, gens, c):
        """gens: list of (name, degree, shift).  coordinates of charge c"""
        T = [(n, m) for n, d, sh in gens for m in MO[d] if (wt(m) + sh - c) % 3 == 0]; return {x: i for i, x in enumerate(T)}
    def ideal(s, gens, c, ix):
        R = []
        for n, d, sh in gens:
            for p in s.p:
                e = wt(next(iter(p)))
                for m in (MO[d - 3] if d >= 3 else []):
                    if (wt(m) + e + sh - c) % 3 == 0:
                        v = np.zeros(len(ix), np.int64)
                        for k, a in p.items(): v[ix[n, add(k, m)]] = a
                        R.append(v)
        return R
    def image(s, src, D, c, ix):
        R = []; lab = []
        for n, d, sh in src:
            for m in MO[d]:
                if (wt(m) + sh - c) % 3: continue
                v = np.zeros(len(ix), np.int64)
                for t, f in D[n]:
                    for k, a in f.items(): i = ix[t, add(k, m)]; v[i] = (v[i] + a) % P
                R.append(v); lab.append((n, m))
        return R, lab
    # ---- generators; charge includes the twist dt per tensor factor
    def C1(s): return [("c", 2, s.ga + s.dt)]
    def C2(s): return [("cc", 4, 2 * (s.ga + s.dt))]
    def BC(s): return [(("b", j), 2 + s.db[j], s.sb[j] + s.ga + 2 * s.dt) for j in range(7)]
    def BCC(s): return [(("b", j), 4 + s.db[j], s.sb[j] + 2 * s.ga + 3 * s.dt) for j in range(7)]
    def quotient(s, gens, srcs, c):
        ix = s.space(gens, c); R = s.ideal(gens, c, ix)
        for src, D in srcs: R += s.image(src, D, c, ix)[0]
        A, p = rref(np.array(R)) if R else (np.zeros((0, len(ix)), np.int64), []); q = set(p); return ix, A, p, [i for i in range(len(ix)) if i not in q]
    def ten(s, c): return s.quotient(s.C1(), [([(j, s.db[j], s.sb[j] + s.dt) for j in range(7)], {j: [("c", s.f[j])] for j in range(7)})], c)
    def five(s, c): return s.quotient(s.C2(), [(s.BC(), {("b", j): [("cc", s.f[j])] for j in range(7)})], c)
    def bars(s, c):
        """H1(wedge2 V): kernel of BC -> C2 modulo wedge2 B + A C, all over S/(p)"""
        gens = s.BC(); ix = s.space(gens, c); i2 = s.space(s.C2(), c); M, lab = s.image(gens, {("b", j): [("cc", s.f[j])] for j in range(7)}, c, i2); I = s.ideal(s.C2(), c, i2); E = np.array(M + I); n = len(M); Kn = F.null(E.T, len(E))[:, :n]
        pr = list(itertools.combinations(range(7), 2)); B2 = [((i, j), s.db[i] + s.db[j], s.sb[i] + s.sb[j] + 2 * s.dt) for i, j in pr]; D = {(i, j): [(("b", j), s.f[i]), (("b", i), {k: -v % P for k, v in s.f[j].items()})] for i, j in pr}
        AC = [("ac", 1, s.ga + 2 * s.dt)]; DA = {"ac": [(("b", j), s.g[j]) for j in range(7) if s.g[j]]}; R = s.ideal(gens, c, ix) + s.image(B2, D, c, ix)[0] + s.image(AC, DA, c, ix)[0]; A, p = rref(np.array(R)); out = []; order = [ix[x] for x in lab]; T = list(ix)
        for z in Kn:
            v = np.zeros(len(ix), np.int64); v[order] = z; v = (v - v[p] @ A) % P
            if v.any():
                q = np.nonzero(v)[0][0]; v = v * pow(int(v[q]), -1, P) % P; A = np.r_[(A - A[:, q][:, None] * v) % P, v[None]]; p = list(p) + [q]; out.append({T[i]: int(v[i]) for i in np.nonzero(v)[0]})
        return out
    def three(s, c):
        pr = list(itertools.combinations(range(7), 2)); S = [((i, j), 2 + s.db[i] + s.db[j], s.sb[i] + s.sb[j] + s.ga + 3 * s.dt) for i, j in pr]; D = {(i, j): [(("b", j), s.f[i]), (("b", i), {k: -v % P for k, v in s.f[j].items()})] for i, j in pr}
        return s.quotient(s.BCC(), [(S, D), ([("acc", 3, 2 * s.ga + 3 * s.dt)], {"acc": [(("b", j), s.g[j]) for j in range(7) if s.g[j]]})], c)
if __name__ == "__main__":
    for sh in range(3):
        for lw in (0, 1, 2):
            b = K(lw, sh, 1); print("sh", sh, "l weight", W[lw], "relation", b.ok(), "tens", [len(b.ten(c)[3]) for c in range(3)], "fives", [len(b.five(c)[3]) for c in range(3)], "bars", [len(b.bars(c)) for c in range(3)], "ten x bar room", [len(b.three(c)[3]) for c in range(3)], flush=True)

