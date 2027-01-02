"""Pass 13205 G: a better ruler.  lengths of waves are measured ON the hidden space of the member itself, with its own natural volume (holomorphic three form squared), not in the surrounding P5.
 points: a random plane cuts the two cubics in 9 points; such points follow the cube of the Fubini Study form, and each gets the weight |Omega|^2 / omega^3.  the pointwise length of a polynomial of degree d is |P|^2/|z|^(2d).
 still missing for the true answer: the Ricci flat shape inside the pointwise length, and the Yang Mills lengths along the field."""
import sys, json, itertools
import numpy as np
import toe_pass13205_fast as Q
Z = Q.Z
def points(p, n, r):
    """p: two cubics as dicts.  n planes -> (points, weights)"""
    M3 = [m for m in itertools.product(range(4), repeat=3) if sum(m) == 3]; B = r.normal(size=(n, 3, 6)) + 1j * r.normal(size=(n, 3, 6)); t = r.normal(size=(14, 3)) + 1j * r.normal(size=(14, 3)); V = np.array([[np.prod(x ** np.array(m)) for m in M3] for x in t]); iV = np.linalg.pinv(V); ev = lambda f, z: sum(a * np.prod([z[..., i] ** k for i, k in enumerate(m) if k], axis=0) for m, a in f.items())
    c = [ev(f, np.einsum("ta,nai->nti", t, B)) @ iV.T for f in p]; ix = {m: i for i, m in enumerate(M3)}; C = np.zeros((4, n, 6, 6), complex)          # unknown x0 eliminated, x2 = 1, x1 = hidden
    for a, f in enumerate(c):
        for (i, j, k), q in ix.items():
            for s in range(3): C[j][:, 3 * a + s, 3 - i + s] += f[:, q]
    I = np.eye(6); A = np.zeros((n, 18, 18), complex); A[:, :6, 6:12] = I; A[:, 6:12, 12:] = I; L = np.zeros((n, 18, 18), complex); L[:, :12, :12] = np.eye(12); L[:, 12:, 12:] = C[3]; A[:, 12:, :6], A[:, 12:, 6:12], A[:, 12:, 12:] = -C[0], -C[1], -C[2]
    mu, W = np.linalg.eig(np.linalg.solve(L + 1e-14 * np.eye(18), A)); W = W[:, :6]; x0 = W[:, 4] / W[:, 5]; x = np.stack([x0, mu, np.ones_like(mu)], -1); z = np.einsum("nka,nai->nki", x, B).reshape(-1, 6); z = z / np.linalg.norm(z, axis=1)[:, None]; z[~np.isfinite(z).all(1)] = 1.; q = np.abs(np.stack([ev(f, z) for f in p], 1)).max(1).reshape(n, 18); pick = np.argsort(q, 1)[:, :9]; z = z.reshape(n, 18, 6)[np.arange(n)[:, None], pick].reshape(-1, 6)          # 9 true solutions, 9 at infinity
    def grad(f):
        g = np.zeros_like(z)
        for m, a in f.items():
            for i in range(6):
                if m[i]: e = list(m); e[i] -= 1; g[:, i] += a * m[i] * np.prod([z[:, k] ** q for k, q in enumerate(e) if q] or [np.ones(len(z))], axis=0)
        return g
    G = np.stack([grad(f) for f in p], 1)
    for _ in range(6):          # polish
        v = np.stack([ev(f, z) for f in p], 1); H = G.conj().transpose(0, 2, 1); z = z - np.einsum("nia,na->ni", H @ np.linalg.inv(G @ H), v); z /= np.linalg.norm(z, axis=1)[:, None]; G = np.stack([grad(f) for f in p], 1)
    res = np.abs(np.stack([ev(f, z) for f in p], 1)).max(1); w = 1 / np.abs(np.linalg.det(G @ G.conj().transpose(0, 2, 1)))          # |Omega|^2/omega^3 on |z| = 1:  gradients are orthogonal to z there
    k = res < 1e-9; return z[k], w[k] / w[k].mean(), k.mean()
class Gram:
    def __init__(s, z, w): s.z, s.w, s.c = z, w, {}
    def root(s, d, c):
        if (d, c) not in s.c:
            M = Z.MC[d, c]; X = np.stack([np.prod([s.z[:, i] ** k for i, k in enumerate(m) if k] or [np.ones(len(s.z))], axis=0) for m in M], 1); G = ((X.conj() * s.w[:, None]).T @ X).real / len(s.z); e, V = np.linalg.eigh(G); e = np.maximum(e, 1e-9 * e[-1]); s.c[d, c] = ({m: i for i, m in enumerate(M)}, (V * np.sqrt(e)) @ V.T, (V / np.sqrt(e)) @ V.T)
        return s.c[d, c]
    def mats(s, ix, deg):
        """square root of the length matrix on a space with labels (n, monomial)"""
        S, T = np.zeros((len(ix),) * 2), np.zeros((len(ix),) * 2); lab = {}
        for (n, m), i in ix.items(): lab.setdefault((n, sum(m), Z.wt(m)), []).append((m, i))
        for (n, d, c), L in lab.items(): o, A, B = s.root(d, c); p = [o[m] for m, _ in L]; q = [i for _, i in L]; S[np.ix_(q, q)] = A[np.ix_(p, p)]; T[np.ix_(q, q)] = B[np.ix_(p, p)]
        return S, T
class N(Z.M):
    gram = None
    def tens(s, c): G = [("c", 2, s.ga)]; ix = s.sp(G, c); S, T = s.gram.mats(ix, 2); R = np.array(s.rel(G, c, ix, [(j, s.db[j], s.sb[j]) for j in range(7)], {j: [("c", s.f[j])] for j in range(7)})); return ix, Z.null(R @ S) @ T
    def bars(s, c):
        G = s.BC; ix = s.sp(G, c); i2 = s.sp([("cc", 4, 2 * s.ga)], c); S, T = s.gram.mats(ix, 2); I = s.rel([("cc", 4, 2 * s.ga)], c, i2, [], {}); A = np.zeros((len(ix), len(i2)))
        for (j, m), i in ix.items():
            for k, a in s.f[j].items(): A[i, i2["cc", Z.add(k, m)]] += a
        Pc = np.eye(len(i2)); B = Z.rowspace(np.array(I)); Pc -= B.T @ B; cl = Z.null((A @ Pc).T); pr = list(itertools.combinations(range(7), 2))
        R = s.rel(G, c, ix, [((i, j), s.db[i] + s.db[j], s.sb[i] + s.sb[j]) for i, j in pr], {(i, j): [(j, s.f[i]), (i, Z.plus((-1, s.f[j])))] for i, j in pr}) + s.rel([], c, ix, [("a", 1, s.ga)], {"a": [(j, s.g[j]) for j in range(7)]}); E = Z.rowspace(np.array(R) @ S, 1e-10); C = cl @ S; C = C - C @ E.T @ E; C = C - C @ E.T @ E; U, x, V = np.linalg.svd(C, full_matrices=False); n = {0: 4, 1: 3, 2: 4}[c]; s.cut = float(x[n] / x[n - 1]) if len(x) > n else 0.; return ix, V[:n] @ T
def both(w, seed, n=400, full=False):
    """the same member in the old and in the new ruler"""
    old = Q.one(w, seed); keep = Z.M; r2 = np.random.default_rng(seed + 77)
    class P(N):
        def __init__(s, F, r, scale=None): super().__init__(F, r, scale); z, ww, s.ok = points(s.p, n, r2); s.gram = Gram(z, ww); s.eff = float(ww.sum() ** 2 / (ww ** 2).sum()); P.last = s
    km = Q.mass; Z.M = P; Q.mass = lambda s, c: (float("nan"), 0)
    try: new = Q.one(w, seed)
    finally: Z.M = keep; Q.mass = km
    new.update(points=len(P.last.gram.z), ok=float(P.last.ok), effective=P.last.eff, cut=P.last.cut); return old, new
if __name__ == "__main__" and len(sys.argv) > 1:
    part, n = int(sys.argv[1]), int(sys.argv[2]); K = {"one": (1,) * 7, "two": (1, 1 / 30, 100, 1, 1, 100, 1), "A30": (1, 1, 1, 30, 30, 30, 30)}; o = []
    for i in range(n):
        for k, w in K.items():
            try: a, b = both(w, 50000 + 100 * part + i, 400)
            except (ValueError, IndexError): continue
            o.append(dict(knob=k, old=a, new=b)); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/ruler_%d.json" % part, "w"))
    print("done", len(o))
elif __name__ == "__main__":
    import time
    for sd, w in ((1, (1,) * 7), (2, (1, 1 / 30, 100, 1, 1, 100, 1))):
        for n in (300, 1500): t0 = time.time(); a, b = both(w, sd, n); print(n, {k: "%.3g %.3g" % (a[k], b[k]) for k in list(Q.ME) + ["btau", "Vtb"]}, {k: b[k] for k in ("points", "ok", "effective", "span", "cut")}, round(time.time() - t0, 1), flush=True)
