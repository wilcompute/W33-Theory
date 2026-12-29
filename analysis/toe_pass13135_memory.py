"""Pass 13135d: how long a memory does life choose?  Sheet of 900 texts, each with a diary of at most m lines.  Every round every
text meets one of Q = 64 questions (own draw).  In the diary: right, line moves to the top.  Not: wrong, the answer is learnt
and written on top, the oldest line falls out.  Then a random place goes to a neighbour's child, chance ~ exp(k (right - c m));
the child inherits diary and m (m +-1 now and then).
Questions: 'zipf' (number n asked with chance ~ 1/n), 'even' (all alike).  Two starts: m = 1 and m = 60.
Expected best m: maximum of hits(m) - c m, hits measured on one long-lived reader."""
import json
from multiprocessing import Pool

import numpy as np
from numba import njit

Q, SIDE = 64, 30


@njit(cache=True)
def life(cum, m0, c, k, T, seed, fixed):
    np.random.seed(seed)
    N = SIDE * SIDE
    D = np.full((N, Q), -1, np.int64)
    m = np.full(N, m0)
    ok = np.zeros(N)
    hist = np.zeros((T // 200, 3))
    w = np.zeros(4)
    nb = np.zeros(4, np.int64)
    for t in range(T):
        for i in range(N):
            q = np.searchsorted(cum, np.random.random())
            p = -1
            for z in range(m[i]):
                if D[i, z] == q:
                    p = z
                    break
            ok[i] = p >= 0
            if m[i] > 0:
                if p < 0:
                    p = m[i] - 1
                for z in range(p, 0, -1):
                    D[i, z] = D[i, z - 1]
                D[i, 0] = q
        for _ in range(0 if fixed else N // 10):
            i = np.random.randint(N)
            x, y = i // SIDE, i % SIDE
            nb[0], nb[1] = ((x + 1) % SIDE) * SIDE + y, ((x - 1) % SIDE) * SIDE + y
            nb[2], nb[3] = x * SIDE + (y + 1) % SIDE, x * SIDE + (y - 1) % SIDE
            for a in range(4):
                w[a] = np.exp(k * (ok[nb[a]] - c * m[nb[a]]))
            u = np.random.random() * w.sum()
            a = 0
            while a < 3 and u > w[a]:
                u -= w[a]
                a += 1
            j = nb[a]
            D[i] = D[j]
            m[i] = m[j]
            ok[i] = ok[j]
            if np.random.random() < 0.05:
                m[i] = min(Q, max(0, m[i] + (1 if np.random.random() < 0.5 else -1)))
                for z in range(m[i], Q):
                    D[i, z] = -1
        z = t // 200
        if z < len(hist):
            hist[z, 0] += m.mean() / 200
            hist[z, 1] += ok.mean() / 200
            hist[z, 2] += m.std() / 200
    return hist


def one(j):
    kind, c, m0, s = j
    p = 1 / np.arange(1, Q + 1) if kind == "zipf" else np.ones(Q)
    cum = np.cumsum(p / p.sum())
    cum[-1] = 1
    h = life(cum, m0, c, 2.0, 16000, s, False)
    return dict(kind=kind, cost=c, start=m0, seed=s, m=h[:, 0].tolist(), hits=h[:, 1].tolist(), spread=h[:, 2].tolist())


if __name__ == "__main__":
    J = [(k, c, m0, s) for s in range(2) for k, c in (("zipf", 0.02), ("zipf", 0.01), ("zipf", 0.005), ("even", 0.01), ("even", 0.02)) for m0 in (1, 60)]
    with Pool(5) as p:
        R = p.map(one, J, chunksize=1)
    best = {}
    for k in ("zipf", "even"):
        p = 1 / np.arange(1, Q + 1) if k == "zipf" else np.ones(Q)
        cum = np.cumsum(p / p.sum())
        cum[-1] = 1
        hit = np.array([life(cum, m, 0.0, 1.0, 1200, 1, True)[1:, 1].mean() for m in range(0, Q + 1)])
        for c in (0.02, 0.01, 0.005):
            v = hit - c * np.arange(Q + 1)
            best[f"{k} {c}"] = [int(v.argmax()), np.nonzero(v > v.max() - 0.01)[0][[0, -1]].tolist()]
    json.dump(dict(best=best, runs=R), open("data/toe_pass13135_memory.json", "w"), indent=1)
    print(best)
    for r in R:
        print(r["kind"], "cost", r["cost"], "start", r["start"], "m over time", [round(v, 1) for v in r["m"][:: max(1, len(r["m"]) // 6)]], "end", round(float(np.mean(r["m"][-15:])), 1), "hits", round(float(np.mean(r["hits"][-15:])), 2))
