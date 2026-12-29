"""Pass 13122e: how special is a law that allows copying?  Census of ALL reversible meeting rules of cells with 3 states that leave two blanks alone:
8! = 40320 permutations of the pairs.  Copier: a rule sending (x,0) or (0,x) to (x,x).  Then every rule is run: 400 cells, 1% of one type on blank ground, meetings
at random, each cell wiped with chance w per round (fresh pages); a type LIVES if it holds >10% at the end, for w=.2, and its rule makes it from one founder.
Also d=2,4,5: chance of a copier in a random rule (exact by inclusion-exclusion or sampling)."""
import itertools, json, numpy as np
from numba import njit
from multiprocessing import Pool


@njit(cache=True)
def run(P, x, wipe, T, seed):
    np.random.seed(seed); N = 400; S = np.zeros(N, np.int64); S[:8] = x; h = np.zeros(3)
    for t in range(T):
        q = np.random.permutation(N)
        for k in range(N // 2): a, b = q[2 * k], q[2 * k + 1]; o = P[3 * S[a] + S[b]]; S[a] = o // 3; S[b] = o % 3
        for i in range(N):
            if np.random.random() < wipe: S[i] = 0
        if t >= T - 20:
            for i in range(N): h[S[i]] += 1. / (20 * N)
    return h


@njit(cache=True)
def many(R, T):
    out = np.zeros((len(R), 2, 3))
    for i in range(len(R)):
        for x in (1, 2): out[i, x - 1] = run(R[i], x, .2, T, 7 * i + x)
    return out


if __name__ == "__main__":
    R = np.array([(0,) + p for p in itertools.permutations(range(1, 9))]); cp = np.array([[(r[3 * x] == 4 * x) or (r[x] == 4 * x) for x in (1, 2)] for r in R]); both = np.array([[(r[3 * x] == 4 * x) and (r[x] == 4 * x) for x in (1, 2)] for r in R])
    with Pool(6) as p: H = np.concatenate(p.starmap(many, [(c, 150) for c in np.array_split(R, 60)]))
    alive = H[:, [0, 1], [1, 2]] > .1; anyl = (1 - H[:, :, 0]) > .1; c1 = cp.any(1)
    res = dict(rules=len(R), with_copier=float(c1.mean()), copier_lives=float(alive[cp].mean()), non_copier_lives=float(alive[~cp].mean()), rules_with_life=float(alive.any(1).mean()), life_with_copier_rule=float(c1[alive.any(1)].mean()), two_copiers=float(cp.all(1).mean()), non_copier_anything=float(anyl[~cp].mean()))
    r = np.random.default_rng(1); res["share_by_states"] = {}
    for d in (2, 3, 4, 5, 8, 16):
        n = 0; M = 40000 if d < 8 else 20000
        for _ in range(M): q = np.concatenate([[0], 1 + r.permutation(d * d - 1)]); x = np.arange(1, d); n += bool(((q[d * x] == (d + 1) * x) | (q[x] == (d + 1) * x)).any())
        res["share_by_states"][d] = n / M
    json.dump(res, open("data/toe_pass13122_census.json", "w"), indent=1); print(res)
