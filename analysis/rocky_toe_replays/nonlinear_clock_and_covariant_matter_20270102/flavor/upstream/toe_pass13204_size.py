"""Pass 13204 C: first sizes.  the same model with ordinary numbers.  the exact lengths of the waves are not known, so a stand-in ruler is used: the natural (Fubini Study) length of polynomials,
 |z^m|^2 = m! / d!, and for a class the shortest member.  only ratios inside one table are meaningful.  the numbers in F, in the cubics and in the field are random (normal), 'spread' makes the coordinates unequal."""
import sys, json, itertools, math
import numpy as np
W = (0, 1, 2, 0, 1, 2); MO = {d: [m for m in itertools.product(range(d + 1), repeat=6) if sum(m) == d] for d in range(8)}; wt = lambda m: sum(a * b for a, b in zip(W, m)) % 3; add = lambda a, b: tuple(x + y for x, y in zip(a, b)); MC = {(d, c): [m for m in MO[d] if wt(m) == c] for d in MO for c in range(3)}; nr = lambda m: math.sqrt(math.prod(math.factorial(k) for k in m) / math.factorial(sum(m)))
SUP = {16960: [(0, 1, 0, 3, 0), (0, 2, 0, 0, 2), (1, 0, 1, 0, 2)], 16967: [(0, 1, 0, 3, 0), (0, 2, 0, 0, 2), (1, 0, 1, 0, 2), (0, 0, 0, 0, 4), (0, 0, 0, 3, 1), (0, 0, 1, 1, 2)]}
Z = [tuple(int(i == j) for j in range(6)) for i in range(6)]
def mul(f, g):
    o = {}
    for a, x in f.items():
        for b, y in g.items(): k = add(a, b); o[k] = o.get(k, 0) + x * y
    return o
def plus(*fs):
    o = {}
    for s, f in fs:
        for k, v in f.items(): o[k] = o.get(k, 0) + s * v
    return o
def null(A, tol=1e-9):
    if not A.size: return np.eye(A.shape[1])
    U, s, V = np.linalg.svd(A, full_matrices=True); return V[(s > tol * max(s[0], 1e-300)).sum():]
def rowspace(A, tol=1e-9): U, s, V = np.linalg.svd(A, full_matrices=False); return V[:(s > tol * s[0]).sum()]
class M:
    def __init__(s, F, r, scale=None):
        """F: dict of slice monomials (five exponents).  weight 2, shift 1"""
        s.F = {(0,) + m: x for m, x in F.items()}; sl = lambda d, c: [m for m in MC[d, c % 3] if m[0] == 0]; rn = lambda n: r.normal(size=n); cf = lambda m: (1 if scale is None else math.prod(a ** k for a, k in zip(scale, m)))
        def kill(d, c): A, B = sl(d, c), sl(4 - d, 2 - c); return A, null(np.array([[s.F.get(add(m, n), 0) for m in A] for n in B]))
        poly = lambda A, v: {m: x for m, x in zip(A, v) if abs(x) > 1e-11}; K = [kill(2, 1 - W[i]) for i in range(6)]; rows, lab = [], []; T = {m: i for i, m in enumerate(sl(3, 1))}
        for i in range(1, 6):
            for k, b in enumerate(K[i][1]):
                v = np.zeros(len(T))
                for m, x in zip(K[i][0], b): v[T[add(m, Z[i])]] += x
                rows.append(v); lab.append((i, k))
        N = null(np.array(rows).T); y = rn(len(N)) @ N; f = [None] * 7
        for i in range(1, 6): f[i] = poly(K[i][0], sum(y[a] * K[i][1][k] for a, (j, k) in enumerate(lab) if j == i))
        f[0] = poly(K[0][0], rn(len(K[0][1])) @ K[0][1]); l = {Z[0]: 1.}; lin = lambda c: {m: x for m, x in zip(MC[1, c % 3], rn(9))}; h = [None] + [lin(1 - W[i]) for i in range(1, 6)]
        for i in range(1, 6): f[i] = plus((1, f[i]), (1, mul(l, h[i])))
        f[0] = plus((1, f[0]), (1, mul(l, lin(1)))); f[6] = l; s.f = f; s.g = [{z: 1.} for z in Z] + [plus((-1, f[0]), *[(-1, mul({Z[i]: 1.}, h[i])) for i in range(1, 6)])]
        A, B = kill(3, 0); s.p = [plus((1, poly(A, rn(len(B)) @ B)), (1, mul(l, {m: x for m, x in zip(MC[2, 0], rn(99))}))) for _ in (0, 1)]; s.db = [0] * 6 + [1]; s.sb = [-w for w in W] + [-1]; s.ga = -1
        s.err = max([abs(x) for x in plus(*[(1, mul(a, b)) for a, b in zip(s.f, s.g)]).values()] + [0])
    def sp(s, G, c): T = [(n, m) for n, d, sh in G for m in MC[d, (c - sh) % 3]]; return {x: i for i, x in enumerate(T)}
    def rel(s, G, c, ix, src, D):
        R = []
        for n, d, sh in src:
            for m in MC[d, (c - sh) % 3]:
                v = np.zeros(len(ix))
                for t, f in D[n]:
                    for k, a in f.items(): v[ix[t, add(k, m)]] += a
                R.append(v)
        for n, d, sh in G:
            for p in s.p:
                for m in (MC[d - 3, (c - sh) % 3] if d >= 3 else []):
                    v = np.zeros(len(ix))
                    for k, a in p.items(): v[ix[n, add(k, m)]] += a
                    R.append(v)
        return R
    BC = property(lambda s: [(j, 2 + s.db[j], s.sb[j] + s.ga) for j in range(7)])
    def tens(s, c):
        """orthonormal classes, in true coefficients"""
        G = [("c", 2, s.ga)]; ix = s.sp(G, c); w = np.array([nr(m) for _, m in ix]); R = np.array(s.rel(G, c, ix, [(j, s.db[j], s.sb[j]) for j in range(7)], {j: [("c", s.f[j])] for j in range(7)})); return ix, null(R * w) / w        # dual/shortest member
    def bars(s, c):
        G = s.BC; ix = s.sp(G, c); i2 = s.sp([("cc", 4, 2 * s.ga)], c); w = np.array([nr(m) for _, m in ix]); I = s.rel([("cc", 4, 2 * s.ga)], c, i2, [], {}); A = np.zeros((len(ix), len(i2)))
        for (j, m), i in ix.items():
            for k, a in s.f[j].items(): A[i, i2["cc", add(k, m)]] += a
        Pc = np.eye(len(i2)); B = rowspace(np.array(I)); Pc -= B.T @ B; cl = null((A @ Pc).T)          # closed
        pr = list(itertools.combinations(range(7), 2)); R = s.rel(G, c, ix, [((i, j), s.db[i] + s.db[j], s.sb[i] + s.sb[j]) for i, j in pr], {(i, j): [(j, s.f[i]), (i, plus((-1, s.f[j])))] for i, j in pr}) + s.rel([], c, ix, [("a", 1, s.ga)], {"a": [(j, s.g[j]) for j in range(7)]}); E = rowspace(np.array(R) * w); C = cl * w; C = C - C @ E.T @ E; U, S, V = np.linalg.svd(C, full_matrices=False); n = int((S > 1e-7).sum()); s.gap = (S[n - 1], S[n]) if n < len(S) else (S[n - 1], 0); return ix, V[:n] / w
    def top(s, c, r):
        pr = list(itertools.combinations(range(7), 2)); tr = list(itertools.combinations(range(7), 3)); G = [((i, j), 6 + s.db[i] + s.db[j], s.sb[i] + s.sb[j] + 3 * s.ga) for i, j in pr] + [("a4", 7, 4 * s.ga)]; ix = s.sp(G, c); n_ = lambda f: plus((-1, f))
        D = {(i, j, k): [((j, k), s.f[i]), ((i, k), n_(s.f[j])), ((i, j), s.f[k])] for i, j, k in tr}; D.update({("a", j): [((min(i, j), max(i, j)), s.g[i] if i < j else n_(s.g[i])) for i in range(7) if i != j] + [("a4", n_(s.f[j]))] for j in range(7)})
        R = np.array(s.rel(G, c, ix, [(t, 4 + sum(s.db[i] for i in t), sum(s.sb[i] for i in t) + 2 * s.ga) for t in tr] + [(("a", j), 5 + s.db[j], s.sb[j] + 3 * s.ga) for j in range(7)], D)); S = R @ R.T; e, V = np.linalg.eigh(S); k = e > 1e-11 * e[-1]; x = r.normal(size=len(ix)); q = V[:, k]
        for _ in range(3): x = x - R.T @ (q @ ((q.T @ (R @ x)) / e[k]))
        return ix, x / np.linalg.norm(x), float(abs(R @ x).max() / np.linalg.norm(x))
def table(s, t, b1, b2, ix, lam):
    """ten x bar x bar"""
    (i1, T), (ib, X), (ic, Y) = t, b1, b2; o = np.zeros((len(T), len(X), len(Y))); mon = [m for _, m in i1]; A = {}
    for (i, m), a in ib.items():
        for (j, n), b in ic.items():
            if i == j: continue
            k = (min(i, j), max(i, j)); g = 1 if i < j else -1; mn = add(m, n); v = A.setdefault((k, mn), np.array([lam[ix[k, add(mn, q)]] for q in mon])); o += g * np.einsum("t,x,y->txy", T @ v, X[:, a], Y[:, b])
    return o
def one(sup, seed, spread=0., down=True):
    r = np.random.default_rng(seed); sc = np.exp(spread * r.normal(size=6)); F = {m: r.normal() * np.prod(sc[1:] ** np.array(m)) for m in SUP[sup]}; s = M(F, r); t = {c: s.tens(c) for c in range(3)}; U = np.array([[sum(a * b * s.F.get(add(m, n), 0) for (_, m), a in zip(t[2][0], x) for (_, n), b in zip(t[1][0], y)) for y in t[1][1]] for x in t[2][1]]); o = dict(seed=seed, spread=spread, n=[len(t[c][1]) for c in range(3)], err=s.err, up=np.linalg.svd(U, compute_uv=False).tolist())
    if down:
        b0, b1 = s.bars(0), s.bars(1); ix, lam, res = s.top(0, r); Qd = table(s, t[2], b1, b0, ix, lam); eL = table(s, t[0], b0, b0, ix, lam); A = Qd.reshape(-1, Qd.shape[2]); _, S, V = np.linalg.svd(A); x, Wl = V[0], V[1:]; dn = Qd @ x; lp = np.einsum("eab,a,mb->em", eL, x, Wl); uu, _, _ = np.linalg.svd(U); ud, _, _ = np.linalg.svd(dn); o.update(bars=[len(b0[1]), len(b1[1])], residual=res, span=(S / S[0]).tolist(), eWW=float(abs(np.einsum("eab,ma,nb->emn", eL, Wl, Wl)).max() / abs(eL).max()), down=np.linalg.svd(dn, compute_uv=False).tolist(), lepton=np.linalg.svd(lp, compute_uv=False).tolist(), ckm=np.abs(uu.T @ ud).tolist())
    return o
if __name__ == "__main__":
    import time
    sup, part, n, sp = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); o = []
    for k in range(n):
        t0 = time.time(); x = one(sup, 1000 * part + k, sp); o.append(x); f = lambda v: [float("%.2g" % (a / v[0])) for a in v]; print(x["n"], x["bars"], "up", f(x["up"]), "down", f(x["down"]), "lep", f(x["lepton"]), "span", f(x["span"]), "eWW %.1e" % x["eWW"], "Vcb %.2f Vtb %.2f" % (x["ckm"][1][0], x["ckm"][0][0]), "res %.0e %.0f s" % (x["residual"], time.time() - t0), flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/size_%d_%g_%d.json" % (sup, sp, part), "w"))

