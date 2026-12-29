"""Pass 13121e: why would a beginning be uniform?
Theorem.  Let a symmetry T of the law (say a shift of the ring) leave the levels non-degenerate.  Then T|E_i> = phase|E_i>, so |<E_i|p>|^2 = |<E_i|Tp>|^2: a shifted
beginning is a beginning of the SAME static state.  Hence a static state with exactly one beginning has a beginning invariant under every shift: uniform.
Check: rings with one random oriented law and field.  Search all product states with the weights of (a) a uniform p, (b) a random p."""
import json, numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from toe_pass13119_quiet import ham


def one(j):
    N, kind, seed = j; r = np.random.default_rng([N, seed]); J = r.normal(size=(3, 3)); w, V = np.linalg.eigh(ham(N, [(k, (k + 1) % N) for k in range(N)], [J] * N, r.normal(size=3))); C = V.conj().T
    def st(x):
        v = np.ones(1)
        for a, b in x.reshape(-1, 2): v = np.kron(v, [np.cos(a / 2), np.sin(a / 2) * np.exp(1j * b)])
        return v
    def nn(x): x = x.reshape(-1, 2); return np.array([np.sin(x[:, 0]) * np.cos(x[:, 1]), np.sin(x[:, 0]) * np.sin(x[:, 1]), np.cos(x[:, 0])]).T
    rx = lambda n: np.stack([np.arccos(r.uniform(-1, 1, n)), r.uniform(0, 2 * np.pi, n)], 1).ravel(); p = np.tile(rx(1), N) if kind == "uniform" else rx(N); W = abs(C @ st(p))**2; sol = []; hits = 0; starts = 0
    import time; t0 = time.time()
    while time.time() - t0 < 25:
        starts += 1; s = least_squares(lambda x: abs(C @ st(x))**2 - W, rx(N), xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=150)
        if s.cost < 1e-18:
            hits += 1; n = nn(s.x)
            if all(abs(n - q).max() > 1e-3 for q in sol): sol.append(n)
    P = nn(p); shifts = [np.roll(P, k, 0) for k in range(N)]; un = [q for q in sol if min(abs(q - s).max() for s in shifts) > 1e-3]
    return dict(sites=N, beginning=kind, seed=seed, level_gap=float(np.diff(w).min()), starts=starts, hits=hits, beginnings_found=len(sol), not_a_shift=len(un))


if __name__ == "__main__":
    with Pool(6) as p: R = p.map(one, [(N, k, s) for N in (3, 4, 5) for k in ("uniform", "random") for s in (1, 2, 3)], chunksize=1)
    json.dump(R, open("data/toe_pass13121_uniform.json", "w"), indent=1); [print(*r.values()) for r in R]
