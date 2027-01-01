"""Pass 13200 G: the new class N (shift 1, h 4, a 1, five missing terms, one small term eps).  exact checks mod p (smooth, stable, spectrum, tables, proton) and physical sizes with the fitted metrics of pass 13199."""
import itertools, json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13198_num as N
import toe_pass13198_texture as X
import toe_pass13199_metric as T
import toe_pass13199_proton as L
import toe_pass13200_parity as A
import toe_pass13200_slope as Z
SMALL = Z.ZERO[1]; FIVE = [t for t in Z.ZERO if t != SMALL]; P = H.P
def stable(r):
    """Hoppe test of the parallel exchange_connection_20270101/stability.py, mod p: 5 independent cubics and 20 independent syzygy columns"""
    f = [r.c[i] for i in range(5)]; f = f[:4] + [f[4]]; T3 = [m for m in F.MO[3] if m[0] == 0]; ix = {m: i for i, m in enumerate(T3)}; V = np.zeros((5, len(T3)), np.int64)
    for i, g in enumerate(f):
        for m, v in g.items(): V[i, ix[m]] = v % P
    R = []
    for i, j in itertools.combinations(range(5), 2): c = np.zeros((5, len(T3)), np.int64); c[i] = V[j]; c[j] = -V[i] % P; R.append(c.ravel())
    for m in [m for m in F.MO[2] if m[0] == 0]:
        c = np.zeros((5, len(T3)), np.int64)
        for k in range(1, 5): c[k - 1, ix[F.add(m, tuple(int(q == k) for q in range(5)))]] = 1
        R.append(c.ravel())
    return F.rank(V), F.rank(np.array(R)), len(R)
def exact(seed):
    r = X.build(1, set(FIVE), seed); x = A.study(r, 1, 4); T_ = {k: v[:, :, 0] for k, v in H.tables(r, 1, 4).items()}; q = L.tensors(r, 1, 4)["QQQ"]; k = F.null(T_["up"], 3); I = np.eye(3, dtype=np.int64); con = lambda a, b, c: F.rank(np.array((np.einsum("ijkn,ai,bj,ck->abcn", *[v.astype(object) for v in (q, a, b, c)]) % P).reshape(-1, q.shape[-1]), np.int64))
    return dict(seed=seed, smooth=not sum(r.dims(7)), families=r.dims(3), higgs=H.spectrum(r)["higgs"], stable=stable(r), tables=x["tables"], couplings={k_: x[k_]["all"] for k_ in A.OPS}, QQQL_by_heavy=dict(none=con(k, k, k), one=[con(I, k, k), con(k, I, k)], two=con(I, I, k)))
SECOND = ('A', (2, 4), (0, 1, 0, 0, 1))
def model(seed, eps, delta=1.):
    C, Q = Z.coefs(seed)
    for t in FIVE: C[t] = 0
    C[SMALL] *= eps; C[SECOND] *= delta; return [N.Poly(g) for g in ({m: v for m, v in c.items() if v} for c in cub(C))], N.Poly({**Q, (5, 0, 0, 0, 0): 1.}), C
def cub(C): f = Z.cubics(C); return f
def sizes(g, a=1, h=4):
    """like metric.sizes, but the exact pattern may have any rank"""
    q = A.charges(a, h); M = {}; o = {}; U0 = {}; hg = {}
    for nm, c in q.items():
        if nm == "N": continue
        ms = [m for m in F.MO[3] if m[0] == 0 and F.w(m) == (c + g.sh) % 5]; r, G0, G = g.family(c + g.sh, 1, ms); l, U = np.linalg.eigh(G); M[nm] = (ms, r, U[:, -3:] / np.sqrt(l[-3:]))
    for nm, x, y, H_ in (("up", "Q", "u", h), ("down", "Q", "d", -h), ("lepton", "L", "e", -h)):
        if H_ not in hg: r, G0, G = g.higgs(N.HC(g, H_), 1); l, U = np.linalg.eigh(G); hg[H_] = np.einsum("m,mnab->nab", U[:, -1] / np.sqrt(l[-1]), r)
        Y = g.couple(M[x][1], M[y][1], hg[H_]); ix, fn = T.functional(g, H_ + 2 * g.sh); E = np.array([[fn[0][ix[F.add(p, t)]] for t in M[y][0]] for p in M[x][0]]); c = (E.conj() * Y).sum() / (abs(E) ** 2).sum(); u, s, v = np.linalg.svd(M[x][2].T @ (c * E) @ M[y][2]); o[nm] = s.tolist(); o[nm + "_misfit"] = float(np.linalg.norm(Y - c * E) / np.linalg.norm(Y)); U0[nm] = u
    V = abs(U0["down"].conj().T @ U0["up"][:, 0]); o["Vts_Vtd"] = [float(V[1]), float(V[2])]; return o
def one(seed, eps, n=3000, mseed=0, delta=1.):
    f, Q, C = model(seed, eps, delta); g = T.make(f, Q, n, 50 + mseed); k = np.exp(np.r_[N.tune(g)[0], 0]); cy = T.CY(4); cy.fit(T.make(f, Q, 6000, 900 + mseed)); b = T.make(f, Q, 4000, 700 + mseed, k=k); b.setk(k); T.put_space(b, cy); b.E0 = b.E; hy = T.HYM(b, 2); hy.fit(b, 8); g.k = k; T.put_space(g, cy); d = T.put_field(g, hy); return dict(seed=seed, mseed=mseed, eps=eps, delta=delta, eps_over_typical=float(abs(C[SMALL])), volume=T.cy_err(cy, g), field=d, **sizes(g))
if __name__ == "__main__":
    if sys.argv[1] == "exact": o = [exact(s) for s in (31, 32, 33)]; [print(x) for x in o]; json.dump(o, open("../data/toe_pass13200_class.json", "w"), indent=1)
    else:
        part = int(sys.argv[2]); o = []
        for s in range(int(sys.argv[3])):
            o.append(json.loads(json.dumps(one(100 + 10 * part + s, .05) if sys.argv[1] == "sizes" else one(100 + 10 * part + s, float(sys.argv[4]), delta=float(sys.argv[5])), default=float))); print({k: (np.round(v, 4).tolist() if isinstance(v, list) else round(v, 3)) for k, v in o[-1].items()}, flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/%s_%d.json" % ("cl" if sys.argv[1] == "sizes" else "de" if sys.argv[1] == "second" else sys.argv[1], part), "w"))
