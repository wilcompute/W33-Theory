"""Pass 13115: can the parts themselves be read off?  Data: only the list (E_i, w_i), i.e. energies and weights.

Hidden: a chain of N qubits, all nearest-neighbour couplings (9 per link) and fields (3 per site), and a product
beginning (2 per site).  Local rotations (3 per site) change nothing.  (a) Jacobian rank: is the list locally
injective?  (b) N=5: recover everything from the list with random starts; compare rotation-invariant couplings.
Builds on Cotler, Penington, Ranard, arXiv:1702.06142 (locality from the spectrum) and Pass 11180.
"""
import json, sys, time, numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from toe_pass13115_beginning import SIG, op, product


def gens(N): return np.array([op(N, {k: SIG[a]}) for k in range(N) for a in range(3)] + [op(N, {k: SIG[a], k + 1: SIG[b]}) for k in range(N - 1) for a in range(3) for b in range(3)])
def lists(x, G, N, jac=False):
    m = len(G); H = np.tensordot(x[:m], G, 1); E, U = np.linalg.eigh(H); p, dp = product(x[m:]); a = U.conj().T @ p; s = 2**(N / 2)
    out = np.concatenate([E, s * abs(a)**2])
    if not jac: return out
    M = np.einsum("ai,gab,bj->gij", U.conj(), G, U, optimize=True); d = E[:, None] - E[None]; np.fill_diagonal(d, np.inf); d = np.where(abs(d) < 1e-9, 1e-9, d)
    dE = np.einsum("gii->ig", M).real; da = np.einsum("gij,ij,j->ig", M, 1 / d, a, optimize=True)
    dw = 2 * s * (a.conj()[:, None] * np.concatenate([da, U.conj().T @ dp], 1)).real
    return np.vstack([np.hstack([dE, np.zeros((len(E), 2 * N))]), dw])


def invariants(x, N):
    f = x[:3 * N].reshape(N, 3); c = x[3 * N:3 * N + 9 * (N - 1)].reshape(N - 1, 3, 3)
    a = np.concatenate([np.linalg.norm(f, axis=1), np.linalg.svd(c, compute_uv=False).ravel()]); b = np.concatenate([np.linalg.norm(f[::-1], axis=1), np.linalg.svd(c[::-1], compute_uv=False).ravel()])
    return a, b                                   # the chain can be read from either end


def rank(N, seed):
    rng = np.random.default_rng([N, seed]); G = gens(N); x = np.concatenate([rng.normal(size=len(G)), rng.uniform(0, 1.5, 2 * N)])
    J = lists(x, G, N, True); sv = np.linalg.svd(J, compute_uv=False); want = 9 * (N - 1) + 2 * N
    r = int((sv > 1e-8 * sv[0]).sum()); return dict(N=N, seed=seed, unknowns_modulo_rotations=want, data=2 * 2**N - 2, rank=r, gap=[float(sv[r - 1]), float(sv[r]) if r < len(sv) else 0.0])


def recover(job):
    N, seed, start, spread, limit = job; rng = np.random.default_rng([N, seed]); G = gens(N); m = len(G); x0 = np.concatenate([rng.normal(size=m), rng.uniform(0, 1.5, 2 * N)]); y = lists(x0, G, N)
    r2 = np.random.default_rng([99, seed, start]); res = []; t0 = time.time()
    while time.time() - t0 < limit:
        x = np.concatenate([r2.normal(size=m), r2.uniform(0, 1.5, 2 * N)]) if spread is None else x0 + spread * r2.normal(size=m + 2 * N)
        s = least_squares(lambda z: lists(z, G, N) - y, x, jac=lambda z: lists(z, G, N, True), method="trf", max_nfev=250, xtol=1e-13, ftol=1e-13, gtol=1e-13)
        a, b = invariants(s.x, N); t = invariants(x0, N)[0]
        res.append((float(2 * s.cost), float(min(abs(a - t).max(), abs(b - t).max()))))
    return dict(N=N, seed=seed, spread=spread, tries=len(res), exact=sum(c < 1e-16 for c, _ in res), exact_and_same_physics=sum(c < 1e-16 and d < 1e-5 for c, d in res), best_failed=min([c for c, _ in res if c >= 1e-16], default=None))


if __name__ == "__main__":
    R = [rank(N, s) for N in (3, 4, 5, 6) for s in range(2)]; [print(*r.values(), flush=True) for r in R]
    jobs = [(5, s, k, sp, 40) for s in range(2) for sp in (None, None, 0.1, 0.3) for k in ((0, 1) if sp is None else (0,))][:12]
    jobs = [(5, 0, 0, None, 45), (5, 0, 1, None, 45), (5, 0, 2, None, 45), (5, 1, 0, None, 45), (5, 1, 1, None, 45), (5, 0, 0, .1, 45), (5, 1, 0, .1, 45), (5, 0, 0, .3, 45), (5, 1, 0, .3, 45)]
    with Pool(9) as p: Q = p.map(recover, jobs, chunksize=1)
    json.dump(dict(rank=R, recovery=Q), open("data/toe_pass13115_parts.json", "w"), indent=1); [print(*q.values()) for q in Q]
