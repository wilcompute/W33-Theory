"""Pass 13195 A: the height of a neutral pair turns the rank four bundle of 13194 into a rank five one,
   V' = cohomology of  O(-1) -> O(1)^5 + O^4 -> O(2)^3 ,  c1 = 0, c2 = 4, index -15.
 so everything 'beyond the cubic' (left over pairs, small couplings, proton rule) is again exact linear algebra.
 modes: ten: H1(V') with charges Q 2, u 0, e 4.   five bar: H1(wedge2 V'): d or triplet 4, L or Hd 2.   five: H2(wedge2 V')*: Hu 2, triplet 4."""
import itertools, json, sys, time
import numpy as np
import toe_pass13194_four as F
MO, w, add, rank, null = F.MO, F.w, F.add, F.rank, F.null
neg = lambda f: {k: -v % F.P for k, v in f.items()}
class W(F.V):
    def __init__(s, be, o, ga, r, conds=(), pz=(0, 0, 0)):
        P = F.P; s.be, s.o, s.ga, s.nb, s.no = tuple(be), tuple(o), tuple(ga), len(be), len(o); s.n = s.nb + s.no; nc = s.nc = len(ga)
        M = r.integers(1, P, (nc, s.nb)) * (r.random((nc, s.nb)) >= pz[0])
        for i, g in conds:
            for j in range(s.nb):
                if (be[j] - ga[g]) % 5 == i: M[g, j] = 0
        s.M = M; s.lin = [[{tuple(int(k == (be[j] - ga[i]) % 5) for k in range(5)): int(M[i, j])} if M[i, j] else {} for j in range(s.nb)] for i in range(nc)]; s.l = [{tuple(int(k == -t % 5) for k in range(5)): 1} for t in o]
        s.un = [("q", j, m) for j in range(s.nb) for m in MO[2] if w(m) == -be[j] % 5] + [("F", (i, a), m) for i in range(nc) for a in range(s.no) for m in MO[2] if w(m) == (o[a] - ga[i]) % 5]
        ix = {v: n for n, v in enumerate((i, m) for i in range(nc) for m in MO[3])}; A = np.zeros((len(ix), len(s.un)), np.int64)
        for c, (t, j, m) in enumerate(s.un):
            if t == "q":
                for i in range(nc):
                    for e, v in s.lin[i][j].items(): A[ix[i, add(e, m)], c] += v
            else:
                for e, v in s.l[j[1]].items(): A[ix[j[0], add(e, m)], c] += v
        bad = [c for c, u in enumerate(s.un) if (u[0] == "F" and any(u[1][0] == g and u[2][i] == 2 for i, g in conds)) or r.random() < pz[1 if u[0] == "F" else 2]]
        if bad: E = np.zeros((len(bad), len(s.un)), np.int64); E[range(len(bad)), bad] = 1; A = np.r_[A, E]
        s.K = null(A, len(s.un)); s.ok = len(s.K) > 0
        if s.ok: s.setx(r.integers(0, P, len(s.K)))
    def setx(s, x):
        s.x = x; y = x @ s.K % F.P; s.q = [{} for _ in range(s.nb)]; Q = [[{} for _ in range(s.no)] for _ in range(s.nc)]
        for c, (t, j, m) in enumerate(s.un):
            if y[c]: (s.q[j] if t == "q" else Q[j[0]][j[1]])[m] = int(y[c])
        s.f = [s.lin[i] + Q[i] for i in range(s.nc)]; s.g = s.q + s.l; s.db = [1] * s.nb + [0] * s.no; s.sb = list(s.be) + list(s.o)
    def check(s): return all(not {k: v for k, v in F.sum_(F.mul(s.f[i][j], s.g[j]) for j in range(s.n)).items() if v} for i in range(s.nc))
    # exterior powers of the complex: basis  a^x  b_J  c_K  (a, c commute, b anticommute), degree |K| - x
    def power(s, k, deg):
        o = []
        for x in range(0, k + 1):
            for nj in range(0, k - x + 1):
                nk = k - x - nj
                if nk - x == deg: o += [(x, J, K) for J in itertools.combinations(range(s.n), nj) for K in itertools.combinations_with_replacement(range(s.nc), nk)]
        return o
    def mod(s, t): x, J, K = t; return -x + sum(s.db[j] for j in J) + 2 * len(K), sum(s.sb[j] for j in J) + sum(s.ga[c] for c in K)
    def diff(s, k, deg):
        S, T = s.power(k, deg), s.power(k, deg + 1); ix = {t: n for n, t in enumerate(T)}; D = []
        for x, J, K in S:
            r = []
            if x:                                                          # d a = sum g_j b_j ; b_j to the left of J ; x! divided powers harmless: use factor x
                for j in range(s.n):
                    if j not in J and s.g[j]: p = sum(i < j for i in J); g = {m: v * x % F.P for m, v in s.g[j].items()}; r.append((ix[x - 1, tuple(sorted(J + (j,))), K], g if p % 2 == 0 else neg(g)))
            for p, j in enumerate(J):
                for c in range(s.nc):
                    if s.f[c][j]: r.append((ix[x, J[:p] + J[p + 1:], tuple(sorted(K + (c,)))], s.f[c][j] if p % 2 == 0 else neg(s.f[c][j])))
            D.append(r)
        return [s.mod(t) for t in S], [s.mod(t) for t in T], D, S, T
    def mat(s, k, deg, ch): a, b, D, S, T = s.diff(k, deg); A, B, I = s.linear(a, b, D, 0, ch); return A, B, I, S, T
    def two(s, ch=None):
        X = [s.mat(2, d, ch)[0] for d in (-1, 0, 1)]; r = [rank(x) for x in X]; n = [X[0].shape[0], X[1].shape[0], X[2].shape[0], X[2].shape[1]]; return [n[0] - r[0], n[1] - r[0] - r[1], n[2] - r[1] - r[2], n[3] - r[2]], X
    def low(s, ch=None):
        """third cohomology row of wedge2, by duality: [h3, second part of h2, second part of h1] with charges reversed"""
        pr = list(itertools.combinations(range(s.nb, s.n), 2)); A = [(0, -s.sb[i] - s.sb[j]) for i, j in pr]; B = [(1 - s.db[j], -s.sb[j]) for j in range(s.n)]; d = [[(i, s.g[j]), (j, neg(s.g[i]))] for i, j in pr]; e = [[(0, s.g[j])] for j in range(s.n)]
        X, Y = s.linear(A, B, d, 0, ch)[0], s.linear(B, [(2, 0)], e, 0, ch)[0]; a, b = rank(X), rank(Y); return [X.shape[0] - a, X.shape[1] - a - b, Y.shape[1] - b]
    def ten(s, ch=None):
        B = [(s.db[j], s.sb[j]) for j in range(s.n)]; C = [(2, t) for t in s.ga]; D = [[(i, s.f[i][j]) for i in range(s.nc)] for j in range(s.n)]; A, _, T = s.linear(B, C, D, 0, ch); r = rank(A); E = s.linear([(0, -t) for t in s.o], [(1, 0)], [[(0, s.l[a])] for a in range(s.no)], 0, ch)[0]; k = rank(E); return A.shape[0] - r, A.shape[1] - r, E.shape[1] - k, E.shape[0] - k
    def coker(s, K):                                                       # length of the bad set of f in degree K
        B = [(s.db[j], s.sb[j]) for j in range(s.n)]; C = [(2, t) for t in s.ga]; D = [[(i, s.f[i][j]) for i in range(s.nc)] for j in range(s.n)]; A, _, T = s.linear(B, C, D, K); return A.shape[1] - rank(A)
    def spec(s):
        """number of: tens (Q,u,e), anti tens, five bars (d-like, L-like), fives (triplet, Hu), coupled part of fives"""
        h1 = lambda c: s.ten(c)[1]; out = dict(Q=h1(2), u=h1(0), e=h1(4), Qb=s.ten(3)[2], ub=s.ten(0)[2], eb=s.ten(1)[2])
        for nm, c in (("trip", 4), ("doub", 2)): t = s.two(c)[0]; l1, l2 = s.low(-c % 5), s.low(-c % 5); out[nm] = dict(h0=t[0] + t[1], bar=t[2] + l1[2], five=t[3] + l1[1], coupled=t[3], h3=l1[0])
        return out
if __name__ == "__main__":
    F.P = 101; r = np.random.default_rng(0); t = time.time()
    b = W((0, 1, 2, 3, 4), (0, 1, 4, 3), (0, 2, 3), r); print("generic", b.check(), b.ten(), b.two()[0], b.low(), b.spec(), [b.coker(k) for k in (1, 2, 3)], time.time() - t)
    b = W((0, 1, 2, 3, 4), (0, 1, 4, 3), (0, 2, 3), r, ((0, 0),)); print("special", b.check(), b.ten(), b.two()[0], b.low(), b.spec(), [b.coker(k) for k in (1, 2, 3)], time.time() - t)

