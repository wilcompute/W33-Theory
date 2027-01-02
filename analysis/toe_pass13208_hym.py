"""Pass 13208 D: the equation for the lengths of the hidden field (Hermite Yang Mills: the trace of the curvature of V vanishes), solved by the balanced method of Donaldson, Douglas Karp Lukic Reinbacher.
 V = ker(f)/im(g).  sections of V(k): vectors u of polynomials (degree k, last one k+1) with f.u = 0 modulo the cubics, modulo g times polynomials.   lengths:  h^-1 = sum G^ab s_a s_b^+ ,   G_ab = (N/rank) < s_a, s_b >_h averaged over the space; repeat until G stands still.
 test of the equation:  iLF = g^{ij} F_ij  from the second fundamental form  b_i = (d_i u - d_i g  g^+u/|g|^2) (1 - projector on s);  all five eigenvalues should be equal everywhere (equal to 3k in units of the shape).  measure: average size of the deviation per eigenvalue, divided by 3.
 compared with the lengths used in 13207 (inherited from B)."""
import sys, json, itertools, time
import numpy as np
import toe_pass13206_shape as H
import toe_pass13206_complex as C
import toe_pass13207_fibre as A
Z = C.Z; G = H.G
def mono(z, d):
    M = np.array(Z.MO[d]); P = np.stack([z[:, [i]] ** np.arange(d + 1) for i in range(6)], 1); v = np.prod(P[:, np.arange(6)[None], M], axis=2); D = np.zeros((len(z), len(M), 6), complex)
    if d:
        ix = {m: i for i, m in enumerate(Z.MO[d - 1])}; w = mono(z, d - 1)[0]
        for a, m in enumerate(Z.MO[d]):
            for i in range(6):
                if m[i]: D[:, a, i] = m[i] * w[:, ix[tuple(x - (j == i) for j, x in enumerate(m))]]
    return v, D
def sections(M, k):
    """basis of H0(V(k)), sorted by deck charge: arrays (number, 7 x monomials)"""
    ix = {}; [ix.setdefault((j, m), len(ix)) for j in range(7) for m in Z.MO[k + (j == 6)]]; i2 = {m: i for i, m in enumerate(Z.MO[k + 2])}; F = np.zeros((len(i2), len(ix)), complex)
    for (j, m), i in ix.items():
        for a, v in M.f[j].items(): F[i2[Z.add(a, m)], i] += v
    def times(fs, n, lab):
        R = []
        for m in Z.MO[n]:
            v = np.zeros(len(lab), complex)
            for t, f in fs:
                for a, x in f.items(): v[lab[Z.add(a, m) if t is None else (t, Z.add(a, m))]] += x
            R.append(v)
        return R
    I = np.array([r for p in M.p for r in (times([(None, p)], k - 1, i2))]); q = np.linalg.qr(I.T)[0]; F = F - q @ (q.conj().T @ F); K = np.linalg.svd(F); n = int((K[1] > 1e-9 * K[1][0]).sum()); cl = K[2][n:].conj(); E = times([(j, M.g[j]) for j in range(7)], k - 1 + 0, ix) if k >= 1 else []
    for j in range(7):
        d = k + (j == 6) - 3
        if d >= 0: E += [r for p in M.p for r in times([(j, p)], d, ix)]
    E = np.array(E); U, x, V = np.linalg.svd(E, full_matrices=False); E = V[x > 1e-9 * x[0]]; cl = cl - (cl @ E.conj().T) @ E; U, x, V = np.linalg.svd(cl, full_matrices=False); n = int((x > 1e-6).sum()); return V[:n], ix, (float(x[n - 1]), float(x[n]) if n < len(x) else 0.)
class Field:
    def __init__(s, M, k, n=250, seed=3, kx=2, steps=15):
        s.M, s.k = M, k; z, w, _ = G.points(M.p, n, np.random.default_rng(seed)); s.z, s.w = z, w / w.mean(); K, a, d, P, N = H.balanced(M.p, z, w, kx); T = np.linalg.svd(np.concatenate([z.conj()[:, None], H.grads(M.p, z)], 1))[2][:, 3:].conj().transpose(0, 2, 1); v = np.einsum("nai,nij->naj", d, T); X = np.einsum("nai,ab,nbj->nij", v.conj(), P, v) / K[:, None, None]; b = np.einsum("na,ab,nbj->nj", a.conj(), P, v) / K[:, None]; s.gx = (X - b.conj()[:, :, None] * b[:, None, :]) / kx; s.T, s.K1 = T, K ** (1 / kx); s.up = np.linalg.cholesky(np.linalg.inv(s.gx))
        s.S, s.ix, s.gap = sections(M, k); s.N = len(s.S); u = np.zeros((len(z), 7, s.N), complex); du = np.zeros((len(z), 7, s.N, 3), complex)
        for j in range(7):
            m, dm = mono(z, k + (j == 6)); c = s.S[:, [s.ix[j, q] for q in Z.MO[k + (j == 6)]]]; u[:, j] = m @ c.T; du[:, j] = np.einsum("nmi,nij,sm->nsj", dm, T, c, optimize=True)
        s.g = np.stack([A.ev(f, z) for f in M.g], 1); s.f = np.stack([A.ev(f, z) for f in M.f], 1); dg = np.einsum("nai,nij->naj", np.stack([A.dv(f, z) for f in M.g], 1), T); s.Q = np.linalg.svd(np.stack([s.f, s.g.conj()], 1))[2][:, 2:].conj().transpose(0, 2, 1)          # five directions inside ker f, orthogonal to g
        s.c = s.Q.conj().transpose(0, 2, 1) @ u; lam = np.einsum("na,nas->ns", s.g.conj(), u) / (abs(s.g) ** 2).sum(1)[:, None]; s.dc = np.einsum("nab,nasj->nbsj", s.Q.conj(), du - np.einsum("naj,ns->nasj", dg, lam)); s.Gi = np.eye(s.N) + 0j; s.hist = []
        for _ in range(steps): s.step()
    def minv(s): return s.c @ s.Gi @ s.c.conj().transpose(0, 2, 1)          # h^-1 (times K^k)
    def step(s):
        h = np.linalg.inv(s.minv()); Gn = np.zeros((s.N, s.N), complex)
        for a in range(0, len(s.z), 400): x = s.c[a:a + 400]; Gn += np.einsum("nas,nab,nbt,n->st", x.conj(), h[a:a + 400], x, s.w[a:a + 400], optimize=True)
        Gn *= s.N / 5 / s.w.sum(); Gi = np.linalg.inv(Gn); Gi = (Gi + Gi.conj().T) / 2; s.hist.append(float(np.linalg.norm(Gi - s.Gi) / np.linalg.norm(Gi))); s.Gi = Gi
    def lengths(s):
        """h in the basis Q, for V itself (degree k removed with the shape of the space)"""
        return np.linalg.inv(s.minv()) * (s.K1 ** s.k)[:, None, None]
def deviation(F, Gi=None):
    """iLF of V(k) minus 3k, averaged absolute eigenvalue / 3"""
    L = np.linalg.cholesky(F.Gi if Gi is None else Gi); c = F.c @ L; M = np.linalg.inv(np.linalg.cholesky(c @ c.conj().transpose(0, 2, 1))); c = M @ c; d = np.einsum("nab,nbsj,st,njk->natk", M, F.dc, L, F.up.conj(), optimize=True); pr = np.einsum("nask,nbs->nabk", d, c.conj(), optimize=True); d = d - np.einsum("nabk,nbs->nask", pr, c, optimize=True); E = np.einsum("nask,nbsk->nab", d, d.conj(), optimize=True); e = np.linalg.eigvalsh(E); m = (F.w[:, None] * e).sum() / F.w.sum() / 5; return float((F.w[:, None] * abs(e - m)).sum() / F.w.sum() / 5 / 3), float(m)
def inherited(F):
    """the same number for the lengths of 13207:  B = six copies with length 1 and one with 1/K, restricted to ker f and divided by g.  curvature = (B part) - (from f) + (from g)"""
    n = len(F.z); r = np.ones((n, 7)); r[:, 6] = F.K1 ** -.5; f = F.f / r; g = F.g * r; gn = g / np.linalg.norm(g, axis=1)[:, None]; fn = f / np.linalg.norm(f, axis=1)[:, None]; Q = np.linalg.svd(np.stack([fn, gn.conj()], 1))[2][:, 2:].conj().transpose(0, 2, 1); S = A.Space.__new__(A.Space); T = F.T; df = np.einsum("nai,nij->naj", np.stack([A.dv(q, F.z) for q in F.M.f], 1), T) / r[:, :, None]; dg = np.einsum("nai,nij->naj", np.stack([A.dv(q, F.z) for q in F.M.g], 1), T) * r[:, :, None]
    b = np.einsum("naj,nab->nbj", df, Q); b = np.einsum("nbj,njk->nbk", b, F.up.conj()) / np.linalg.norm(f, axis=1)[:, None, None]; a = np.einsum("naj,nab->nbj", dg, Q.conj()); a = np.einsum("nbj,njk->nbk", a, F.up.conj()) / np.linalg.norm(g, axis=1)[:, None, None]; E = 3 * np.einsum("na,nb->nab", Q[:, 6].conj(), Q[:, 6]) - np.einsum("nbk,nck->nbc", b.conj(), b) + np.einsum("nbk,nck->nbc", a, a.conj()); e = np.linalg.eigvalsh(E); m = (F.w[:, None] * e).sum() / F.w.sum() / 5; return float((F.w[:, None] * abs(e - m)).sum() / F.w.sum() / 5 / 3), float(m)
def best(): b = json.load(open("../data/toe_pass13205_evolve.json"))[0]; return C.member(np.array(b["power"]), np.concatenate([b["dice"], np.zeros(400)]))
if __name__ == "__main__":
    n, out = int(sys.argv[1]), []; M = best() if sys.argv[2] == "best" else C.member(np.zeros(7), np.random.default_rng(int(sys.argv[2])).normal(size=800))
    for k in map(int, sys.argv[3].split(",")):
        t0 = time.time(); F = Field(M, k, n); a = deviation(F); out.append(dict(k=k, sections=F.N, points=len(F.z), gap=F.gap, steps=F.hist, deviation=a[0], mean=a[1])); print("k", k, "sections", F.N, "gap", F.gap, "points", len(F.z), "last step %.1e" % F.hist[-1], "deviation %.3f mean %.3f (should be %d)" % (*a, 3 * k), round(time.time() - t0), "s", flush=True)
    q = inherited(F); print("inherited: deviation %.3f mean %.3f (should be 0)" % q); json.dump(dict(rows=out, inherited=q), open("../data/toe_pass13208_hym_%s.json" % sys.argv[2], "w"), indent=1)
