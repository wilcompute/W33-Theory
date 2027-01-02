"""Pass 13209 A: the mixing of the superpartners from the lengths of the waves.
 if a modulus t of the space or field carries the breaking (F term), the scalar mass table is   m^2 = m0^2 (1) - |F|^2 R,   R = G^-1/2 ( d dbar G - dG G^-1 dbarG ) G^-1/2 ,   G(t) = table of the lengths of the waves (Kaplunovsky Louis, Brignole Ibanez Munoz).
 the size modulus T only rescales all lengths: no mixing.  shape and field moduli do mix.   which modulus breaks is unknown: random directions are used.   |F| is unknown: only the ratio of the mixing of fives and tens, and the patterns, are results.
 needed: waves that depend holomorphically on t.  tens: fixed polynomials.  fives: corrected by solving f.u = cubics with a fixed set of unknowns (a rational function of t).  derivatives by five points t = 0, h, -h, ih, -ih with the same plane sections."""
import sys, json, time
import numpy as np
import scipy.linalg as sl
import toe_pass13208_refit as R
import toe_pass13209_points as PT
A, C, Z = R.A, R.C, R.C.Z; A.H.G.points = PT.points
RANK = []
def harmonic(R, B):
    """as in toe_pass13207_fibre.py, but dependent helper functions are dropped (there QR kept arbitrary directions for them)"""
    e, V = np.linalg.eigh(B.conj() @ B.T); k = e > CUT * e[-1]; RANK.append((int(k.sum()), len(e), float(e[k][0] / e[-1]), float(e[~k][-1] / e[-1]) if (~k).any() else 0.)); q = B.T @ (V[:, k] / np.sqrt(e[k])); q = B.T @ (V[:, k] / np.sqrt(e[k])); c = R @ q.conj(); return R - c @ q.T
CUT = 1e-7; OLD = A.harmonic; A.harmonic = harmonic
class Carry:
    """the points of the unchanged space, moved with the space along its normals, with the change of volume"""
    def __init__(s): s.z = None
    def near(s, p, z):
        for _ in range(7): g = A.H.grads(p, z); f = np.stack([A.ev(q, z) for q in p], 1); h = g.conj().transpose(0, 2, 1); z = z - np.einsum("nia,na->ni", h @ np.linalg.inv(g @ h), f); z = z / np.linalg.norm(z, axis=1)[:, None]
        return z
    def tangent(s, p, z): return np.linalg.svd(np.concatenate([z.conj()[:, None], A.H.grads(p, z)], 1))[2][:, 3:].conj().transpose(0, 2, 1)
    def __call__(s, p, n, r):
        if s.z is None: s.z, _, _ = PT.points(p, n, r); s.p = p; s.T = s.tangent(p, s.z)
        z = s.near(p, s.z); T = s.tangent(p, z); e = 1e-5; J = []
        for i in range(3):
            for a in (1, 1j):
                y = [s.near(p, s.near(s.p, s.z + k * e * a * s.T[:, :, i])) for k in (1, -1)]; y = [x / np.einsum("ni,ni->n", z.conj(), x)[:, None] for x in y]; d = np.einsum("nia,ni->na", T.conj(), (y[0] - y[1]) / 2 / e); J += [np.concatenate([d.real, d.imag], 1)]
        J = abs(np.linalg.det(np.stack(J, 1))); g = A.H.grads(p, z); w = J / abs(np.linalg.det(g @ g.conj().transpose(0, 2, 1))); return z, w / w.mean(), 1.
class Hol:
    def __init__(s): s.T, s.i, s.first = [], 0, True
    def __call__(s, M, *k):
        B = C.NULL(M, *k); n = B.shape
        if 0 in n: return B
        if s.first: B0 = C.steady(M, *k); O = C.OM[n]; s.T.append(B0 @ O.T); return B0
        O = C.OM[n]; T = s.T[s.i]; s.i += 1; return T @ np.linalg.solve(B @ O.T, B)
def build(H, u, g):
    H.i = 0; c = g; Z.null = H
    try: return Z.M({m: c[i] * 10 ** a for i, (m, a) in enumerate(zip(C.FIX + C.OPT, u))}, C.Dice(c[7:]))
    finally: Z.null = C.NULL; H.first = False
def closed(s, c):
    ix = s.sp(s.BC, c); i2 = s.sp([("cc", 4, 2 * s.ga)], c); M = np.zeros((len(ix), len(i2)), complex)
    for (j, m), i in ix.items():
        for k, a in s.f[j].items(): M[i, i2["cc", Z.add(k, m)]] += a
    return ix, np.concatenate([M, np.array(s.rel([("cc", 4, 2 * s.ga)], c, i2, [], {}))]).T
class Five:
    def __init__(s, M, c, X):
        ix, K = closed(M, c); n = len(ix)
        if c == 0:          # leptons: representative with f.u = 0 on the whole surrounding space, kept so
            E = np.array(M.rel([(6, 3, M.sb[6] + M.ga)], 0, ix, [], {})); Q = K[:, :n]; X = X + (E.T @ np.linalg.lstsq(Q @ E.T, -Q @ X.T, rcond=None)[0]).T if len(E) else X; s.lift = float(abs(Q @ X.T).max()); K = Q; n = K.shape[1]
        w = np.linalg.lstsq(K[:, n:], -K[:, :n] @ X.T, rcond=None)[0] if K.shape[1] > n else np.zeros((0, len(X))); s.y = np.concatenate([X.T, w]); s.c = c; assert abs(K @ s.y).max() < 1e-7 * abs(K).max(); r = np.linalg.matrix_rank(K, tol=1e-9 * np.linalg.norm(K, 2)); s.P = sl.qr(K, pivoting=True, mode="r")[1][:r]; s.Q = sl.qr(K[:, s.P].T, pivoting=True, mode="r")[1][:r]; s.n = n
    def at(s, M): ix, K = closed(M, s.c); K = K[:, :len(ix)] if s.c == 0 else K; y = s.y.copy(); y[s.P] -= np.linalg.solve(K[np.ix_(s.Q, s.P)], (K @ s.y)[s.Q]); s.res = float(abs(K @ y).max() / abs(K).max()); return ix, y[:s.n].T
def grams(M, X, F, n, sd):
    s = A.Space(M, n, sd); o = {}
    for c in range(3): o["t%d" % c] = A.gram(A.harmonic(*A.tens(s, c, M.sp([("c", 2, M.ga)], c), X[c])))
    for c in (0, 1): ix, x = F[c].at(M); o["b%d" % c] = A.gram(A.harmonic(*A.fives(s, c, ix, x)))
    return o
def curvature(G, h):
    """G: lengths at 0, h, -h, ih, -ih (gram = conj(R) R^T: holomorphic in the second index)"""
    d1, d2 = (G[1] - G[2]) / 2 / h, (G[3] - G[4]) / 2 / h; d, db = (d1 - 1j * d2) / 2, (d1 + 1j * d2) / 2; L = (sum(G[1:]) - 4 * G[0]) / 4 / h ** 2; i = np.linalg.inv(G[0]); w = A.white(G[0]); a, b = (d, db) if np.linalg.norm(d - db.conj().T) < 1e9 else (d, db); return w.conj() @ (L - db @ i @ d) @ w.T, w.conj() @ (L - d @ i @ db) @ w.T
def less(x): x = (x + x.conj().T) / 2; return x - np.eye(3) * np.trace(x) / 3
if __name__ == "__main__":
    sd, n, h = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); b = json.load(open("../data/toe_pass13208_refit_%s.json" % (sys.argv[4] if len(sys.argv) > 4 else "2_1"))); u, g = np.array(b["power"]), np.array(b["dice"]); g = g[:400] + 1j * g[400:]; H = Hol(); M = build(H, u, g); T = C.tables(M); X = {c: M.tens(c)[1] for c in range(3)}; F = {c: Five(M, c, (T["V"][1:] @ M.bars(0)[1]) if c == 0 else M.bars(1)[1]) for c in (0, 1)}; r = np.random.default_rng(sd); v = np.zeros(400, complex); kind = ("all", "shape", "field")[sd % 3]; q = r.normal(size=97) + 1j * r.normal(size=97); q[:7] *= abs(g[:7]); q[7:] *= kind != "shape"; q[:7] *= kind != "field"; v[:97] = q / np.sqrt(2); A.H.G.points = Carry(); t0 = time.time(); S = []; res = []
    for t in (0, h, -h, 1j * h, -1j * h): S.append(grams(build(H, u, g + t * v), X, F, n, 3)); res.append(max(F[0].res, F[1].res))
    o = dict(seed=sd, kind=kind, h=h, n=n, res=max(res), R={}, G0={})
    for a in S[0]:
        x, y = (less(z) for z in curvature([s[a] for s in S], h)); o["R"][a] = [[float(z.real), float(z.imag)] for z in y.ravel()]; o["G0"][a] = [[float(z.real), float(z.imag)] for z in S[0][a].ravel()]; o.setdefault("size", {})[a] = float(np.linalg.norm(y)); o.setdefault("other", {})[a] = float(np.linalg.norm(x))
    print(sd, kind, "h", h, "res %.0e" % max(res), {a: "%.3g (%.3g)" % (o["size"][a], o["other"][a]) for a in o["size"]}, round(time.time() - t0), "s", flush=True); json.dump(o, open("../data/toe_pass13209_mixing_%d_%d_%s.json" % (sd, n, h), "w"))
