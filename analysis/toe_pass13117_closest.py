"""Pass 13117c, continued: five sites, long searches for two product states with equal weights (one law, both states free).
Residual form (least squares on w-w'), distance kept by dividing by sqrt(1-overlap)."""
import json, time, numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from toe_pass13115_beginning import product
from toe_pass13116_weights import chain


def job(j):
    N, seed, limit = j; E, V, rng = chain(N, seed); rng = np.random.default_rng([9, N, seed]); t0 = time.time(); got = []; s = 2**(N / 2)
    def f(z): p = product(z[:2 * N])[0]; q = product(z[2 * N:])[0]; return s * (abs(V @ p)**2 - abs(V @ q)**2) / np.sqrt(1 - abs(np.vdot(p, q))**2 + 1e-13)
    def jac(z):
        p, dp = product(z[:2 * N]); q, dq = product(z[2 * N:]); a, b = V @ p, V @ q; o = np.vdot(p, q); m = 1 - abs(o)**2 + 1e-13; u = abs(a)**2 - abs(b)**2
        J = np.hstack([2 * (a.conj()[:, None] * (V @ dp)).real, -2 * (b.conj()[:, None] * (V @ dq)).real]); gm = -2 * np.concatenate([(o * (q.conj() @ dp).conj().conj()).real, (o.conjugate() * (p.conj() @ dq)).real])
        return s * (J / np.sqrt(m) - np.outer(u, gm) / (2 * m**1.5))
    while time.time() - t0 < limit: r = least_squares(f, rng.uniform(0, np.pi, 4 * N), jac=jac, max_nfev=1500, xtol=1e-15, ftol=1e-13, gtol=1e-13); p, q = product(r.x[:2 * N])[0], product(r.x[2 * N:])[0]; got.append((float(2 * r.cost), float(abs(np.vdot(p, q))**2)))
    got.sort(); return dict(sites=N, seed=seed, searches=len(got), five_smallest=got[:5])


if __name__ == "__main__":
    with Pool(6) as p: R = p.map(job, [(N, s, 40) for s in range(4) for N in (4, 5, 6)], chunksize=1)
    json.dump(R, open("data/toe_pass13117_closest.json", "w"), indent=1); [print(*r.values()) for r in R]
