"""Pass 13199 D: better shapes.  (1) Ricci flat metric on the space: algebraic metric log(s* H s), s = all monomials of degree k, H fitted so that the volume form is |Omega|^2 (Gauss Newton).
 (2) metric on the field V: quotient of the N sections of V(3), dual metric G fitted so that the traceless contracted field strength vanishes (Gauss Newton, the field equation).
 (3) couplings: the holomorphic pattern is exact (one functional on degree six), the integral only supplies one common factor c and the lengths of the modes.
 both metrics enter as a change of frame of toe_pass13198_num.Geo.  errors are quoted on points that were not used in the fit."""
import json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13198_num as N
import toe_pass13198_sizes as S
MO, w5 = F.MO, F.w; herm = lambda A: (A + np.conj(np.swapaxes(A, -1, -2))) / 2
def isqrt(G): L, U = np.linalg.eigh(G); return (U / np.sqrt(L)[:, None]) @ np.conj(np.swapaxes(U, 1, 2))
class Herm:
    """block diagonal hermitian matrices as real vectors"""
    def __init__(s, blocks): s.b = blocks; s.n = sum(len(b) ** 2 for b in blocks)
    def quad(s, sg, V, W=None):
        """rows d(sum_r V_r* H V_r)/dH : V is N x r x n"""
        o = []
        for b in s.b: v = V[..., b]; M = np.einsum("nri,nrj->nij", v.conj(), v); i, j = np.triu_indices(len(b), 1); d = np.arange(len(b)); o += [M[:, d, d].real, 2 * M[:, i, j].real, -2 * M[:, i, j].imag]
        return sg * np.concatenate(o, 1)
    def mat(s, x, n):
        H = np.zeros((n, n), complex); k = 0
        for b in s.b:
            m = len(b); i, j = np.triu_indices(m, 1); q = len(i); h = np.zeros((m, m), complex); h[np.arange(m), np.arange(m)] = x[k:k + m]; h[i, j] = x[k + m:k + m + q] + 1j * x[k + m + q:k + m + 2 * q]; h[j, i] = h[i, j].conj(); H[np.ix_(b, b)] = h; k += m * m
        return H
class CY:
    def __init__(s, k): s.k = k; s.m = MO[k]; s.B = Herm([[i for i, m in enumerate(s.m) if w5(m) == c] for c in range(5)]); s.H = np.diag([float(F.np.prod([1]) * multinom(m)) for m in s.m]).astype(complex)
    def geom(s, g, H):
        v = N.polys(s.m, g.z); va = np.einsum("njk,nak->naj", N.dpolys(s.m, g.z), g.e0); Hv = v @ H.T; D = np.einsum("nj,nj->n", v.conj(), Hv).real; u = va - np.einsum("nj,naj->na", v.conj(), va @ H.T)[:, :, None] / D[:, None, None] * v[:, None]; G = np.einsum("naj,nbj->nab", u @ H.T, u.conj()) / D[:, None, None] / s.k; return v, u, D, herm(G)
    def res(s, g, H): v, u, D, G = s.geom(g, H); d = np.linalg.slogdet(G)[1] - np.log(g.W); w = g.W / g.W.sum(); d -= (w * d).sum(); return v, u, D, G, d, float((w * abs(np.exp(d) / (w * np.exp(d)).sum() - 1)).sum())
    def fit(s, g, it=5):
        lam = 1e-2; v, u, D, G, d, e = s.res(g, s.H); out = [e]; L = lambda d: (g.W * d ** 2).mean()
        for _ in range(it):
            C = isqrt(G * s.k); uo = np.einsum("nab,nbj->naj", C, u) / np.sqrt(D)[:, None, None]; J = s.B.quad(1, uo) - 3 * s.B.quad(1, (v / np.sqrt(D)[:, None])[:, None]); sw = np.sqrt(g.W / g.W.sum()); J -= (sw ** 2) @ J; J *= sw[:, None]; A = J.T @ J; b = J.T @ (sw * d); t = np.diag(A) + 1e-12 * np.trace(A)
            for _ in range(8):
                H = s.H - s.B.mat(np.linalg.solve(A + lam * np.diag(t), b), len(s.H))
                if np.linalg.eigvalsh(H)[0] > 0:
                    q = s.res(g, H)
                    if L(q[4]) < L(d): break
                lam *= 5
            else: break
            s.H = H; v, u, D, G, d, e = q; out.append(e); lam /= 4
        return out
def multinom(m):
    from math import factorial as f
    o = f(sum(m))
    for x in m: o //= f(x)
    return o
def put_space(g, cy=None):
    """new orthonormal tangent frame, determinant one"""
    g.e = g.e0; g.df, g.dg = g.df0, g.dg0
    if cy is not None: G = cy.geom(g, cy.H)[3]; C = isqrt(G); C /= np.linalg.det(C).real[:, None, None] ** (1 / 3); g.e, g.df, g.dg = (np.einsum("nab,nbj->naj", C, x) for x in (g.e0, g.df0, g.dg0))
    g.fs = (abs(g.e) ** 2).sum((1, 2)); g.setk(g.k)
def make(f, Q, n, seed, k=None): g = N.Geo(f, Q, n, seed, k=k); g.e0, g.df0, g.dg0 = g.e, g.df, g.dg; return g
class HYM:
    def __init__(s, g, m):
        s.m = m; sh = [(g.sh - i) % 5 for i in range(5)] + [0]; s.basis = []; s.bl = []
        for c in range(5):
            un = [(i, p) for i in range(6) for p in MO[m + (2 if i == 5 else 0)] if (w5(p) + sh[i]) % 5 == c]; T = {p: n for n, p in enumerate(p for p in MO[m + 3] if w5(p) == (c + 0) % 5)}; xs = [q for q in MO[m - 2] if w5(q) == c] if m >= 2 else []; A = np.zeros((len(T), len(un) + len(xs)), complex)
            for a, (i, p) in enumerate(un):
                for q, v in (zip(g.f[i].m, g.f[i].c) if i < 5 else [((1, 0, 0, 0, 0), 1)]): A[T[F.add(p, q)], a] += v
            for a, x in enumerate(xs):
                for q, v in zip(g.Q.m, g.Q.c): A[T[F.add(x, q)], len(un) + a] += v
            U, S_, V = np.linalg.svd(A); r = (S_ > 1e-9 * S_[0]).sum(); K = V[r:].conj()[:, :len(un)]; s.basis.append((un, K))
        s.red = None; B = s.ev(g)[0]; s.red = []; k = 0; n0 = 0
        for un, K in s.basis:
            b = B[:, :, k:k + len(K)].reshape(-1, len(K)) * np.repeat(np.sqrt(g.W), 4)[:, None] / len(g.z) ** .5; L, U = np.linalg.eigh(b.conj().T @ b); q = L > 1e-9 * L[-1]; s.red.append(U[:, q] / np.sqrt(L[q])); k += len(K); s.bl.append(list(range(n0, n0 + q.sum()))); n0 += q.sum()
        s.n = n0; s.B = Herm(s.bl); s.G = np.eye(n0, dtype=complex)
    def ev(s, g):
        """sections and covariant derivatives in the E frame: N x 4 x n, N x 3 x 4 x n"""
        z = g.z; P = {d: N.polys(MO[d], z) for d in (s.m, s.m + 2)}; D = {d: np.einsum("njk,nak->naj", N.dpolys(MO[d], z), g.e) for d in P}; ix = {d: {m: i for i, m in enumerate(MO[d])} for d in P}; bE = g.E0.conj() * g.h[None, :, None]; gh = (g.g * g.h ** 2).conj(); g2 = (gh * g.g).sum(1).real; B, DB = [], []
        for c, (un, K) in enumerate(s.basis):
            K = K if s.red is None else s.red[c].T @ K; b = np.zeros((len(z), 6, len(K)), complex); db = np.zeros((len(z), 3, 6, len(K)), complex)
            for i in range(6):
                l = [t for t, u in enumerate(un) if u[0] == i]; d = s.m + (2 if i == 5 else 0); j = [ix[d][un[t][1]] for t in l]; b[:, i] = P[d][:, j] @ K[:, l].T; db[:, :, i] = D[d][:, :, j] @ K[:, l].T
            db -= np.einsum("nai,nl->nail", g.dg, np.einsum("ni,nil->nl", gh, b) / g2[:, None]); B.append(np.einsum("nix,nil->nxl", bE, b)); DB.append(np.einsum("nix,nail->naxl", bE, db))
        return np.concatenate(B, 2), np.concatenate(DB, 3)
    def curv(s, B, DB, G):
        BG = B @ G; Y = herm(BG @ np.conj(np.swapaxes(B, 1, 2))); L = isqrt(Y); U = DB - np.einsum("naxy,nyl->naxl", np.einsum("naxl,nyl->naxy", DB @ G, B.conj()) @ np.linalg.inv(Y)[:, None], B); LB = L @ B; LU = L[:, None] @ U; K = herm(np.einsum("naxl,nayl->nxy", LU @ G, LU.conj())); K0 = K - np.trace(K, axis1=1, axis2=2)[:, None, None] * np.eye(4) / 4; return L, LB, LU, K, K0
    def fit(s, g, it=5, T=6, chunk=500):
        B, DB = s.ev(g); W = g.W ** (1 / 3); loss = lambda K0: float((W * (abs(K0) ** 2).sum((1, 2))).mean()); mask = np.zeros((s.n, s.n))
        for b in s.bl: mask[np.ix_(b, b)] = 1
        for _ in range(T):
            LB = s.curv(B, DB, s.G)[1]; M = np.einsum("n,nxl,nxk->lk", g.W, LB.conj(), LB) / len(W) * mask; s.G = np.linalg.inv(herm(M)).T; s.G = herm(s.G)
            s.G /= np.trace(s.G).real / s.n
        q = s.curv(B, DB, s.G); out = [loss(q[4])]; lam = 1e-3; par = s.B.n; E4 = [(x, y) for x in range(4) for y in range(x, 4)]
        Z = np.eye(s.n)
        for _ in range(it):
            e, V = np.linalg.eigh(herm(s.G)); R_ = (V * np.sqrt(e)) @ V.conj().T; B, DB, Z, s.G = B @ R_, DB @ R_, Z @ R_, np.eye(s.n, dtype=complex); q = s.curv(B, DB, s.G)
            A = np.zeros((par, par)); rhs = np.zeros(par)
            for c in range(0, len(W), chunk):
                sl = slice(c, c + chunk); _, LB, LU, K, K0 = (x[sl] for x in q); J, R = [], []; jb = s.jac(LB[:, None], sl); ju = s.jac(LU, sl)
                dK = ju - .5 * (np.einsum("nxyp,nyz->nxzp", jb, K) + np.einsum("nxy,nyzp->nxzp", K, jb)); tr = np.einsum("nxxp->np", dK) / 4; sw = np.sqrt(W[sl] / len(W))
                for x, y in E4:
                    m = dK[:, x, y] - (tr if x == y else 0)
                    for part, f in (("real", 1 if x == y else 2 ** .5), ("imag", 0 if x == y else 2 ** .5)):
                        if f: J.append(getattr(m, part) * (f * sw)[:, None]); R.append(getattr(K0[:, x, y], part) * f * sw)
                J = np.concatenate(J); A += J.T @ J; rhs += J.T @ np.concatenate(R)
            for _ in range(10):                                            # step in the exponent: the metric stays positive
                X = -s.B.mat(np.linalg.solve(A + lam * np.trace(A) / par * np.eye(par), rhs), s.n).T; e, V = np.linalg.eigh(X); G = (V * np.exp(np.clip(e, -3, 3))) @ V.conj().T; q2 = s.curv(B, DB, G); l = loss(q2[4])
                if l < out[-1]: break
                lam *= 5
            else: break
            s.G, q = G, q2; out.append(l); lam /= 4
            if out[-2] - l < 3e-3 * l: break
        s.G = herm(Z @ s.G @ Z.conj().T); return out
    def jac(s, V, sl):
        """d( sum_a V_a G^.. V_a* )_{xy} / d params of the matrix  P = G^T (so that rows are V* P V) : N x 4 x 4 x par, complex"""
        o = []
        for b in s.bl:
            v = V[..., b]; M = np.einsum("naxi,nayj->nxyij", v, v.conj()); i, j = np.triu_indices(len(b), 1); d = np.arange(len(b)); a, c = M[..., j, i], M[..., i, j]; o += [M[..., d, d], a + c, 1j * (a - c)]      # entry P_ij = G_ji
        return np.concatenate(o, -1)
    def start(s, old, g):
        """begin from a fitted metric of lower degree: product of its sections with the coordinates"""
        B = s.ev(g)[0]; b = old.ev(g)[0]; P = np.einsum("nxl,ni->nxli", b, g.z).reshape(len(g.z) * 4, -1); C, r, *_ = np.linalg.lstsq(B.reshape(len(P), -1), P, rcond=None); s.miss = float(np.linalg.norm(B.reshape(len(P), -1) @ C - P) / np.linalg.norm(P)); G = np.kron(old.G, np.eye(5)); s.G = herm(C @ G @ C.conj().T); s.G = s.G / np.trace(s.G).real * s.n; s.G += 1e-6 * np.eye(s.n)
    def test(s, g): B, DB = s.ev(g); q = s.curv(B, DB, s.G); return float((g.W ** (1 / 3) * (abs(q[4]) ** 2).sum((1, 2))).mean()), q[0]
def put_field(g, hy=None):
    g.E0 = g.E
    if hy is None: return g.defect()
    d, L = hy.test(g); L = L / np.linalg.det(L).real[:, None, None] ** .25; g.E = g.E0 @ np.conj(np.swapaxes(L, 1, 2)); g.beta = np.einsum("nxy,nay->nax", L, g.beta); return d
def functional(g, c):
    """the linear functional on degree six (slice variables, charge c) that kills the ideal"""
    T = [m for m in MO[6] if w5(m) == c % 5 and m[0] == 0]; ix = {m: i for i, m in enumerate(T)}; R = []
    for p, d, q in [(g.f[i], 3, (g.sh - i) % 5) for i in range(5)] + [(g.Q, 5, 0)]:
        for m in MO[6 - d]:
            if m[0] == 0 and (w5(m) + q - c) % 5 == 0:
                v = np.zeros(len(T), complex)
                for k, a in zip(p.m, p.c):
                    if k[0] == 0: v[ix[F.add(m, k)]] += a
                R.append(v / np.linalg.norm(v))
    U, s, V = np.linalg.svd(np.array(R)); r = (s > 1e-9 * s[0]).sum(); return ix, V[r:].conj()
def sizes(g, a=2, h=2, j=1, jh=1):
    q = dict(Q=a, u=h - a, d=-h - a, e=3 * a - h, L=-3 * a, N=h + 3 * a); M = {}; out = {}; hg = {}
    for nm, c in q.items(): ms = [m for m in MO[3] if m[0] == 0 and w5(m) == (c + g.sh) % 5]; r, G0, G = g.family(c + g.sh, j, ms); L, U = np.linalg.eigh(G); M[nm] = (ms, r, U[:, -3:] / np.sqrt(L[-3:])); out["leak_" + nm] = float(L[-4] / L[-3]) if len(L) > 3 else 0.
    U0 = {}
    for nm, x, y, H in (("up", "Q", "u", h), ("down", "Q", "d", -h), ("lepton", "L", "e", -h)):
        if H not in hg: r, G0, G = g.higgs(N.HC(g, H), jh); L, U = np.linalg.eigh(G); hg[H] = np.einsum("m,mnab->nab", U[:, -1] / np.sqrt(L[-1]), r)
        Y = g.couple(M[x][1], M[y][1], hg[H]); ix, fn = functional(g, H + 2 * g.sh); T = np.array([[fn[0][ix[F.add(p, t)]] for t in M[y][0]] for p in M[x][0]]); c = (T.conj() * Y).sum() / (abs(T) ** 2).sum(); E = M[x][2].T @ (c * T) @ M[y][2]; u, s, v = np.linalg.svd(E); out[nm] = float(s[0]); out[nm + "_second"] = float(s[1]); out[nm + "_misfit"] = float(np.linalg.norm(Y - c * T) / np.linalg.norm(Y)); out[nm + "_old"] = float(np.linalg.svd(M[x][2].T @ Y @ M[y][2])[1][0]); U0[nm] = u[:, 0]; out["nf_%s" % nm] = len(fn)
    out["Vtb"] = float(abs(U0["up"].conj() @ U0["down"])); return out
def one(seed, n=3000, kfit=4, m=2, nfit=(6000, 5000), levels=(0, 2), mseed=0, kind="aligned", j=1, jh=1):
    t = time.time(); f, Q = N.model(seed, drop=S.DROP[kind]); g = make(f, Q, n, 50 + mseed); k = np.exp(np.r_[N.tune(g)[0], 0]); o = dict(seed=seed, n=n, mseed=mseed)
    if max(levels) > 0: cy = CY(kfit); b = make(f, Q, nfit[0], 900 + mseed); o["volume_fit"] = cy.fit(b); o["volume_before"] = cy_err(CY(kfit), g); o["volume_after"] = cy_err(cy, g)
    if max(levels) > 1:
        b = make(f, Q, nfit[1], 700 + mseed, k=k); b.setk(k); put_space(b, cy); b.E0 = b.E; h2 = HYM(b, 2); o["field_fit_2"] = h2.fit(b, 12); hy = HYM(b, m) if m > 2 else h2; o["sections"] = int(hy.n)
        if m > 2: hy.start(h2, b); o["field_fit"] = hy.fit(b, 4, 0)
    for l in levels:
        g.k = k; put_space(g, cy if l else None)
        if l: g.K = None; fsK(g)
        o["field_%d" % l] = put_field(g, hy if l > 1 else None); o["level_%d" % l] = sizes(g, j=j, jh=jh) if kind == "aligned" else sizes(g, 4, 1, j, jh)
    o["sec"] = round(time.time() - t, 1); return o
def cy_err(cy, g): return cy.res(g, cy.H)[5]
def fsK(g):
    """traceless field strength of the diagonal trial metric in the new tangent frame"""
    x = g.E[:, 5]; K = g.fs[:, None, None] * 2 * np.einsum("na,nb->nab", x.conj(), x) - np.einsum("nca,ncb->nab", g.beta_n, g.beta_n.conj()) + np.einsum("nca,ncb->nab", g.gam, g.gam.conj()); g.K = K - np.trace(K, axis1=1, axis2=2)[:, None, None] * np.eye(4) / 4
if __name__ == "__main__":
    part, mode = int(sys.argv[1]), sys.argv[2]; o = []
    for i in range(int(sys.argv[3])):
        kw = dict(seed=10 + 10 * part + i) if mode == "seeds" else dict(seed=12, mseed=10 * part + i) if mode == "repeat" else dict(seed=12, j=2, jh=1) if i == 0 else dict(seed=12, m=3); o.append(one(**kw)); x = json.loads(json.dumps(o[-1], default=float)); o[-1] = x; print(json.dumps({k: (v if not isinstance(v, dict) else {a: round(b, 3) for a, b in v.items()}) for k, v in x.items()}), flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/me_%s_%d.json" % (mode, part), "w"))
