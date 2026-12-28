"""Pass 13117c, explanation of the near-coincident pairs: soft beginnings.
Time evolution leaves the weights alone.  If H|p> stays tangent to the product states at p, no entanglement forms to first
order, and p(+d), p(-d) on the same history have equal weights up to order d^3.  Condition: on every link the component
<flip_k flip_l|H|p> (complex) vanishes: 2 real equations per link, 2 real angles per site.
Trees (N-1 links): a family of dimension 2 is expected; rings: isolated points; denser graphs: none."""
import itertools, json, numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from toe_pass13115_beginning import SIG, op, product


def one(j):
    name, N, seed = j; links = {"chain": [(k, k + 1) for k in range(N - 1)], "ring": [(k, (k + 1) % N) for k in range(N)], "all pairs": list(itertools.combinations(range(N), 2))}[name]
    r = np.random.default_rng([N, seed, len(links)]); H = sum(r.normal() * op(N, {k: SIG[a]}) for k in range(N) for a in range(3)) + sum(r.normal() * op(N, {k: SIG[a], l: SIG[b]}) for k, l in links for a in range(3) for b in range(3)); E, U = np.linalg.eigh(H); V = U.conj().T
    def flip(x, ks):
        v = np.ones(1, complex)
        for k, (a, b) in enumerate(x.reshape(N, 2)): v = np.kron(v, [-np.sin(a), np.cos(a) * np.exp(1j * b)] if k in ks else [np.cos(a), np.sin(a) * np.exp(1j * b)])
        return v
    def f(x): h = H @ product(x)[0]; z = np.array([np.vdot(flip(x, l), h) for l in links]); return np.concatenate([z.real, z.imag])
    hit = 0; best = 9.; dims = set(); flat = []; decay = []
    for tries in range(1, 13):
        s = least_squares(f, r.uniform(0, np.pi, 2 * N), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=60); c = float(2 * s.cost); best = min(best, c)
        if c > 1e-22: continue
        hit += 1; x = s.x; sv = np.linalg.svd(s.jac, compute_uv=False); dims.add(int(2 * N - (sv > 1e-6 * sv[0]).sum())); p, d = product(x); J = 2 * ((V @ p).conj()[:, None] * (V @ d)).real; J = J / np.linalg.norm(d - np.outer(p, p.conj() @ d), axis=0); flat.append(float(np.linalg.svd(J, compute_uv=False)[-1]))
        e = []
        for t in (.02, .01):
            q = (U @ (np.exp(-1j * E * t) * (V @ p))).reshape([2] * N); e.append(sum(1 - np.linalg.norm((m := np.moveaxis(q, k, 0).reshape(2, -1)) @ m.conj().T)**2 for k in range(N)))
        decay.append(float(np.log2(e[0] / e[1])))
        if hit == 3: break
    return dict(graph=name, sites=N, links=len(links), seed=seed, angles_minus_conditions=2 * N - 2 * len(links), found=hit, of=tries, family_dimension=sorted(dims), flattest_direction=max(flat, default=None), records_grow_as_t_to=float(np.median(decay)) if decay else None, best_residual=best)


if __name__ == "__main__":
    with Pool(6) as p: R = p.map(one, [(g, N, s) for g in ("chain", "ring", "all pairs") for N in (4, 5) for s in (1, 2, 3)], chunksize=1)
    json.dump(R, open("data/toe_pass13117_soft.json", "w"), indent=1); [print(*r.values()) for r in R]
