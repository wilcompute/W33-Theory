"""Pass 13121d: a reward for saving.  Appetite genes as in 13119b, well-mixed closed world, 50 blank pages per place, each used once and stamped.
 common: one store | place: pages stay with the place, attacker pays from the page store of ITS OWN place | inherit: parent and child share the joint pages by a
 random split, P_a -> (P_a + r) mod (P_a + P_b + 1) (a permutation for each throw r) | protected: as inherit, but a copier can only be replaced by a richer one."""
import json, numpy as np
from numba import njit
from multiprocessing import Pool


@njit(cache=True)
def world(S, P, mode, mut, T, seed):
    np.random.seed(seed); N, L = S.shape; H = np.zeros((T, 5)); left = P.sum()
    for e in range(T):
        p = np.random.permutation(N)
        for q in range(N // 2):
            a, b = p[2 * q], p[2 * q + 1]
            if S[a, 0] != 9 or S[a, 7] != 9: continue
            blank = True
            for c in range(L):
                if S[b, c]: blank = False; break
            k = 1 if blank else (2 if S[b, 0] == 9 and S[b, 7] == 9 else 3); have = left > 0 if mode == 0 else P[a] > 0
            if have and np.random.random() * 15 < S[a, k] and not (mode == 3 and k == 2 and P[b] >= P[a]):
                S[b] = 0; left -= 1; blank = True
                if mode: P[a] -= 1
            S[b] ^= S[a]
            if mode >= 2 and blank: s = P[a] + P[b]; x = (P[a] + np.random.randint(s + 1)) % (s + 1); P[a] = x; P[b] = s - x
        for _ in range(np.random.poisson(mut * N * L)): i, c = np.random.randint(N), np.random.randint(L); S[i, c] = (S[i, c] + 1 + np.random.randint(15)) % 16
        n = 0; w = 0
        for i in range(N):
            if S[i, 0] == 9 and S[i, 7] == 9: n += 1; H[e, 1] += S[i, 2]; H[e, 2] += S[i, 3]; w += P[i]
        H[e, 0] = n / N; H[e, 1:3] /= max(n, 1) * 15; H[e, 3] = left / N; H[e, 4] = w / max(n, 1)
        if left < .02 * 50 * N: return H[:e + 1]
    return H


def life(j):
    mode, mut, seed = j; N = 4096; r = np.random.default_rng(seed); S = np.zeros((N, 8), np.int64); f = np.arange(0, N, 16); S[f, 0] = S[f, 7] = 9; S[f, 1:5] = r.integers(0, 16, (len(f), 4)); H = world(S, np.full(N, 50), mode, mut, 20000, seed); at = {}
    for x in (45, 40, 25, 10, 2):
        k = np.nonzero(H[:, 3] <= x)[0]
        if len(k): at[x] = [int(k[0])] + [float(v) for v in H[k[0], :3]]
    return dict(rule=("common", "place", "inherit", "protected")[mode], mutation=mut, seed=seed, rounds=len(H), supply_gone=bool(H[-1, 3] < 1.01), pages_left=float(H[-1, 3]), copier_rounds_per_page=float(H[:, 0].sum() / (50 - H[-1, 3])), at_pages_left=at, end=[float(v) for v in H[-1, :3]], history=[[int(i)] + [float(v) for v in H[i]] for i in np.unique(np.geomspace(1, len(H) - 1, 40).astype(int))])


if __name__ == "__main__":
    with Pool(4) as p: R = p.map(life, [(m, mu, s) for m in (0, 1, 2, 3) for mu in (1e-4, 1e-3) for s in (1, 2, 3)], chunksize=1)
    json.dump(R, open("data/toe_pass13121_savings.json", "w"), indent=1)
    for i in range(0, len(R), 3): q = R[i:i + 3]; print(q[0]["rule"], q[0]["mutation"], "rounds", [r["rounds"] for r in q], "left", [round(r["pages_left"], 1) for r in q], "per page", [round(r["copier_rounds_per_page"], 1) for r in q], "round,copiers,app copier,junk:", {x: [round(v, 2) for v in q[0]["at_pages_left"].get(x, [])] for x in (45, 25, 10)}, "end", [[round(v, 2) for v in r["end"]] for r in q])
