"""Pass 13197 B: find points where exactly one Higgs pair appears in the recipe of part A, and read off all mass tables.
 clock charges with trivial determinant: family mode  w - sh + j ,  Higgs mode  w - 2 sh + 2 j .
 SO(10) -> standard model x U(1)(B-L) by the clock:  Q = a, u = h - a, d = -h - a, e = 3a - h, L = -3a, N = h + 3a ;  Hu: h, Hd: -h, triplets: 2a, -2a."""
import json, sys
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_ring as A
P = A.P
def det(M):
    M = M.copy() % P; d = 1
    for j in range(len(M)):
        k = np.nonzero(M[j:, j])[0]
        if not len(k): return 0
        k = k[0] + j
        if k != j: M[[j, k]] = M[[k, j]]; d = -d
        d = d * int(M[j, j]) % P; M[j + 1:] = (M[j + 1:] - (M[j + 1:, j] * pow(int(M[j, j]), -1, P) % P)[:, None] * M[j]) % P
    return d % P
def polyfit(x, y):                                                         # Lagrange -> coefficients, low to high
    n = len(x); V = np.array([[pow(int(a), k, P) for k in range(n)] + [b] for a, b in zip(x, y)], np.int64); R, p = F.rref(V); return [int(v) for v in R[:, n]]
def pgcd(a, b):
    def tr(a):
        while a and a[-1] % P == 0: a = a[:-1]
        return a
    a, b = tr(a), tr(b)
    while b:
        i = pow(b[-1], -1, P); a = a[:]
        while len(a) >= len(b):
            q = a[-1] * i % P; s = len(a) - len(b)
            for k in range(len(b)): a[s + k] = (a[s + k] - q * b[k]) % P
            a = tr(a[:-1])
            if not a: break
        a, b = b, tr(a)
    return a
class Line(A.R):
    """ring on the line  A(t) = A0 + t A1,  c_j(t) = c0 + t c1"""
    def __init__(s, j, sh, seed): s.a, s.b = A.R(j, sh, seed), A.R(j, sh, seed + 1000, {}); s.args = (j, sh, seed)
    def at(s, t): r = A.R(*s.args); r.c = [F.sum_([p, {k: v * t % P for k, v in q.items()}]) for p, q in zip(s.a.c, s.b.c)]; return r
def rows(r, d, c):
    T = [m for m in r.M[d] if F.w(m) == c % 5]; ix = {m: n for n, m in enumerate(T)}; o = []
    for p, e, q in [(x, 3, h) for x, h in zip(r.c, r.ch)] + [(r.Q, 5, 0)]:
        for m in r.M[d - e]:
            if (F.w(m) + q - c) % 5: continue
            v = np.zeros(len(T), np.int64)
            for k, a in p.items(): v[ix[F.add(k, m)]] = a % P
            o.append(v)
    return np.array(o)
def roots(L, c):
    """all t in F_p where R_6 in monomial charge c jumps"""
    X = [rows(L.at(t), 6, c) for t in range(1, 26)]; n = X[0].shape[1]; g = np.random.default_rng(5); f = []
    for _ in range(3): K = g.integers(0, P, (n, X[0].shape[0])); f.append(polyfit(range(1, n + 2), [det(K @ x % P) for x in X[:n + 1]]))
    h = pgcd(pgcd(f[0], f[1]), f[2]); t = np.arange(P, dtype=np.int64); v = np.zeros(P, np.int64)
    for a in reversed(h): v = (v * t + a) % P
    return [int(x) for x in np.nonzero(v == 0)[0]], len(h) - 1, X[0].shape
def tables(r, a, h):
    off = r.sh - r.j; q = dict(Q=a, u=h - a, d=-h - a, e=3 * a - h, L=-3 * a, N=h + 3 * a); B = {k: (lambda p: [p[0][i] for i in p[4]])(r.piece(3, v + off)) for k, v in q.items()}; o = {}
    for nm, x, y, c in (("up", "Q", "u", h), ("neutrino", "L", "N", h), ("down", "Q", "d", -h), ("lepton", "L", "e", -h)):
        T, ix, R, p, fr = r.piece(6, c + 2 * off)
        def red(m):
            v = np.zeros(len(T), np.int64); v[ix[m]] = 1; return (v[fr] - v[p] @ R[:, fr]) % P
        o[nm] = np.array([[red(F.add(s, t)) for t in B[y]] for s in B[x]])
    return o
def spectrum(r): off = r.sh - r.j; return dict(family=[len(r.piece(3, c + off)[4]) for c in range(5)], higgs=[len(r.piece(6, c + 2 * off)[4]) for c in range(5)])
if __name__ == "__main__":
    o = []
    for j in range(5):
        for sh in range(5):
            for c in (1, 2):
                for seed in range(1, 5):
                    L = Line(j, sh, seed); t, deg, shp = roots(L, c + 2 * (sh - j))
                    if t: break
                for x in t[:1]:
                    r = L.at(x); s = spectrum(r)
                    for h in (c, -c % 5):
                        for a in range(1, 5):
                            if 2 * a % 5 in (h, -h % 5): continue
                            T = tables(r, a, h); k = {n: [F.rank(v[:, :, i]) for i in range(v.shape[2])] for n, v in T.items()}; o.append(dict(j=j, sh=sh, t=x, seed=seed, c=c, degree=deg, a=a, h=h, **s, ranks=k)); print(o[-1], shp, flush=True)
    json.dump(o, open("../data/toe_pass13197_higgs.json", "w"), indent=1)
