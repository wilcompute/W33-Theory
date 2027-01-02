"""Pass 13206 I: one more step to the true lengths.  the pointwise length |P|^2/|z|^(2d) of toe_pass13205_ruler.py is replaced by |P|^2/K^(d/k), K = balanced form of degree k (Donaldson's iteration) on the member's own space.
 sigma = mean distance of its volume from the true volume (0 = Ricci flat).   still missing: k to infinity, and the Yang Mills lengths along the field."""
import sys, json, itertools, math
import numpy as np
import toe_pass13205_ruler as G
import toe_pass13205_evolve as V
Q, Z = G.Q, G.Z
def grads(p, z):
    o = np.zeros((len(z), len(p), 6), complex)
    for a, f in enumerate(p):
        for m, x in f.items():
            for i in range(6):
                if m[i]: e = list(m); e[i] -= 1; o[:, a, i] += x * m[i] * np.prod(z ** np.array(e), axis=1)
    return o
def secs(k, z):
    """deck-graded degree k monomials and first derivatives"""
    M = [m for c in range(3) for m in Z.MC[k, c]]; S = np.stack([np.prod(z ** np.array(m), axis=1) for m in M], 1); D = np.zeros((len(z), len(M), 6), complex)
    for a, m in enumerate(M):
        for i in range(6):
            if m[i]: e = list(m); e[i] -= 1; D[:, a, i] = m[i] * np.prod(z ** np.array(e), axis=1)
    return M, S, D
def balanced(p, z, w, k, steps=12):
    """P = inverse of the balanced length matrix; relations of degree k (cubics) removed"""
    M, S, D = secs(k, z); e, U = np.linalg.eigh(S.conj().T @ (S * w[:, None]) / len(z)); U = U[:, e > 1e-9 * e[-1]]; s, d = S @ U, np.einsum("nai,ab->nbi", D, U); n = s.shape[1]; mask = np.array([[Z.wt(a) == Z.wt(b) for b in M] for a in M]); P = np.linalg.inv(s.conj().T @ (s * w[:, None]) / len(z)).conj()
    for _ in range(steps): K = np.einsum("na,ab,nb->n", s.conj(), P.conj(), s).real; H = n * (s.conj().T @ (s * (w / K)[:, None])) / w.sum(); P = np.linalg.inv(H).conj()
    P = P.conj(); K = np.einsum("na,ab,nb->n", s.conj(), P, s).real; return K, s, d, P, n
def sigma(p, z, w, K, s, d, P, k):
    g = grads(p, z); N = np.concatenate([z.conj()[:, None], g], 1); T = np.linalg.svd(N)[2][:, 3:].conj().transpose(0, 2, 1)          # tangent directions: kill z and both gradients
    v = np.einsum("nai,nij->naj", d, T); A = np.einsum("nai,ab,nbj->nij", v.conj(), P, v) / K[:, None, None]; b = np.einsum("na,ab,nbj->nj", s.conj(), P, v) / K[:, None]; h = (A - b.conj()[:, :, None] * b[:, None, :]) / k; det = np.linalg.det(h).real; e = det / w; e /= (w * e).sum() / w.sum(); return float((w * abs(1 - e)).sum() / w.sum()), float(np.linalg.eigvalsh(h).min())
class Shape(G.Gram):
    def __init__(s, z, w, K, k): super().__init__(z, w); s.K, s.k = K, k
    def root(s, d, c):
        keep = s.w; s.w = keep * s.K ** (-d / s.k)
        try: return super().root(d, c)
        finally: s.w = keep
def numbers(u, g, k, n, sd=4):
    keep, km = Z.M, Q.mass; r2 = np.random.default_rng(sd); info = {}
    class P(G.N):
        def __init__(s, F, r, scale=None):
            super().__init__(F, r, scale); z, w, _ = G.points(s.p, n, r2); K, a, d, B, N = balanced(s.p, z, w, k); q = sigma(s.p, z, w, K, a, d, B, k); info.update(points=len(z), sections=N, sigma=q[0], lowest=q[1]); I = np.eye(6) + 0j; info["sigma_start"] = sigma(s.p, z, w, np.ones(len(z)), z, np.broadcast_to(I, (len(z), 6, 6)), I, 1)[0]; s.gram = Shape(z, w, K, k)
    Z.M = P; Q.mass = lambda s, c: (float("nan"), 0)
    try: x = V.one(u, g)
    finally: Z.M, Q.mass = keep, km
    return dict(k=k, **info, worst=float(10 ** V.worst(x)), **{a: float(x[a]) for a in list(V.H.ALL) + ["Vtb"]})
if __name__ == "__main__":
    b = json.load(open("../data/toe_pass13205_evolve.json"))[0]; u, g = np.array(b["power"]), np.array(b["dice"]); k, n = int(sys.argv[1]), int(sys.argv[2]); x = numbers(u, g, k, n); print({a: (round(v, 4) if isinstance(v, float) else v) for a, v in x.items()}); json.dump(x, open("../data/toe_pass13206_shape_%d.json" % k, "w"), indent=1)
