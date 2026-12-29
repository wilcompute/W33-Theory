"""Pass 13123c: does thrift evolve if what is saved can be read only by relatives?
Sheet of m x m places: blank, noise, a living copier (key k of D, tidy or not), or tidy remains with the key of the dead.  A copier picks a neighbour and copies onto it if it is blank
or holds remains with its own key.  Death (rate w) leaves remains (tidy) or noise (untidy).  Noise turns blank at rate r (the only supply).  Tidiness costs a share c of the copying
attempts.  Copying errors change the key or the tidy bit.  D=1: everybody can read all remains (a common).  `mixed`: partners from anywhere instead of neighbours.
Second run: recycling itself.  World keys: every noise place holds a letter shifted by a hidden world shift; copiers start without a reader; readers of each of 8 shifts arise by error."""
import json, numpy as np
from numba import njit
from multiprocessing import Pool


@njit(cache=True)
def tidy(m, D, c, mixed, w, r, mut, T, seed):
    np.random.seed(seed); N = m * m; S = np.zeros(N, np.int64); out = np.zeros((T // 50, 3))     # 0 blank, -1 noise, 1+2k+b living, -(2+k) remains
    for i in range(N): S[i] = 1 + 2 * np.random.randint(D) if np.random.random() < .3 else -1
    for t in range(T):
        for _ in range(N):
            i = np.random.randint(N); s = S[i]
            if s == -1:
                if np.random.random() < r: S[i] = 0
            elif s > 0:
                k, b = (s - 1) // 2, (s - 1) % 2
                if np.random.random() < w: S[i] = -(2 + k) if b else -1; continue
                if b and np.random.random() < c: continue
                if mixed: j = np.random.randint(N)
                else: x, y = i // m, i % m; q = np.random.randint(4); x = (x + (q == 0) - (q == 1)) % m; y = (y + (q == 2) - (q == 3)) % m; j = x * m + y
                if S[j] == 0 or S[j] == -(2 + k):
                    if np.random.random() < mut: b = 1 - b
                    if np.random.random() < mut: k = np.random.randint(D)
                    S[j] = 1 + 2 * k + b
        if t % 50 == 49:
            n = 0; g = 0
            for i in range(N):
                if S[i] > 0: n += 1; g += (S[i] - 1) % 2
            out[t // 50] = np.array([float(t + 1), n / N, g / max(n, 1)])
    return out


@njit(cache=True)
def reader(m, ordered, w, r, mut, T, seed):
    np.random.seed(seed); N = m * m; key = np.random.randint(0, 8, N); hid = 5; X = np.zeros(N, np.int64); S = np.zeros(N, np.int64); out = np.zeros((T // 50, 10))   # S: 0 letter X, 1 plain copier, 2+d reader of shift d
    for i in range(N): X[i] = (key[i] + hid) % 8 if ordered else np.random.randint(8); S[i] = 1 if np.random.random() < .3 else 0
    for t in range(T):
        for _ in range(N):
            i = np.random.randint(N); s = S[i]
            if s == 0: continue
            if np.random.random() < w: S[i] = 0; X[i] = (key[i] + hid) % 8 if ordered else np.random.randint(8); continue
            x, y = i // m, i % m; q = np.random.randint(4); x = (x + (q == 0) - (q == 1)) % m; y = (y + (q == 2) - (q == 3)) % m; j = x * m + y
            if S[j] == 0 and X[j] == (0 if s == 1 else (key[j] + s - 2) % 8): S[j] = 1 + np.random.randint(9) if np.random.random() < mut else s
        if t % 50 == 49:
            out[t // 50] = 0
            for i in range(N):
                if S[i] > 0: out[t // 50, S[i] - 1] += 1. / N
            out[t // 50, 9] = t + 1
    return out


def one(j):
    if j[0] == "tidy": _, D, c, mixed, s = j; h = tidy(96, D, c, mixed, .05, .01, 2e-3, 4000, s); return dict(kind="tidy", keys=D, cost=c, mixed=mixed, seed=s, tidy=float(h[-20:, 2].mean()), alive=float(h[-20:, 1].mean()), history=h[::4].tolist())
    _, o, s = j; h = reader(96, o, .05, 0., 2e-3, 3000, s); return dict(kind="reader", ordered=o, seed=s, plain=float(h[-10:, 0].mean()), right=float(h[-10:, 6].mean()), wrong=float(h[-10:, [1, 2, 3, 4, 5, 7, 8]].sum(1).mean()), history=h[::2].tolist())


if __name__ == "__main__":
    J = [("tidy", D, c, x, s) for D in (64, 1) for c in (.1, .3, .6, .8) for x in (False, True) for s in range(3)] + [("reader", o, s) for o in (True, False) for s in range(16)]
    with Pool(3) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13123_recycle.json", "w"), indent=1)
    for D in (64, 1):
        for c in (.1, .3, .6, .8):
            for x in (False, True): q = [r for r in R if r["kind"] == "tidy" and r["keys"] == D and r["cost"] == c and r["mixed"] == x]; print("keys", D, "cost", c, "mixed" if x else "neighbours", "tidy", [round(r["tidy"], 2) for r in q], "alive", [round(r["alive"], 2) for r in q])
    for o in (True, False): q = [r for r in R if r["kind"] == "reader" and r["ordered"] == o]; print("reader ordered", o, "living at the end", sum(r["plain"] + r["right"] + r["wrong"] > .01 for r in q), "of", len(q), "right readers rule", sum(r["right"] > .5 for r in q))
