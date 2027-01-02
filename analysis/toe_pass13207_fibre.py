"""Pass 13207 F: lengths along the hidden field.  until now a wave was measured by its polynomial.  the true length is the size of its smallest (harmonic) representative with values in the field V.
 V = ker(f)/im(g) inside B = O^6 + O(1).  B gets the natural lengths (1, and 1/K on O(1)), V the lengths it inherits.  with  f# = h^-1 f^+,  s = f#/|f|^2 (smooth inverse of f):   chi = dbar s.
   ten  P (degree 2):   psi = chi P ;     five u (sum f_j u_j = 0):  psi = chi ^ u .
 then psi is made as short as possible by adding dbar of smooth sections (spanned by polynomials z zbar/|z|^2 times the frames).  forms are measured with the balanced shape of degree 2, volume |Omega|^2.
 still missing: the Yang Mills equation for the lengths of V (here: inherited ones), and larger function spaces.  test: a class that is zero must become short."""
import sys, json, itertools
import numpy as np
import toe_pass13206_shape as H
import toe_pass13206_complex as C
Z = C.Z; G = H.G; PR = list(itertools.combinations(range(7), 2))
def ev(f, z): return sum((a * np.prod(z ** np.array(m), axis=1) for m, a in f.items()), np.zeros(len(z), complex))
def dv(f, z): return H.grads([f], z)[:, 0]
class Space:
    def __init__(s, M, n=250, seed=3, k=2):
        s.M = M; z, w, _ = G.points(M.p, n, np.random.default_rng(seed)); s.z, s.w = z, w; K, a, d, P, N = H.balanced(M.p, z, w, k); g = H.grads(M.p, z); T = np.linalg.svd(np.concatenate([z.conj()[:, None], g], 1))[2][:, 3:].conj().transpose(0, 2, 1); s.T = T          # z and both gradients removed
        v = np.einsum("nai,nij->naj", d, T); A = np.einsum("nai,ab,nbj->nij", v.conj(), P, v) / K[:, None, None]; b = np.einsum("na,ab,nbj->nj", a.conj(), P, v) / K[:, None]; h = (A - b.conj()[:, :, None] * b[:, None, :]) / k; L = np.linalg.cholesky(np.linalg.inv(h)); s.up = L          # frame: forms in the basis T, made orthonormal
        K1 = K ** (1 / k); dK = np.einsum("nj->nj", b.conj()) / k          # dbar log K1 along conj(T)
        s.h = np.ones((len(z), 7)); s.h[:, 6] = 1 / K1; s.f = np.stack([ev(f, z) for f in M.f], 1); df = np.stack([dv(f, z) for f in M.f], 1); df = np.einsum("nai,nij->naj", df, T); s.g = np.stack([ev(f, z) for f in M.g], 1)
        up = s.f.conj() / s.h; N2 = (s.f * up).sum(1).real; s.sig = up / N2[:, None]; dup = df.conj() / s.h[:, :, None]; dup[:, 6] += (up[:, 6, None]) * dK          # 1/h6 = K1
        pr = np.einsum("na,naj->nj", s.f, dup) / N2[:, None]; s.chi = (dup - up[:, :, None] * pr[:, None]) / N2[:, None, None]; s.K1 = K1; s.dK = dK
        s.r = np.sqrt(s.h); gg = s.g * s.r; s.gn = gg / np.linalg.norm(gg, axis=1)[:, None]; s.ip = np.einsum("na,na->n", s.f, s.g)
        s.zb = np.einsum("ni,nij->nij", np.ones_like(z), T.conj())          # dbar of conj(z_i) along conj(T_j)
        s.p2 = np.array(PR)
    def flat(s, x):
        """orthonormal components of a V-valued form  x (n,7,3): remove the g direction, multiply by lengths and by the volume"""
        y = x * s.r[:, :, None]; y = y - s.gn[:, :, None] * np.einsum("na,naj->nj", s.gn.conj(), y)[:, None]; return (np.einsum("naj,njk->nak", y, s.up.conj()) * np.sqrt(s.w / len(s.w))[:, None, None]).reshape(-1)
    def flat2(s, x):
        """the same for two index values, x (n,7,7,3) antisymmetric"""
        y = x * s.r[:, :, None, None] * s.r[:, None, :, None]; Q = np.eye(7) - s.gn[:, :, None] * s.gn.conj()[:, None]; y = np.einsum("nab,nbcj,ndc->nadj", Q, y, Q, optimize=True); y = np.einsum("nabj,njk->nabk", y, s.up.conj())[:, s.p2[:, 0], s.p2[:, 1]]; return (y * np.sqrt(s.w / len(s.w))[:, None, None]).reshape(-1)
    def funcs(s, deg, ch):
        """smooth functions of degree deg (0 or 1, 2) and deck charge ch: polynomials of degree deg+1 times conj(z)/K1, and their dbar"""
        for m in Z.MO[deg + 1]:
            for b in range(6):
                if (Z.wt(m) - Z.W[b]) % 3 == ch % 3: p = np.prod(s.z ** np.array(m), axis=1); v = p * s.z[:, b].conj() / s.K1; yield v, p[:, None] * (s.T[:, b].conj() / s.K1[:, None]) - v[:, None] * s.dK
WT = lambda f: Z.wt(next(iter(f)))
def harmonic(R, B):
    """remove from the rows R their part along the rows B"""
    q = np.linalg.qr(B.T)[0]; e, _ = np.linalg.eigh(B.conj() @ B.T); return R - (R @ q.conj()) @ q.T
def tens(s, c, ix, X):
    P = np.array([sum(x[i] * np.prod(s.z ** np.array(m), axis=1) for (_, m), i in ix.items()) for x in X]); ch = Z.wt(next(m for (_, m) in ix)); R = np.array([s.flat(s.chi * p[:, None, None]) for p in P]); B = []
    for j in range(7):
        for v, dbv in s.funcs(1 if j == 6 else 0, ch - WT(s.M.f[j])): x = -s.chi * (s.f[:, j] * v)[:, None, None] - s.sig[:, :, None] * (s.f[:, j, None] * dbv)[:, None]; x[:, j] += dbv; B.append(s.flat(x))
    return R, np.array(B)
def wedge(a, b): return np.einsum("naj,nb->nabj", a, b) - np.einsum("naj,nb->nbaj", a, b)
def fives(s, c, ix, X):
    U = np.zeros((len(X), len(s.z), 7), complex)
    for (j, m), i in ix.items(): U[:, :, j] += X[:, i, None] * np.prod(s.z ** np.array(m), axis=1)[None]
    R = np.array([s.flat2(wedge(s.chi, u)) for u in U]); (j0, m0) = next(iter(ix)); B = []; I = np.eye(7)
    for i, j in PR:          # coefficient q of e_i ^ e_j gives u_j = f_i q
        ch = (Z.wt(m0) + WT(s.M.f[j0]) - WT(s.M.f[j]) - WT(s.M.f[i])) % 3
        ei, ej = I[i] - s.sig * s.f[:, i, None], I[j] - s.sig * s.f[:, j, None]; di, dj = -s.chi * s.f[:, i, None, None], -s.chi * s.f[:, j, None, None]; E = np.einsum("na,nb->nab", ei, ej); E = E - E.transpose(0, 2, 1); dE = wedge(di, ej) - wedge(dj, ei)
        for v, dbv in s.funcs(1 if j == 6 else 0, ch): B.append(s.flat2(dE * v[:, None, None, None] + E[..., None] * dbv[:, None, None]))
    return R, np.array(B)
def gram(R): return R.conj() @ R.T
def white(g): e, V = np.linalg.eigh(g.conj()); return (V / np.sqrt(e)).conj().T          # rows = combinations of length one
def masses(M, n=100, seed=3):
    """the nine ratios and mixings: old ruler (polynomials), inherited lengths, harmonic lengths"""
    T = C.tables(M); s = Space(M, n, seed); g = {}; zero = []
    for c in range(3): ix, X = M.tens(c); R, B = tens(s, c, ix, X); g["t%d" % c] = gram(R), gram(harmonic(R, B))
    for c in (0, 1): ix, X = M.bars(c); X = T["V"][1:] @ X if c == 0 else X; R, B = fives(s, c, ix, X); g["b%d" % c] = gram(R), gram(harmonic(R, B))
    o = [C.numbers(T["U"], T["D"], T["E"])]
    for k in (0, 1): W = {a: white(x[k]) for a, x in g.items()}; o.append(C.numbers(W["t2"] @ T["U"] @ W["t1"].T, W["t2"] @ T["D"] @ W["b1"].T, W["t0"] @ T["E"] @ W["b0"].T))
    return o, {a: [np.linalg.eigvalsh(y).tolist() for y in x] for a, x in g.items()}
if __name__ == "__main__":
    import time
    n, sd = int(sys.argv[1]), int(sys.argv[2]); b = json.load(open("../data/toe_pass13205_evolve.json"))[0]; M = C.member(np.array(b["power"]), np.concatenate([b["dice"], np.zeros(400)])); t0 = time.time(); z = Space(M, n, sd); ix, X = M.tens(0); ch = Z.wt(next(m for (_, m) in ix)); j = next(j for j in range(6) if WT(M.f[j]) == ch); x = np.zeros(len(ix), complex)
    for m, v in M.f[j].items(): x[ix["c", m]] = v
    r, B = tens(z, 0, ix, x[None]); zt = gram(harmonic(r, B)).real.item() / gram(r).real.item(); ix, X = M.bars(0); u = np.zeros(len(ix), complex); i, k = next((i, k) for i, k in PR if all((a, m) in ix for a, f in ((k, M.f[i]), (i, M.f[k])) for m in f))
    for a, f, q in ((k, M.f[i], 1), (i, M.f[k], -1)):
        for m, v in f.items(): u[ix[a, m]] += q * v
    r, B = fives(z, 0, ix, u[None]); zf = gram(harmonic(r, B)).real.item() / gram(r).real.item(); o, g = masses(M, n, sd); K = list(C.ALL); print("points", len(z.z), "zero classes shrink to", zt, zf, round(time.time() - t0), "s")
    for a, x in zip(("polynomial", "inherited", "harmonic"), o): print(a, {k: "%.2g" % x[k] for k in K}, "worst x%.2g" % 10 ** max(abs(np.log10(x[k] / C.ALL[k])) for k in K if k != "Vtd"))
    json.dump(dict(points=len(z.z), zero=[zt, zf], rows=[{k: float(v) for k, v in x.items()} for x in o], eig=g), open("../data/toe_pass13207_fibre_%d.json" % sd, "w"), indent=1)
