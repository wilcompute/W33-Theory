"""Pass 13134e: rules with exceptions.  A text holds the rule (assumed learnt) and E = 8 exceptions, each known (1) or not (0),
on a grid of 1600 texts.  One question at a time: every P rounds a new one is drawn among Q = 256; with chance E/Q it
is an exception.  A text that cannot answer it loses contests: chance s per meeting to be overwritten by one that can.
Knowledge is lost with chance u and found with chance f per letter and copy.
Question: when is an exception, asked for only every P Q rounds, still known at the end?
Compared: errors against the time between questions, in the one number u P Q."""
import json
from multiprocessing import Pool

import numpy as np
from numba import njit

E, Q, SIDE = 8, 256, 40


@njit(cache=True)
def run(K, P, u, f, s, T, seed, focus):
    np.random.seed(seed)
    N = SIDE * SIDE
    ask = -1
    known = np.zeros(2)
    n = 0
    for t in range(T):
        if t % P == 0:
            z = np.random.randint(Q)
            ask = z if z < E else -1
            if focus == 1 and np.random.random() < 0.5:  # teacher returns to exceptions half of the time
                ask = np.random.randint(E)
            if focus == 2:  # two neighbours are drawn; if they disagree on something, that is the question
                i = np.random.randint(N)
                j = (i // SIDE) * SIDE + (i % SIDE + 1) % SIDE
                e0 = np.random.randint(E)
                for e in range(E):
                    if K[i, (e + e0) % E] != K[j, (e + e0) % E]:
                        ask = (e + e0) % E
                        break
        for _ in range(N):
            i = np.random.randint(N)
            d = np.random.randint(4)
            x, y = i // SIDE, i % SIDE
            j = ((x + (d == 0) - (d == 1)) % SIDE) * SIDE + (y + (d == 2) - (d == 3)) % SIDE
            if ask >= 0 and K[i, ask] < K[j, ask] and np.random.random() < s:
                continue  # i cannot answer, j can: i does not overwrite j
            for e in range(E):
                v = K[i, e]
                if v == 1 and np.random.random() < u:
                    v = 0
                elif v == 0 and np.random.random() < f:
                    v = 1
                K[j, e] = v
        if t > T // 2:
            known[0] += K.mean()
            n += 1
    return known[0] / n


def one(j):
    P, u, s, focus = j
    r = np.random.default_rng(s)
    K = np.ones((SIDE * SIDE, E), np.int8)
    T = int(min(60000, max(8 * P * Q, 20 / u)))
    a = run(K, P, u, u / 100, 1.0, T, s, focus)
    return dict(P=P, u=u, seed=s, focus=int(focus), rounds=T, uPQ=u * P * Q, known=float(a))


if __name__ == "__main__":
    J = [(P, u, s, 0) for s in range(2) for P in (1, 4, 16) for u in (1e-4, 3e-4, 1e-3, 3e-3, 1e-2)] + [(16, u, s, 1) for s in range(2) for u in (1e-4, 1e-3, 1e-2)] + [(16, u, s, 2) for s in range(2) for u in (1e-4, 1e-3, 1e-2)]
    with Pool(5) as p:
        R = p.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13134_except.json", "w"), indent=1)
    for r in sorted(R, key=lambda r: (r["focus"], r["uPQ"])):
        print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
