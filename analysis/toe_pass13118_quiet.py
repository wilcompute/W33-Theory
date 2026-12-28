"""Pass 13118a: which networks have quiet beginnings?  Complete answer for generic couplings.
Arrow n_k -> null vector u_k (u.u=0), a point of a conic = P^1.  The part of H|p> with k,l flipped comes from the link only:
z_kl = u_k^T J_kl u_l.  Quiet <=> z_kl = 0 on every link.
More links than sites in a connected piece: for fixed arrows each condition is 2 real independent linear equations on J_kl,
   so {(J,n)} has dimension dim J + 2N - 2L < dim J: none for almost every J.
Tree: any arrow at the root; then u_l lies on a line and the conic: 2 solutions per link.  2-parameter family, always there.
One loop: closing it is a fixed point of a (2^N,2^N) correspondence on P^1: 2^(N+1) solutions with multiplicity.
Here: count solutions on rings and a ring with a tail; slowest start on sheets and blocks, for large networks."""
import itertools, json, numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares, minimize


def frame(x):
    a, b = x.reshape(-1, 2).T; ca, sa, cb, sb = np.cos(a), np.sin(a), np.cos(b), np.sin(b); n = np.array([sa * cb, sa * sb, ca]).T; e1 = np.array([ca * cb, ca * sb, -sa]).T; e2 = np.array([-sb, cb, 0 * a]).T
    return n, e1 + 1j * e2


def rat(t):                                     # rational parameter of the conic
    t = np.asarray(t); return np.array([1 - t * t, 1j * (1 + t * t), 2 * t]).T


def ring(j):
    N, tail, seed = j; r = np.random.default_rng([N, tail, seed]); links = [(k, (k + 1) % N) for k in range(N)] + ([(0, N)] if tail else []); M = N + tail; J = r.normal(size=(len(links), 3, 3)); K, L = np.array(links).T; sol = []; miss = 0
    def F(t): u = rat(t); return np.einsum("ka,kab,kb->k", u[K], J, u[L])
    def dF(t):
        u = rat(t); d = np.array([-2 * t, 2j * t, 2 + 0 * t]).T; D = np.zeros((M, M), complex); D[range(M), K] += np.einsum("ka,kab,kb->k", d[K], J, u[L]); D[range(M), L] += np.einsum("ka,kab,kb->k", u[K], J, d[L]); return D
    for s in range(6000):
        g = np.sqrt(-np.log(r.random(M))) * 1.; t = np.tan(np.arccos(r.uniform(-1, 1, M)) / 2) * np.exp(2j * np.pi * r.random(M))
        for _ in range(60):
            try: st = np.linalg.solve(dF(t), F(t))
            except np.linalg.LinAlgError: break
            t = t - st
            if not np.isfinite(t).all() or abs(st).max() < 1e-13 * (1 + abs(t).max()): break
        if not np.isfinite(t).all() or abs(t).max() > 1e6 or abs(F(t) / (1 + abs(t[K])**2) / (1 + abs(t[L])**2)).max() > 1e-10: continue
        if all(np.max(abs(t - q) / (1 + abs(q))) > 1e-6 for q in sol): sol.append(t); miss = 0
        else: miss += 1
        if miss > 1500: break
    return dict(ring=N, tail=tail, seed=seed, solutions=len(sol), predicted=2**(M + 1))


def lattice(j):
    name, dims, seed = j; S = list(itertools.product(*map(range, dims))); I = {s: i for i, s in enumerate(S)}; links = [(I[s], I[tuple(c + (a == i) for i, c in enumerate(s))]) for s in S for a in range(len(dims)) if s[a] + 1 < dims[a]]; r = np.random.default_rng([len(S), seed]); J = r.normal(size=(len(links), 3, 3)); K, L = np.array(links).T
    def f(x): u = frame(x)[1]; z = np.einsum("ka,kab,kb->k", u[K], J, u[L]); return np.concatenate([z.real, z.imag])
    N = len(S); typ = np.mean([(f(r.uniform(0, np.pi, 2 * N))**2).sum() for _ in range(50)]) / len(links); best = min(2 * least_squares(f, r.uniform(0, np.pi, 2 * N), method="trf", x_scale=1.0, max_nfev=60).cost for _ in range(6)) / len(links)
    return dict(shape=name, sites=N, links=len(links), seed=seed, slowest_over_typical=float(best / typ))


if __name__ == "__main__":
    with Pool(4) as p: A = p.map(ring, [(N, t, s) for N, t in ((5, 0), (4, 1), (4, 0), (3, 1), (3, 0)) for s in (1, 2, 3)], chunksize=1); B = p.map(lattice, [(n, d, s) for n, d in (("chain", (16,)), ("sheet", (4, 4)), ("ladder", (8, 2)), ("block", (3, 3, 2)), ("sheet", (6, 6)), ("block", (3, 3, 3))) for s in (1, 2)], chunksize=1)
    json.dump(dict(loops=A, lattices=B), open("data/toe_pass13118_quiet.json", "w"), indent=1); [print(*x.values()) for x in A + B]
