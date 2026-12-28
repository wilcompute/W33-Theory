"""Pass 13114, idea 2: repeat the record search for other couplings, and with a state that has no special past."""
import json, sys, numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
import toe_pass13114_records as r


def setup(seed, generic):
    g = np.random.default_rng(seed); a = g.uniform(0.8, 1.2, 5); b = g.uniform(0.1, 0.3, 5)
    H = sum(a[k] * r.op({0: r.Z, k + 1: r.X}) for k in range(5)) + sum(b[k] * r.op({k + 1: r.Z}) for k in range(5)) + 0.05 * r.op({0: r.X}) + 0.1 * r.op({0: r.Z})
    r.E, r.U = np.linalg.eigh(H); p = np.zeros(64); p[0] = p[32] = 2**-.5
    if generic: p = g.normal(size=64); p /= np.linalg.norm(p)
    r.C = r.U.T @ p; r.TRUE = np.where(r.C < 0, np.pi, 0.0)


def start_purity(phi):          # entropy of S at the start: 0 = no records yet
    psi = ((np.abs(r.C) * np.exp(1j * phi)) @ r.U.T).reshape(2, 32); return float(r.ent((psi @ psi.conj().T)[None])[0])


def go(j):
    seed, generic, s = j; setup(seed, generic); x = np.random.default_rng(1000 + s).uniform(0, 2 * np.pi, 64) if s else r.TRUE.copy()
    f = minimize(lambda p: -r.score(p), x, method="L-BFGS-B", options=dict(maxiter=400, maxfun=64 * 450, ftol=1e-8))
    return dict(H=seed, generic=generic, start=s, score=-f.fun, original_score=r.score(r.TRUE), overlap_with_original=r.same(f.x, r.TRUE), entropy_S_at_start=start_purity(f.x))


if __name__ == "__main__":
    J = [(h, g, s) for g in (False, True) for h in (11, 12) for s in range(0, 9)]
    with Pool(9) as p: B = p.map(go, J, chunksize=1)
    json.dump(B, open("data/toe_pass13114_records_check.json", "w"), indent=1)
    for b in B: print({k: round(float(v), 3) for k, v in b.items()})
