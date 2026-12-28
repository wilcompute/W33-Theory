"""Pass 13117b: are the beginnings that lead to most evolution special?  Neighbour-only chains, product beginnings.
R(t) = sum of part entropies = records.  Scores: (a) late records, mean R over random late times;
(b) story = late records x time needed to reach half of them.  Is there one best beginning, and does it stand out?"""
import json, numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from toe_pass13115_beginning import product
from toe_pass13116_weights import chain


def records(V, E, p, t):
    N = int(np.log2(len(E))); a = V @ p; psi = (np.exp(-1j * np.outer(t, E)) * a) @ V.conj(); R = np.zeros(len(t))
    for k in range(N):
        m = np.moveaxis(psi.reshape([len(t)] + [2] * N), k + 1, 1).reshape(len(t), 2, -1); r = m @ m.conj().transpose(0, 2, 1)
        d = np.sqrt(np.clip(1 - 4 * (r[:, 0, 0] * r[:, 1, 1] - r[:, 0, 1] * r[:, 1, 0]).real, 0, 1)); x = np.clip((1 + d) / 2, 1e-15, 1 - 1e-15); R -= x * np.log(x) + (1 - x) * np.log(1 - x)
    return R


def run(job):
    N, seed, kind, starts = job; E, V, rng = chain(N, seed); w = E.std(); late = np.random.default_rng(1).uniform(50, 5000, 40) / w; early = np.linspace(0, 12, 60) / w
    def score(x):
        p = product(x)[0]; L = records(V, E, p, late).mean()
        if kind == "late": return L
        r = records(V, E, p, early); s = 1 / (1 + np.exp((r / max(L, 1e-9) - .5) * 20)); return L * np.trapezoid(s, early) * w
    typ = []; de = []
    for _ in range(150): x = rng.uniform(0, np.pi, 2 * N); q = abs(V @ product(x)[0])**2; typ.append(score(x)); de.append(1 / (q**2).sum())
    got = []
    for _ in range(starts): r = minimize(lambda x: -score(x), rng.uniform(0, np.pi, 2 * N), method="L-BFGS-B", options=dict(maxiter=80)); got.append((-r.fun, product(r.x)[0]))
    got.sort(key=lambda t: -t[0]); b = got[0]; other = next((v for v, p in got[1:] if abs(np.vdot(p, b[1]))**2 < .9), None); q = abs(V @ b[1])**2
    return dict(N=N, seed=seed, score=kind, typical=float(np.mean(typ)), spread=float(np.std(typ)), best=float(b[0]), next_different=None if other is None else float(other), times_best=sum(abs(np.vdot(p, b[1]))**2 > .9 for _, p in got), starts=starts, correlation_with_levels_in_play=float(np.corrcoef(np.log(de), typ)[0, 1]), best_energy=float((q @ E - E.mean()) / w), best_levels=float(1 / (q**2).sum() / 2**N), maximum_possible=float(N * np.log(2)))


if __name__ == "__main__":
    J = [(N, s, k, n) for N, n in ((6, 5), (5, 8), (4, 12)) for s in range(3) for k in ("late", "story")]
    with Pool(4) as p: R = p.map(run, J, chunksize=1)
    json.dump(R, open("data/toe_pass13117_evolve.json", "w"), indent=1, default=int); [print(*[round(v, 3) if isinstance(v, float) else v for v in r.values()]) for r in R]
