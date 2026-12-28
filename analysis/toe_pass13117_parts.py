"""Pass 13117c: larger parts, and 'every' beginning.
(1) Attach a part with d levels to a piece that already has one beginning (13116 step).  In the limit of a weak link the
    weights are a_i * <x|P_{i,s}|x>, P_{i,s} = eigenprojectors of h_i = sum_a m_i^a K_a.  They fix the new part's state if
    the P_{i,s} span all d*d matrices.  Rank and smallest singular value are computed.
(2) Every beginning, not almost every: search the WORST pair of product states of one law,
    ratio = D*|w-w'|^2 / (1-|<p|p'>|^2).  Zero = two beginnings or a flat direction.
(3) Three parts with three levels: search for a second beginning."""
import json, time, numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize, least_squares
from toe_pass13115_beginning import product
from toe_pass13115_parts import gens
from toe_pass13116_weights import chain


def herm(d, r): a = r.normal(size=(d, d)) + 1j * r.normal(size=(d, d)); return a + a.conj().T


def span(d, seed):
    r = np.random.default_rng([d, seed]); G = gens(3); U = np.linalg.eigh(np.tensordot(r.normal(size=len(G)), G, 1))[1]; Z = G[6:9]     # arrows of the end site
    K = [herm(d, r) for _ in range(3)]; P = []
    for i in range(8):
        h = sum((U[:, i].conj() @ Z[a] @ U[:, i]).real * K[a] for a in range(3)); v = np.linalg.eigh(h)[1]; P += [np.outer(v[:, s], v[:, s].conj()).ravel() for s in range(d)]
    s = np.linalg.svd(np.array(P), compute_uv=False); return dict(levels=d, seed=seed, needed=d * d, rank=int((s > 1e-9 * s[0]).sum()), smallest=float(s[d * d - 1] / s[0]) if len(s) >= d * d else 0.)


def local_law(dims, r):
    D = int(np.prod(dims)); H = np.zeros((D, D), complex)
    for k in range(len(dims) - 1): H += np.kron(np.kron(np.eye(int(np.prod(dims[:k]))), herm(dims[k] * dims[k + 1], r)), np.eye(int(np.prod(dims[k + 2:]))))
    return np.linalg.eigh(H)[1].conj().T


def worst(job):
    N, seed, limit = job; t0 = time.time(); starts = 0; best = None; E, V, rng = chain(N, seed); D = 2**N
    def f(z):
        p, dp = product(z[:2 * N]); q, dq = product(z[2 * N:]); a, b = V @ p, V @ q; u = abs(a)**2 - abs(b)**2; o = np.vdot(p, q); n = D * u @ u; m = 1 - abs(o)**2 + 1e-14
        gn = np.concatenate([4 * D * ((u * a.conj()) @ (V @ dp)).real, -4 * D * ((u * b.conj()) @ (V @ dq)).real]); gm = -2 * np.concatenate([(o * (q.conj() @ dp)).real, (o.conjugate() * (p.conj() @ dq)).real])
        return n / m, gn / m - n / m**2 * gm
    while time.time() - t0 < limit:
        r = minimize(f, rng.uniform(0, np.pi, 4 * N), jac=True, method="L-BFGS-B", options=dict(maxiter=600, ftol=1e-14, gtol=1e-9)); starts += 1
        if best is None or r.fun < best.fun: best = r
    p, q = product(best.x[:2 * N])[0], product(best.x[2 * N:])[0]; return dict(sites=N, seed=seed, starts=starts, worst_ratio=float(best.fun), overlap=float(abs(np.vdot(p, q))**2))


def qutrit(job):
    seed, limit = job; t0 = time.time(); starts = 0; r = np.random.default_rng([33, seed]); U = local_law((3, 3, 3), r)
    def st(x):
        m = np.ones(1, complex)
        for v in x.reshape(3, 6): c = v[:3] + 1j * v[3:]; m = np.kron(m, c / np.linalg.norm(c))
        return m
    p = st(r.normal(size=18)); w = abs(U @ p)**2; hit = other = 0; bad = 9.
    while time.time() - t0 < limit:
        starts += 1; s = least_squares(lambda x: 27**.5 * (abs(U @ st(x))**2 - w), r.normal(size=18), max_nfev=150, xtol=1e-14, ftol=1e-14, gtol=1e-14)
        if s.cost < 1e-18: hit += 1; other += abs(np.vdot(st(s.x), p)) < 1 - 1e-6
        else: bad = min(bad, s.cost)
    return dict(seed=seed, starts=starts, exact=hit, other_beginnings=int(other), next_best=float(bad))


if __name__ == "__main__":
    A = [span(d, s) for d in range(2, 9) for s in (1, 2)]
    with Pool(5) as p: b = p.map_async(worst, [(N, s, 20) for N in (6, 5, 4, 3) for s in range(4)], chunksize=1); c = p.map_async(qutrit, [(s, 25) for s in range(5)], chunksize=1); b, c = b.get(), c.get()
    json.dump(dict(attach=A, worst=b, qutrits=c), open("data/toe_pass13117_parts.json", "w"), indent=1); [print(*x.values()) for x in A + b + c]
