"""Pass 13120c: what makes thrift win?  Closed world of 13119b (appetite genes, stamped pages, two copier marks).
Families: 1024 patches of 16 places, each with its own pantry of 50 pages a place; only 64 are settled, each by ONE founder with random genes.
Rare moves (a string swapped with a random place) settle empty patches.  Guess: a patch must settle >1 other in its life; greedy patches
live ~100 rounds, thrifty ones thousands, so rare moves favour thrift and frequent moves greed.
Armour: gene 4 is the chance to repel being replaced by another copier (one common pantry)."""
import json, numpy as np
from numba import njit
from multiprocessing import Pool


@njit(cache=True)
def world(S, left, patch, move, mut, armour, epochs, seed):
    np.random.seed(seed); N, L = S.shape; K = N // patch; H = np.zeros((epochs, 6)); act = np.zeros(K, np.int64)
    for g in range(K): act[g] = S[g * patch:(g + 1) * patch].sum() > 0
    for e in range(epochs):
        for g in range(K):
            if not act[g]: continue
            p = np.random.permutation(patch) + g * patch
            for q in range(patch // 2):
                a, b = p[2 * q], p[2 * q + 1]
                if S[a, 0] != 9 or S[a, 7] != 9: continue
                blank = True
                for c in range(L):
                    if S[b, c]: blank = False; break
                k = 1 if blank else (2 if S[b, 0] == 9 and S[b, 7] == 9 else 3)
                if left[g] > 0 and np.random.random() * 15 < S[a, k] and not (armour and k == 2 and np.random.random() * 15 < S[b, 4]): S[b] = 0; left[g] -= 1
                S[b] ^= S[a]
        for _ in range(np.random.poisson(mut * N * L)):
            i, c = np.random.randint(N), np.random.randint(L)
            if act[i // patch]: S[i, c] = (S[i, c] + 1 + np.random.randint(15)) % 16
        for _ in range(np.random.poisson(move * N)):
            i, j = np.random.randint(N), np.random.randint(N)
            if act[i // patch] or act[j // patch]: x = S[i].copy(); S[i] = S[j]; S[j] = x; act[i // patch] = 1; act[j // patch] = 1
        n = 0
        for i in range(N):
            if S[i, 0] == 9 and S[i, 7] == 9:
                n += 1; H[e, 1] += S[i, 2]; H[e, 2] += S[i, 3]; H[e, 3] += S[i, 4]
        H[e, 0] = n; H[e, 1:4] /= max(n, 1) * 15; H[e, 4] = left.sum() / N; H[e, 5] = act.sum() / K
        if left.sum() < .02 * 50 * N: return H[:e + 1]           # supply gone
    return H


def life(j):
    kind, move, mut, seed = j; r = np.random.default_rng(seed); fam = kind == "families"; patch = 16 if fam else 4096; N = 16384 if fam else 4096; S = np.zeros((N, 8), np.int64); f = np.arange(0, 64 * 16, 16) if fam else np.arange(0, N, 16); S[f, 0] = S[f, 7] = 9; S[f, 1:5] = r.integers(0, 16, (len(f), 4)); H = world(S, np.full(N // patch, 50 * patch), patch, move, mut, kind == "armour", 20000, seed)
    w = H[:, 0].sum(); at = {}
    for x in (40, 25, 10, 2):
        k = np.nonzero(H[:, 4] <= x)[0]
        if len(k): at[x] = [int(k[0])] + [float(v) for v in H[k[0], :4]]
    return dict(kind=kind, move=move, mutation=mut, seed=seed, rounds=len(H), supply_gone=bool(H[-1, 4] < 1.01), copier_rounds_per_page=float(w / N / (50 - H[-1, 4])), pages_left=float(H[-1, 4]), settled=float(H[-1, 5]), appetite=[float((H[:, i] * H[:, 0]).sum() / w) for i in (1, 2, 3)], at_pages_left=at)


if __name__ == "__main__":
    J = [("families", v, m, s) for m in (1e-4, 1e-3) for v in (3e-5, 1e-4, 3e-4, 1e-3, 1e-2) for s in (1, 2, 3)] + [(k, 0., m, s) for k in ("common", "armour") for m in (1e-4, 1e-3) for s in (1, 2, 3)]
    with Pool(4) as p: R = p.map(life, J, chunksize=1)
    json.dump(R, open("data/toe_pass13120_thrift.json", "w"), indent=1)
    for i in range(0, len(R), 3): q = R[i:i + 3]; print(q[0]["kind"], q[0]["move"], q[0]["mutation"], "rounds", [r["rounds"] for r in q], "gone", [r["supply_gone"] for r in q], "per page", [round(r["copier_rounds_per_page"], 1) for r in q], "appetite copier/junk/armour at half", [[round(v, 2) for v in r["at_pages_left"].get(25, [0] * 5)[2:]] for r in q], "at 2", [[round(v, 2) for v in r["at_pages_left"].get(2, [0] * 5)[2:]] for r in q])
