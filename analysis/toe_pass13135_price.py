"""Pass 13135b: the price of mixing, and how many parents.  Sheet of 900 texts, G task letters + 150 idle letters, one habit:
number of parents h (1 = copy).  All parents are drawn from the 8 neighbours with chance ~ exp(k fit); every letter comes from
one of them at random.  Habit: from the first parent; with chance cost from any of the parents (cost 1 = full price).
care b: a place prefers a child of several parents by the factor 1+b.   Goal: one letter flips every P rounds, at random,
or ('parasite') always one on which most texts are right.
args: price SEEDS | parents SEEDS"""
import json
import sys
from multiprocessing import Pool

import numpy as np
from numba import njit


@njit(cache=True)
def run(X, hab, goal, nb, G, k, mu, P, T, cost, care, hmax, para, seed):
    np.random.seed(seed)
    N, L = X.shape
    fit = np.zeros(N, np.int64)
    hist = np.zeros((20, hmax + 2))
    for i in range(N):
        fit[i] = (X[i, :G] == goal).sum()
    w = np.zeros(8)
    ps = np.zeros(hmax, np.int64)
    for t in range(T):
        if t % P == 0:
            g = np.random.randint(G)
            if para:
                for _ in range(200):
                    n = 0
                    for i in range(N):
                        n += X[i, g] == goal[g]
                    if 2 * n > N:
                        break
                    g = np.random.randint(G)
            goal[g] ^= 1
            for i in range(N):
                fit[i] += 1 if X[i, g] == goal[g] else -1
        for _ in range(N):
            i = np.random.randint(N)
            tot = 0.0
            for a in range(8):
                w[a] = np.exp(k * (fit[nb[i, a]] - G)) * (1 + care * (hab[nb[i, a]] > 1))
                tot += w[a]
            h = 1
            q = 0
            while q < h:
                u = np.random.random() * tot
                a = 0
                while a < 7 and u > w[a]:
                    u -= w[a]
                    a += 1
                ps[q] = nb[i, a]
                if q == 0:
                    h = hab[ps[0]]
                q += 1
            if h > 1 and np.random.random() < cost:
                h2 = hab[ps[np.random.randint(h)]]
            else:
                h2 = h
            for l in range(L):
                v = X[ps[np.random.randint(h)], l] if h > 1 else X[ps[0], l]
                if np.random.random() < mu:
                    v = np.random.randint(2)
                X[i, l] = v
            if np.random.random() < 0.001:
                h2 = 1 + np.random.randint(hmax)
            hab[i] = h2
            fit[i] = (X[i, :G] == goal).sum()
        if t >= T // 2:
            z = min(19, (t - T // 2) * 20 // (T - T // 2))
            for i in range(N):
                hist[z, hab[i]] += 1
            hist[z, 0] += fit.mean() / G
    return hist


def one(j):
    from toe_pass13133_map import read, world

    nm, G, k, P, para, cost, care, hmax, s = j
    r = np.random.default_rng([s, 35])
    N, nb4, D = world(2)
    nb = np.concatenate([nb4, nb4[nb4[:, 0]][:, 2:], nb4[nb4[:, 1]][:, 2:]], 1)
    X = r.integers(0, 2, (N, G + 150)).astype(np.int8)
    hab = r.integers(1, hmax + 1, N)
    h = run(X, hab, r.integers(0, 2, G).astype(np.int8), nb, G, k, 0.002, P, 1600, cost, care, hmax, para, s)
    n = h[:, 1 : hmax + 1].sum(0)
    m = read(X[:, G:], D, 8, r)
    return dict(world=nm, cost=cost, care=care, hmax=hmax, seed=s, share=(n / n.sum()).tolist(), fit=float(h[:, 0].sum() / 800), dim=m["dim"], joined=m["joined"])


W = {"moving": (40, 0.3, 5, 0), "parasite": (40, 0.3, 5, 1), "long text": (200, 0.3, 5, 0)}
if __name__ == "__main__":
    S = range(int(sys.argv[2]))
    if sys.argv[1] == "price":
        J = [(n, *w, c, b, 2, s) for n, w in W.items() for c, b in ((0, 0), (0.05, 0), (0.1, 0), (0.2, 0), (0.4, 0), (1, 0), (1, 0.5), (1, 1.0)) for s in S]
    else:
        J = [(n, *w, 0.0, 0, 4, s) for n, w in W.items() for s in S]
    with Pool(6) as p:
        R = p.map(one, J, chunksize=1)
    json.dump(R, open(f"data/toe_pass13135_{sys.argv[1]}.json", "w"), indent=1)
    for n in W:
        for c, b in dict.fromkeys((r["cost"], r["care"]) for r in R):
            q = [r for r in R if (r["world"], r["cost"], r["care"]) == (n, c, b)]
            print(n, "cost", c, "care", b, "shares of 1..%d parents" % q[0]["hmax"], [[round(v, 2) for v in r["share"]] for r in q], "fit", [round(r["fit"], 2) for r in q], "dim", [round(r["dim"], 1) for r in q], flush=True)
