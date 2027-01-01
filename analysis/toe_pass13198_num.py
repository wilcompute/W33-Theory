"""Pass 13198 D: physical size of the top, bottom and tau couplings by direct integration over the hidden space.
 V = ker f / im g inside B = O^5 + O(2).  e = f#/(f f#),  beta = P dbar e (a (0,1) form with values in V(-3)).
   family p (cubic):        nu = beta p                          (class of H1(V))
   Higgs w (ker f)(3):      eta = beta ^ P w                     (class of H1(wedge2 V))
 both are made harmonic by subtracting dbar of smooth sections (least squares).  coupling = int nu ^ nu' ^ eta ^ Omega.  constant unit modes would give y = g.
 metric on X: Fubini Study, rescaled point by point to the exact volume form |Omega|^2.  metric on V: from a diagonal metric on B, rescaled to constant determinant, parameters chosen to make the field strength as harmonic as possible."""
import itertools, json, sys, time
import numpy as np
import toe_pass13194_four as F
MO = F.MO; w5 = F.w
def polys(ms, z): return np.stack([np.prod(z ** np.array(m), axis=1) for m in ms], 1)
def dpolys(ms, z):                                                         # N x n x 5
    o = np.zeros((len(z), len(ms), 5), complex)
    for j, m in enumerate(ms):
        for i in range(5):
            if m[i]: k = list(m); k[i] -= 1; o[:, j, i] = m[i] * np.prod(z ** np.array(k), axis=1)
    return o
class Poly:
    def __init__(s, d): s.m = list(d); s.c = np.array([d[m] for m in s.m])
    def __call__(s, z): return polys(s.m, z) @ s.c
    def d(s, z): return np.einsum("njk,j->nk", dpolys(s.m, z), s.c)
def model(seed, sh=1, drop=((1, 3), (0, 2, 0, 0, 0), (0, 0, 0, 1, 2)), spread=1.0):
    r = np.random.default_rng(seed); G = lambda: complex(r.normal(), r.normal()) / 2 ** .5; A = {}
    for i, k in itertools.combinations(range(5), 2):
        A[i, k] = {m: G() for m in MO[2] if m[0] == 0 and w5(m) == (sh - i - k) % 5}
    if drop: A[drop[0]].pop(drop[1])
    f = [{} for _ in range(5)]
    def put(i, k, a, s):
        for m, v in a.items(): t = F.add(m, tuple(int(q == k) for q in range(5))); f[i][t] = f[i].get(t, 0) + s * v
    if drop:                                                               # f_0 = sum A_0k x_k : remove one monomial from the sum
        t = drop[2]
        for k in range(1, 5):
            m = list(t); m[k] -= 1
            if m[k] >= 0: A[0, k].pop(tuple(m), None)
    for (i, k), a in A.items(): put(i, k, a, 1); put(k, i, a, -1)
    Q = {m: G() * (1 if max(m) < 5 else 1) for m in MO[5] if w5(m) == 0}; return [Poly(x) for x in f], Poly(Q)
def points(Q, n, r):
    o = []
    while len(o) * 5 < n:
        a, b = r.normal(size=(2, 5)) + 1j * r.normal(size=(2, 5)); t = np.exp(2j * np.pi * np.arange(6) / 6); v = np.array([Q((a + x * b)[None])[0] for x in t]); c = np.fft.fft(v) / 6; o.append([a + x * b for x in np.roots(c[::-1])])
    z = np.concatenate(o); return z / np.linalg.norm(z, axis=1)[:, None]
class Geo:
    def __init__(s, f, Q, n, seed, k=None, sh=1):
        s.f, s.Q, s.sh = f, Q, sh; r = np.random.default_rng(seed); z = s.z = points(Q, n, r); N = len(z); dQ = Q.d(z); nQ = np.linalg.norm(dQ, axis=1); s.W = nQ ** -2.; s.W /= s.W.mean(); nn = dQ.conj() / nQ[:, None]
        q = np.linalg.svd(np.stack([z.conj(), nn.conj()], 1))[2][:, 2:].conj(); d = np.linalg.det(np.concatenate([z[:, None], nn[:, None], q], 1)); q[:, 0] /= d[:, None]; s.e = q     # orthonormal tangent frame, det 1
        s.fv = np.concatenate([np.stack([p(z) for p in f], 1), z[:, :1]], 1); df = np.stack([p.d(z) for p in f], 1); dl = np.zeros((N, 1, 5), complex); dl[:, 0, 0] = 1; s.df = np.einsum("nij,naj->nai", np.concatenate([df, dl], 1), s.e)    # along e_a
        s.g = np.concatenate([z, 0 * z[:, :1]], 1); s.dg = np.concatenate([s.e, 0 * s.e[:, :, :1]], 2); s.setk(np.ones(6) if k is None else np.array(k))
    def setk(s, k):
        s.k = k; h = np.sqrt(k); f, g = s.fv / h, s.g * h; s.h = h; n2 = (abs(f) ** 2).sum(1); g2 = (abs(g) ** 2).sum(1); A = np.stack([f, g.conj()], 1); E = np.linalg.svd(A)[2][:, 2:].conj(); s.E = np.transpose(E, (0, 2, 1))       # N x 6 x 4 orthonormal in sqrt(h) b
        eo = f.conj() / n2[:, None]; M = np.concatenate([g[:, :, None], s.E, eo[:, :, None]], 2); tau = np.linalg.det(M); s.rho = abs(tau) / abs(tau).mean(); s.ph = tau / abs(tau); dfo = s.df / h
        s.beta = np.einsum("nia,nbi->nba", s.E.conj(), dfo.conj()) / n2[:, None, None]; s.beta_n = s.beta * np.sqrt(n2)[:, None, None]      # second fundamental form with unit C direction
        s.gam = np.einsum("nia,nbi->nba", s.E.conj(), s.dg * h) / np.sqrt(g2)[:, None, None]; s.fo = f
        K = np.zeros((len(f), 4, 4), complex); x = s.E[:, 5]; K += 2 * 3 * np.einsum("na,nb->nab", x.conj(), x); K -= np.einsum("nca,ncb->nab", s.beta_n, s.beta_n.conj()); K += np.einsum("nca,ncb->nab", s.gam, s.gam.conj()); s.K = K - np.trace(K, axis1=1, axis2=2)[:, None, None] * np.eye(4) / 4
    def defect(s): return float((s.W ** (1 / 3) * (abs(s.K) ** 2).sum((1, 2))).mean())
    # smooth sections b of B: holomorphic monomial of degree d + j times conjugate monomial of degree j
    def sections(s, ch, j):
        o = []
        for i in range(6):
            sh = (s.sh - i) % 5 if i < 5 else 0
            for r in MO[j]:
                for p in MO[(0 if i < 5 else 2) + j]:
                    if (w5(p) - w5(r) + sh - ch) % 5 == 0: o.append((i, p, r))
        return o
    def family(s, ch, j, ms):
        z = s.z; S = s.sections(ch, j); w = np.sqrt(s.W ** (2 / 3) * s.rho ** .5)[:, None, None]; cols = []
        P = {d: dict(zip(MO[d], polys(MO[d], z).T)) for d in (j, j + 2)}; D = dict(zip(MO[j], np.einsum("njk,nak->jna", dpolys(MO[j], z), s.e))); bE = s.E.conj() * s.h[None, :, None]
        for i, p, r in S: b = P[sum(p)][p] * P[j][r].conj(); cols.append(w * (-s.beta * (b * s.fv[:, i])[:, None, None] + (P[sum(p)][p][:, None] * D[r].conj())[:, :, None] * bE[:, i][:, None, :]))
        R = [w * s.beta * np.prod(z ** np.array(m), axis=1)[:, None, None] for m in ms]; return proj(np.array(cols), np.array(R), len(z))
    def higgs(s, ch, j):
        z = s.z; W = kernel(s, ch); w = np.sqrt(s.W ** (2 / 3) * s.rho)[:, None, None]; pr = s.pr = list(itertools.combinations(range(4), 2)); wed = lambda a, b: np.stack([a[..., p] * b[..., q] - a[..., q] * b[..., p] for p, q in pr], -1); bE = s.E.conj() * s.h[None, :, None]; cols = []
        sh = [(s.sh - i) % 5 for i in range(5)] + [0]; dg = [0] * 5 + [2]; P = {}
        for d in range(j, j + 5): P[d] = dict(zip(MO[d], polys(MO[d], z).T)) if d in MO else None
        D = dict(zip(MO[j], np.einsum("njk,nak->jna", dpolys(MO[j], z), s.e)))
        for i, k in itertools.combinations(range(6), 2):
            E2 = wed(bE[:, i], bE[:, k]); bi, bk = wed(s.beta, bE[:, k][:, None]), wed(s.beta, bE[:, i][:, None]); con = -(s.fv[:, i][:, None, None] * bi - s.fv[:, k][:, None, None] * bk)
            for r in MO[j]:
                for p in MO[dg[i] + dg[k] + j]:
                    if (w5(p) - w5(r) + sh[i] + sh[k] - ch) % 5 == 0: cols.append(w * ((P[sum(p)][p] * P[j][r].conj())[:, None, None] * con + (P[sum(p)][p][:, None] * D[r].conj())[:, :, None] * E2[:, None, :]))
        Wv = [sum((Wi[t](z))[:, None] * bE[:, t] for t in range(6) if Wi[t]) for Wi in W]; R = [w * wed(s.beta, v[:, None]) for v in Wv]; return proj(np.array(cols), np.array(R), len(z))
    def couple(s, n1, n2, et):
        """unweighted integrand from weighted modes: nu had sqrt(W^(2/3) rho^(1/2)), eta sqrt(W^(2/3) rho)"""
        o = 0; sg = lambda p: np.linalg.det(np.eye(len(p))[list(p)])
        for a, b, c in itertools.permutations(range(3)):
            for l, (p, q) in enumerate(s.pr):
                u, v = [x for x in range(4) if x not in (p, q)]; t = sg((u, v, p, q)); o = o + sg((a, b, c)) * t * (n1[:, :, a, u][:, None] * n2[:, :, b, v][None] - n1[:, :, a, v][:, None] * n2[:, :, b, u][None]) * et[None, None, :, c, l]
        return (o * s.ph * s.W ** (.5 - 1)).mean(-1)                       # W^(1/2) Omega, three weights W^(1/3) each removed
def kernel(s, ch):
    un = [(i, m) for i in range(6) for m in MO[3 if i < 5 else 5] if (w5(m) + ((s.sh - i) % 5 if i < 5 else 0) - ch) % 5 == 0] + [("Q", m) for m in MO[1] if w5(m) == ch % 5]; T = {m: n for n, m in enumerate(m for m in MO[6] if w5(m) == ch % 5)}; A = np.zeros((len(T), len(un)), complex)
    for c, (i, m) in enumerate(un):
        for k, v in (zip(s.f[i].m, s.f[i].c) if i != "Q" and i < 5 else ([((1, 0, 0, 0, 0), 1)] if i == 5 else zip(s.Q.m, s.Q.c))): A[T[F.add(m, k)], c] += v
    U, S, Vh = np.linalg.svd(A); rk = (S > 1e-9 * S[0]).sum(); s.rank = (rk, S[rk - 1] / S[0]); o = []
    for v in Vh[rk:].conj():
        d = [{} for _ in range(6)]
        for (i, m), x in zip(un, v):
            if i != "Q": d[i][m] = x
        o.append([Poly(x) if x else None for x in d])
    return o
def proj(C, R, N):
    """remove the exact part: returns residual modes (weighted), Gram before and after"""
    c, r = C.reshape(len(C), -1) / N ** .5, R.reshape(len(R), -1) / N ** .5; G = c.conj() @ c.T; t = np.sqrt(np.real(np.diag(G))) + 1e-300; G = G / t / t[:, None]; B = (c.conj() @ r.T) / t[:, None]; L, U = np.linalg.eigh(G); k = L > 1e-10 * L[-1]; X = (U[:, k] / L[k]) @ (U[:, k].conj().T @ B); r2 = r - (X / t[:, None]).T @ c; return (r2 * N ** .5).reshape(R.shape), r.conj() @ r.T, r2.conj() @ r2.T
def tune(g, it=40):
    from scipy.optimize import minimize
    f = lambda x: (g.setk(np.exp(np.r_[x, 0])), g.defect())[1]; o = minimize(f, np.zeros(5), method="Nelder-Mead", options=dict(maxiter=it * 5, xatol=.02, fatol=1e-3)); g.setk(np.exp(np.r_[o.x, 0])); return o.x, o.fun
def norm(G): L, U = np.linalg.eigh(G); return L, U
def run(seed, n=2000, j=1, jh=1, mseed=0, a=4, h=1, tunek=True, sh=1, drop=True):
    f, Q = model(seed, sh=sh, **({} if drop else dict(drop=None))); g = Geo(f, Q, n, 50 + mseed, sh=sh); d0 = g.defect(); k = tune(g)[0].tolist() if tunek else None; d1 = g.defect(); q = dict(Q=a, u=h - a, d=-h - a, e=3 * a - h, L=-3 * a, N=h + 3 * a); M = {}; out = dict(seed=seed, n=len(g.z), j=j, jh=jh, k=k, defect=[d0, d1])
    for nm, c in q.items():
        ms = [m for m in MO[3] if m[0] == 0 and w5(m) == (c + sh) % 5]; r, G0, G = g.family(c + sh, j, ms); L, U = norm(G); X = U[:, -3:] / np.sqrt(L[-3:]); M[nm] = np.einsum("mi,mnab->inab", X, r); out["gram_" + nm] = (L[-5:] / L[-1]).tolist()
    V = 1.; res = {}
    for nm, x, y, H in (("up", "Q", "u", h), ("down", "Q", "d", -h), ("lepton", "L", "e", -h), ("neutrino", "L", "N", h)):
        key = ("H", H)
        if key not in res: r, G0, G = g.higgs(HC(g, H), jh); L, U = norm(G); res[key] = np.einsum("m,mnab->nab", U[:, -1] / np.sqrt(L[-1]), r)[None]; out["higgs_gram_%d" % H] = (L[-4:] / L[-1]).tolist()
        y_ = g.couple(M[x], M[y], res[key][0]); res[nm] = y_; U, S, Vh = np.linalg.svd(y_); out[nm] = S.tolist(); res[nm + "_U"] = U
    out["ckm"] = np.abs(res["up_U"].conj().T @ res["down_U"])[0].tolist(); return out, res
def HC(g, H):
    """monomial charge of w for the Higgs that couples to total family charge H:  p q w must be neutral with the determinant.  p, q: charge + sh; determinant: w(p) + w(q) + ch = - sh, so ch = -H + 2 sh"""
    return (-H + 2 * g.sh) % 5
if __name__ == "__main__":
    t = time.time(); o, r = run(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])); print(json.dumps({k: (np.round(v, 4).tolist() if isinstance(v, list) else v) for k, v in o.items()})); print(round(time.time() - t, 1))
