"""Pass 13209 T (tool): sample points of the space, repaired.  the solver of 13205 cuts the space with random planes and finds 9 points per plane; for these special cubics some roots were inaccurate and the last polish moved them off their plane.
 repair: eliminate one unknown with the resultant at 9 + 1 places, roots of the degree 9 polynomial, polish INSIDE the plane, check 9 different points."""
import itertools
import numpy as np
import toe_pass13205_ruler as G
import toe_pass13206_shape as H
ev = lambda f, z: sum(a * np.prod([z[..., i] ** k for i, k in enumerate(m) if k], axis=0) for m, a in f.items())
def plane(p, B, r):
    """points of the two cubics in the planes x -> x.B  (n,3,6)"""
    n = len(B); M3 = [m for m in itertools.product(range(4), repeat=3) if sum(m) == 3]; t = np.exp(2j * np.pi * np.arange(40)[:, None] * np.array([[1, 7, 17]]) / 40); V = np.array([[np.prod(x ** np.array(m)) for m in M3] for x in t]); iV = np.linalg.pinv(V); U = np.linalg.qr(r.normal(size=(n, 3, 3)) + 1j * r.normal(size=(n, 3, 3)))[0]; B = U @ np.linalg.qr(B.transpose(0, 2, 1))[0].transpose(0, 2, 1); c = np.stack([ev(f, np.einsum("ta,nai->nti", t, B)) @ iV.T for f in p], 1)          # (n,2,10)
    y = np.exp(2j * np.pi * np.arange(10) / 10); S = np.zeros((n, 10, 6, 6), complex)          # Sylvester in x0, x2 = 1, x1 = y
    for a in (0, 1):
        for (i, j, k), q in zip(M3, c[:, a].T):
            for s in range(3): S[:, :, 3 * a + s, s + 3 - i] += q[:, None] * y ** j
    R = np.linalg.det(S); co = np.fft.fft(R, axis=1) / 10; out = np.zeros((n, 9, 3), complex)
    Cm = np.zeros((n, 9, 9), complex); Cm[:, np.arange(8) + 1, np.arange(8)] = 1; Cm[:, :, 8] = -co[:, :9] / co[:, 9:]; x1 = np.linalg.eigvals(Cm); S = np.zeros((n, 9, 6, 6), complex)
    for a in (0, 1):
        for (i, j, k), q in zip(M3, c[:, a].T):
            for s in range(3): S[:, :, 3 * a + s, s + 3 - i] += q[:, None] * x1 ** j
    v = np.linalg.svd(S)[2][:, :, -1].conj(); x = np.stack([v[..., 4] / v[..., 5], x1, np.ones_like(x1)], -1); E = np.array(M3)
    for _ in range(8):
        x = x / np.linalg.norm(x, axis=-1)[..., None]; P = np.prod(x[:, :, None, :] ** E, -1); F = np.einsum("nac,nkc->nka", c, P); D = np.stack([np.einsum("nac,nkc->nka", c, E[:, i] * np.prod(x[:, :, None, :] ** np.maximum(E - np.eye(3, dtype=int)[i], 0), -1)) for i in range(3)], -1); Dh = D.conj().transpose(0, 1, 3, 2); x = x - np.einsum("nkia,nka->nki", Dh @ np.linalg.inv(D @ Dh), F)
    x = x / np.linalg.norm(x, axis=-1)[..., None]; o = abs(np.einsum("nki,nli->nkl", x.conj(), x)) - 2 * np.eye(9); return np.einsum("nka,nai->nki", x, B), o.max(-1)
def points(p, n, r):
    B = r.normal(size=(n, 3, 6)) + 1j * r.normal(size=(n, 3, 6)); z, o = plane(p, B, r); good = (o < 1 - 1e-9).all(1); z = z[good].reshape(-1, 6); z = z / np.linalg.norm(z, axis=1)[:, None]; g = H.grads(p, z); res = np.abs(np.stack([ev(f, z) for f in p], 1)).max(1); w = 1 / abs(np.linalg.det(g @ g.conj().transpose(0, 2, 1))); k = res < 1e-9; return z[k], w[k] / w[k].mean(), good.mean()
if __name__ == "__main__":
    import json
    import toe_pass13208_refit as R
    C = R.C; out = {}
    for name in ("2_1", "0_2", "old"):
        if name == "old": M = R.L.Y.best()
        else: b = json.load(open("../data/toe_pass13208_refit_%s.json" % name)); M = C.member(np.array(b["power"]), np.array(b["dice"]))
        r = np.random.default_rng(3); n = 60; B = r.normal(size=(n, 3, 6)) + 1j * r.normal(size=(n, 3, 6)); z0, w0, k0 = G.points(M.p, n, np.random.default_rng(3)); z1, w1, k1 = points(M.p, n, np.random.default_rng(3)); q = np.linalg.qr(B.transpose(0, 2, 1))[0]; off = np.array([min(np.linalg.norm(z - Q @ (Q.conj().T @ z)) for Q in q) for z in z0]); o = abs(z0.conj() @ z0.T) - 2 * np.eye(len(z0)); T = C.tables(M); x = {}; old = G.points
        try:
            for a, f in (("before", old), ("after", points)): G.points = f; x[a] = [R.num(T, R.whites(M, T, 60, s, 0)) for s in (3, 21)]
        finally: G.points = old
        out[name] = dict(off_plane=float((off > 1e-6).mean()), double=float((o.max(1) > 1 - 1e-9).mean()), good_planes=float(k1), before=[{k: float(v) for k, v in y.items()} for y in x["before"]], after=[{k: float(v) for k, v in y.items()} for y in x["after"]], worst={a: [R.worst(y) for y in v] for a, v in x.items()}); print(name, {k: out[name][k] for k in ("off_plane", "double", "good_planes", "worst")}, {k: "%.2g > %.2g" % (x["before"][0][k], x["after"][0][k]) for k in R.K}, flush=True)
    json.dump(out, open("../data/toe_pass13209_points.json", "w"), indent=1)
