"""Pass 13099: Weil-Petersson norms of the charged (2,1) classes at the symmetric Tian-Yau point (sum x^3 = sum y^3 = sum x_i y_i = 0).
With a smooth lift v of the deformation (dp(v) = -q on X), A = dbar v, k = divergence of v:  G = < tr(A conj A) - |k|^2 >_{|Omega|^2} + |<k>|^2.
Control: Fermat quintic, deformation -5 prod x, exact value 25 (Gamma(4/5) Gamma(2/5) / (Gamma(1/5) Gamma(3/5)))^5 (Candelas et al. 1991)."""
import json, math, os, sys
import numpy as np
def mono(e): 
    e = np.array(e)
    def f(Z): return np.prod(np.where(e > 0, Z ** e, 1.), axis=1)
    def g(Z):
        o = np.zeros_like(Z)
        for i in np.flatnonzero(e): h = e.copy(); h[i] -= 1; o[:, i] = e[i] * np.prod(np.where(h > 0, Z ** h, 1.), axis=1)
        return o
    return f, g
class CI:
    """complete intersection in a product of projective spaces; sizes = homogeneous coordinates per factor"""
    def __init__(s, sizes, P, dP): s.sizes, s.P, s.dP = sizes, P, dP; s.off = np.cumsum([0] + sizes)
    def charts(s, Z):
        n = len(Z); fix = np.stack([np.argmax(abs(Z[:, a:b]), axis=1) + a for a, b in zip(s.off, s.off[1:])], 1); Z = Z.copy()
        for k, (a, b) in enumerate(zip(s.off, s.off[1:])): Z[:, a:b] /= Z[np.arange(n), fix[:, k]][:, None]
        free = np.array([[i for i in range(Z.shape[1]) if i not in set(f)] for f in fix]); D = np.take_along_axis(s.dP(Z), free[:, None, :], 2); m = D.shape[1]; dep = np.zeros((n, m), int); W = D.copy(); used = np.zeros((n, free.shape[1]), bool)
        for r in range(m):          # pivots: greedy row elimination
            c = np.argmax(np.where(used, -1, abs(W[:, r])), axis=1); dep[:, r] = c; used[np.arange(n), c] = True; piv = W[np.arange(n), r, c]
            for q in range(r + 1, m): W[:, q] -= (W[np.arange(n), q, c] / piv)[:, None] * W[:, r]
        ind = np.array([[i for i in range(free.shape[1]) if i not in set(d)] for d in dep]); return Z, fix, free, dep, ind
    def fs(s, Z, fix, free):
        """Fubini-Study metric on the affine coordinates, block per factor"""
        n, m = free.shape; G = np.zeros((n, m, m), complex)
        for a, b in zip(s.off, s.off[1:]):
            N = (abs(Z[:, a:b])**2).sum(1); msk = (free >= a) & (free < b); z = np.where(msk, np.take_along_axis(Z, free, 1), 0); G += (np.einsum("ni,ij->nij", msk / N[:, None], np.eye(m)) - z.conj()[:, :, None] * z[:, None, :] / N[:, None, None]**2)
        return G                    # G_{i jbar}
    def lift(s, Z, fix, free, q):
        D = np.take_along_axis(s.dP(Z), free[:, None, :], 2); Gi = np.linalg.inv(s.fs(Z, fix, free)); H = np.einsum("nji,naj->nai", Gi, D.conj()); M = np.einsum("nai,nbi->nab", D, H)      # v^i = - G^{i jbar} conj(D_a j) (D G^-1 D^+)^-1 q
        return -np.einsum("na,nai->ni", np.linalg.solve(M, q(Z)[:, :, None])[:, :, 0], H)
    def geom(s, Z, qs, h=1e-5):
        Z, fix, free, dep, ind = s.charts(Z); n = len(Z); m = free.shape[1]; d3 = ind.shape[1]; r = np.arange(n)[:, None]
        D = np.take_along_axis(s.dP(Z), free[:, None, :], 2); Dd = np.take_along_axis(D, dep[:, None, :], 2); Di = np.take_along_axis(D, ind[:, None, :], 2); T = np.zeros((n, d3, m), complex)
        for i in range(d3): T[r[:, 0], i, ind[:, i]] = 1
        T[r[:, :, None], np.arange(d3)[None, :, None], dep[:, None, :]] = -np.swapaxes(np.linalg.solve(Dd, Di), 1, 2); om = 1 / np.linalg.det(Dd)
        def put(d): o = np.zeros_like(Z); np.put_along_axis(o, free, d, 1); return o
        def logdet(Zz, t, q, dq):      # det of the dependent block of p + t q
            E = np.take_along_axis(np.take_along_axis(s.dP(Zz) + t * dq(Zz), free[:, None, :], 2), dep[:, None, :], 2); return np.linalg.det(E)
        res = []; s.A, s.h2 = [], om**2 / abs(om)**2
        for q, dq in qs:
            f = lambda Y: s.lift(Y, fix, free, q); v = f(Z); A = np.zeros((n, d3, d3), complex); div = 0
            for i in range(d3):
                t = put(T[:, i]); a = (f(Z + h * t) - f(Z - h * t)) / (2 * h); b = (f(Z + 1j * h * t) - f(Z - 1j * h * t)) / (2 * h); an, bar = (a - 1j * b) / 2, (a + 1j * b) / 2
                A[:, :, i] = np.take_along_axis(bar, ind, 1); div = div + an[np.arange(n), ind[:, i]]
            vv = put(v); k = -(logdet(Z + h * vv, h, q, dq) - logdet(Z - h * vv, -h, q, dq)) / (2 * h) / np.linalg.det(Dd) + div; s.A.append(A); res.append((np.einsum("nij,nji->n", A, A.conj()).real, k))
        J = s.fs(Z, fix, free); g = [np.einsum("nia,njb,nab->nij", T, T.conj(), J * ((free >= a) & (free < b))[:, :, None] * ((free >= a) & (free < b))[:, None, :]) for a, b in zip(s.off, s.off[1:])]
        return abs(om)**2, g, res
def line(rng, n, N): return (rng.normal(size=(2, n, N)) + 1j * rng.normal(size=(2, n, N)))
def roots_on_line(u, w, d):
    c = np.stack([sum(math.comb(d, k) * u[:, i]**(d - k) * w[:, i]**k for i in range(u.shape[1])) for k in range(d + 1)], 1)       # sum (u + t w)^d
    C = np.zeros((len(u), d, d), complex); C[:, 0, :] = (-c[:, :d] / c[:, d:])[:, ::-1]; C[:, np.arange(1, d), np.arange(d - 1)] = 1; t = np.linalg.eigvals(C); return u[:, None] + t[:, :, None] * w[:, None]
def stats(w, res):
    out = []
    for a, k in res: m = lambda x: np.sum(w * x) / w.sum(); out.append((m(a - abs(k)**2) + abs(m(k))**2, abs(m(k))))
    return out
def quintic(n, seed):
    rng = np.random.default_rng(seed); Z = roots_on_line(*line(rng, n, 5), 5).reshape(-1, 5); f, g = mono([1] * 5); X = CI([5], lambda Z: (Z**5).sum(1)[:, None], lambda Z: 5 * Z[:, None]**4)
    om, G, res = X.geom(Z, [(lambda Z: -5 * f(Z)[:, None], lambda Z: -5 * g(Z)[:, None])]); return stats(om / np.linalg.det(G[0]).real, res)
def ty_points(rng, n):
    x = roots_on_line(*line(rng, n, 4), 3).reshape(-1, 4); u, w = line(rng, len(x), 4); e = x.conj() / np.linalg.norm(x, axis=1)[:, None]; pr = lambda a: a - (a * x).sum(1)[:, None] * e / np.linalg.norm(x, axis=1)[:, None]
    y = roots_on_line(pr(u), pr(w), 3); return np.concatenate([np.repeat(x[:, None], 3, 1), y], 2).reshape(-1, 8)
def tP(Z): x, y = Z[:, :4], Z[:, 4:]; return np.stack([(x**3).sum(1), (y**3).sum(1), (x * y).sum(1)], 1)
def tdP(Z): x, y = Z[:, :4], Z[:, 4:]; o = 0 * x; return np.stack([np.concatenate([3 * x * x, o], 1), np.concatenate([o, 3 * y * y], 1), np.concatenate([y, x], 1)], 1)
def deform(m):
    a = m[8:].index(1); f, g = mono(m[:8])
    def q(Z): o = np.zeros((len(Z), 3), complex); o[:, a] = f(Z); return o
    def dq(Z): o = np.zeros((len(Z), 3, 8), complex); o[:, a] = g(Z); return o
    return q, dq
def basis():
    import toe_pass13095_swap as T
    W = T.poly({tuple(x): int(max(x) == 3) for x in T.comps(3, 4)}); out = {}
    for c in (0, 1): B, R = T.ideal(W, 1, c); A, piv = T.rref(T.dense(B, R)); out[c] = [B[i] for i in range(len(B)) if i not in piv]
    return out
def ty(q):
    n, seed, mons = q; Z = ty_points(np.random.default_rng(seed), n); assert abs(tP(Z)).max() < 1e-6 * abs(Z).max()**3
    om, (a, b), res = CI([4, 4], tP, tdP).geom(Z, [deform(m) for m in mons]); D = lambda s: np.linalg.det(a + s * b).real; mix = (D(1) - D(-1)) / 2 - np.linalg.det(b).real; return stats(om / mix, res)
if __name__ == "__main__":
    from multiprocessing import Pool
    ex = 25 * (math.gamma(.8) * math.gamma(.4) / (math.gamma(.2) * math.gamma(.6)))**5; c = np.array([quintic(3000, s)[0] for s in range(6)]); print("quintic: exact %.4f  MC %.4f +- %.4f  <k> %.3f" % (ex, c[:, 0].mean(), c[:, 0].std() / 6**.5, c[:, 1].mean()), flush=True)
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13099_basis.json")
    if not os.path.exists(here): json.dump({k: [list(map(int, m)) for m in v] for k, v in basis().items()}, open(here, "w"))
    b = json.load(open(here)); M = b["1"] + b["0"]; n = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    with Pool(6) as P: R = np.array(P.map(ty, [(n, s, M) for s in range(12)], chunksize=1))
    g, e = R[:, :, 0].mean(0), R[:, :, 0].std(0) / 12**.5; out = dict(quintic=dict(exact=ex, mc=float(c[:, 0].mean()), err=float(c[:, 0].std() / 6**.5)), rows=[dict(m=m, sector="Q" if i < len(b["1"]) else "lambda", G=float(g[i]), err=float(e[i])) for i, m in enumerate(M)])
    for r in out["rows"]: print(r["sector"], r["m"][:4], r["m"][4:8], r["m"][8:], "%.4f +- %.4f" % (r["G"], r["err"]))
    json.dump(out, open(here.replace("basis", "norms"), "w"), indent=1)
