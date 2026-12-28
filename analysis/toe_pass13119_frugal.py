"""Pass 13119b: frugal life.  Closed world with a finite pantry of blank pages; each copier carries three appetite genes.
String of 8 symbols: [9 = copier, appetite if partner is blank, if it copies, if it is junk, 3 idle, 9]; both 9s are needed (with one mark, noise alone made 1 in 16 strings a 'copier' and dead worlds looked alive).  Appetite g/15 is the chance to swap the
partner with the next blank page before writing.  Each used page is stamped with the step number, so every step can be undone.
A page is used once; the world ends when the pantry is empty.  Patches: groups of places with a pantry of their own.
 fixed: which appetite makes the supply last?   evolving: founders with random genes; one common pantry, or a pantry per patch."""
import json, numpy as np
from numba import njit
from multiprocessing import Pool


@njit(cache=True)
def world(S, left, patch, move, mut, evolve, epochs, seed):
    np.random.seed(seed); N, L = S.shape; K = N // patch; H = np.zeros((epochs, 6))
    for e in range(epochs):
        for g in range(K):
            p = np.random.permutation(patch) + g * patch
            for q in range(patch // 2):
                a, b = p[2 * q], p[2 * q + 1]
                if S[a, 0] != 9 or S[a, 7] != 9: continue
                blank = True
                for c in range(L):
                    if S[b, c]: blank = False; break
                k = 1 if blank else (2 if S[b, 0] == 9 and S[b, 7] == 9 else 3)
                if left[g] > 0 and np.random.random() * 15 < S[a, k]: S[b] = 0; left[g] -= 1
                S[b] ^= S[a]
        for _ in range(np.random.poisson(mut * N * L)):
            i, c = np.random.randint(N), np.random.randint(L)
            if evolve or c == 0 or c > 3: S[i, c] = (S[i, c] + 1 + np.random.randint(15)) % 16
        for _ in range(np.random.poisson(move * N)): i, j = np.random.randint(N), np.random.randint(N); x = S[i].copy(); S[i] = S[j]; S[j] = x
        n = 0
        for i in range(N):
            if S[i, 0] == 9 and S[i, 7] == 9:
                n += 1
                for c in range(3): H[e, 1 + c] += S[i, 1 + c]
        H[e, 0] = n / N; H[e, 1:4] /= max(n, 1) * 15; H[e, 4] = left.sum() / N; H[e, 5] = (left > 0).sum() / K
        if n < .03 * N: return H[:e + 1]
    return H


def life(j):
    name, genes, patch, move, seed, ep = j; N = 4096; pantry = 50; r = np.random.default_rng(seed); S = np.zeros((N, 8), np.int64); f = np.arange(0, N, 16); S[f, 0] = 9; S[f, 7] = 9; S[f, 1:4] = genes if genes else r.integers(0, 16, (len(f), 3))
    H = world(S, np.full(N // patch, pantry * patch), patch, move, 1e-3, genes is None, ep, seed); al = np.nonzero(H[:, 0] >= .03)[0]; pick = {}
    for x in (45, 25, 5, 1):
        i = np.nonzero(H[:, 4] <= x)[0]
        if len(i): pick[x] = [int(i[0])] + [float(v) for v in H[i[0], :4]]
    return dict(name=name, genes=genes, patch=patch, move=move, seed=seed, lifespan=int(al.max() + 1) if len(al) else 0, ended=len(H) < ep, copier_rounds_per_page=float(H[:, 0].sum() / max(pantry - H[-1, 4], 1e-9)), pages_left=float(H[-1, 4]), at_pages_left=pick, history=[[int(i)] + [float(v) for v in H[i]] for i in np.unique(np.linspace(0, len(H) - 1, 60).astype(int))])


if __name__ == "__main__":
    F = [("greedy", (15, 15, 15)), ("no waste on blank", (0, 15, 15)), ("half", (8, 8, 8)), ("only junk", (0, 0, 15)), ("only junk, 1/3", (0, 0, 5)), ("only junk, 1/5", (0, 0, 3)), ("only junk, 1/15", (0, 0, 1)), ("nothing", (0, 0, 0))]
    J = [(n, g, 4096, 0., s, 40000) for n, g in F for s in (1, 2, 3)] + [(n, None, p, m, s, 40000) for n, p, m in (("evolving, common pantry", 4096, 0.), ("evolving, 64 pantries", 64, 0.), ("evolving, 64 pantries, moves", 64, 1e-3), ("evolving, 512 pantries, moves", 8, 1e-3), ("evolving, 512 pantries", 8, 0.)) for s in (1, 2, 3)]
    with Pool(2) as p: R = p.map(life, J, chunksize=1)
    json.dump(R, open("data/toe_pass13119_frugal.json", "w"), indent=1)
    for n in dict.fromkeys(r["name"] for r in R): q = [r for r in R if r["name"] == n]; print(n, "| life", [r["lifespan"] for r in q], "ended", all(r["ended"] for r in q), "| per page", [round(r["copier_rounds_per_page"], 1) for r in q], "| at 25, 5 left", [[round(v, 2) for v in q[0]["at_pages_left"].get(x, [])] for x in (25, 5)])
