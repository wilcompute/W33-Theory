"""Pass 13130c: can worlds find the single visit by themselves?  Law of 13129e (distance wall, no owner, no wall symbol), but the length of a visit is no longer given: a visitor runs its text 2^m times (law 'double'), or after each run stays with chance m/(m+1) (law 'chance'), m = number of 'stay' symbols in its text: 6 alone, or also the last 1, 3 or 7 of the 16 symbols (which mean nothing else).
Staying costs: a visitor that made n runs misses its next n-1 turns.  A visit also ends when the page is full.  The first texts differ only in their last four symbols, drawn by dice; same: all first texts equal (they hold no stay symbol if 1 or 2 symbols mean stay, but 2 and 4 of them if 4 or 8 do).
 stay: as described    inert: stay symbols do nothing (control)    clamp: they work, but pens stop at the page edge, so no distance can build up (control)"""
import json, numpy as np
from numba import njit
from multiprocessing import Pool
from toe_pass13129_distance import L, F
side = 40; N = side * side


@njit(cache=True)
def run(S, H, B, side, w, mut, T, seed, clamp, inert, use, lo, double):
    np.random.seed(seed); N = side * side
    for t in range(T * N):
        i = np.random.randint(N); d = np.random.randint(4); x, y = i // side, i % side; j = ((x + (d == 0) - (d == 1)) % side) * side + (y + (d == 2) - (d == 3)) % side
        if np.random.random() < w: k = np.random.randint(N); S[k] = 0; H[k] = 0; B[k] = 0
        if np.random.random() < mut * L: S[np.random.randint(N), np.random.randint(L)] = np.random.randint(16)
        if B[i] > 0: B[i] -= 1; continue
        p = S[i]; q = S[j]; seven = False; m = 0
        for c in range(L): seven |= p[c] == 7; m += p[c] >= lo or p[c] == 6
        if not seven or H[i, 1] < L: continue
        a, b = H[j, 0], H[j, 1]; n = 0
        while n < 64:
            if n and b >= L: break
            for c in range(L):
                o = p[c]
                if o == 1: a -= 1
                elif o == 2: a += 1
                elif o == 3: b -= 1
                elif o == 4: b += 1
                elif o == 7 and 0 <= a < L and 0 <= b < L: q[b] ^= p[a]
                if clamp: a = min(max(a, -1), L); b = min(max(b, -1), L)
            n += 1
            if inert or (n >= 2**min(m, 6) if double else np.random.random() >= m / (m + 1.)): break
        H[j, 0], H[j, 1] = a, b; B[i] = n - 1; use[0] += 1; use[1] += n


def one(j):
    kind, mut, s, blocks, K, law = j; tail = kind != 'same'; lo = 17 - K; r = np.random.default_rng(s); S = np.zeros((N, L), np.int64); H = np.zeros((N, 2), np.int64); B = np.zeros(N, np.int64); f = r.random(N) < .1; S[f] = F; H[f] = L; S[f, 12:] = r.integers(0, 16, (f.sum(), 4)) if tail else S[f, 12:]; h = []
    for b in range(blocks):
        use = np.zeros(2); run(S, H, B, side, .003, mut, 200, 1000 * s + b, kind == "clamp", kind == "inert", use, lo, law == 'double'); live = (S[:, :12] == F[:12]).all(1); h.append([float(live.mean()), float(((S[live] == 6) | (S[live] >= lo)).sum(1).mean()) if live.any() else 0., float(use[1] / max(use[0], 1))])
    return dict(kind=kind, law=law, stay_symbols=K, errors=mut, seed=s, history=h)


if __name__ == "__main__":
    J = [(k, 1e-5, s, 60, K, law) for law in ('double', 'chance') for K in (1, 2, 4, 8) for k in ("stay", "inert", "clamp") + (("same",) if law == "double" else ()) for s in range(8)]
    with Pool(3) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13130_stay.json", "w"))
    for law, K in [(a, b) for a in ('double', 'chance') for b in (1, 2, 4, 8)]:
        for k in ("stay", "inert", "clamp") + (("same",) if law == "double" else ()): G = [r["history"] for r in R if (r["kind"], r["stay_symbols"], r["law"]) == (k, K, law)]; e = np.array([np.mean(h[50:], 0) for h in G]); a = e[:, 0] > .05; print(law, k, "stay symbols", K, "alive", int(a.sum()), "of", len(G), "life", np.round(e[:, 0], 2).tolist(), "habit start", round(float(np.mean([h[0][1] for h in G])), 2), "end", np.round(e[a, 1], 1).tolist(), "runs/visit", np.round(e[a, 2], 1).tolist())
