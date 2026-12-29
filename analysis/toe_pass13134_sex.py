"""Pass 13134d: do living worlds discover mixing?  Grid of texts with G task letters (0/1), 200 idle letters and one
habit letter: copy whole (0) or mix (1).  Each act: a random place is given to the child of one of its four neighbours, chance
~ exp(k*fit), fit = number of task letters that match the goal.  Child of a copier: its text.  Child of a mixer: every
letter (habit too) from it or from another neighbour, half and half.  Errors mu per letter.
Goal: fixed, or one goal letter flips every P rounds.  Start: habit half and half, or 2 percent mixers.
At the end the idle letters are given to the map reader of 13133."""
import json
import sys
from multiprocessing import Pool

import numpy as np
from numba import njit


@njit(cache=True)
def run(X, hab, goal, nb, G, k, mu, P, T, seed, free):
    np.random.seed(seed)
    N, L = X.shape
    fit = np.zeros(N, np.int64)
    hist = np.zeros((T // 50, 2))
    for i in range(N):
        fit[i] = (X[i, :G] == goal).sum()
    for t in range(T):
        if P and t % P == 0:
            g = np.random.randint(G)
            goal[g] ^= 1
            for i in range(N):
                fit[i] += 1 if X[i, g] == goal[g] else -1
        for _ in range(N):
            i = np.random.randint(N)
            w = np.zeros(4)
            w0 = 0.0
            for a in range(4):
                w[a] = np.exp(k * (fit[nb[i, a]] - G))
            u = np.random.random() * w.sum()
            a = 0
            while a < 3 and u > w[a]:
                u -= w[a]
                a += 1
            p = nb[i, a]
            q = nb[i, (a + 1 + np.random.randint(3)) % 4]
            if free >= 2:  # the second parent is chosen like the first
                for _ in range(20):
                    u = np.random.random() * w.sum() if _ == 0 else np.random.random() * w0
                    w0 = w.sum()
                    b = 0
                    while b < 3 and u > w[b]:
                        u -= w[b]
                        b += 1
                    if b != a:
                        break
                if b != a:
                    q = nb[i, b]
            mix = hab[p] == 1
            h = hab[p]
            if mix and free in (0, 3) and np.random.random() < 0.5:
                h = hab[q]
            for l in range(L):
                v = X[q, l] if mix and np.random.random() < 0.5 else X[p, l]
                if np.random.random() < mu:
                    v = np.random.randint(2)
                X[i, l] = v
            if np.random.random() < 0.001:
                h = np.random.randint(2)
            hab[i] = h
            fit[i] = (X[i, :G] == goal).sum()
        if t % 50 == 49:
            hist[t // 50] = hab.mean(), fit.mean() / G
    return hist


def one(j):
    name, G, k, mu, P, start, s, fair = j
    from toe_pass13133_map import read, world

    r = np.random.default_rng([s, 5])
    N, nb, D = world(2)
    X = r.integers(0, 2, (N, G + 200)).astype(np.int8)
    hab = (r.random(N) < start).astype(np.int8)
    goal = r.integers(0, 2, G).astype(np.int8)
    h = run(X, hab, goal, nb, G, k, mu, P, 2000, s, fair)
    m = read(X[:, G:], D, 8, r)
    return dict(fair=fair, name=name, G=G, k=k, mu=mu, P=P, start=start, seed=s, mixers=h[:, 0].tolist(), fit=h[:, 1].tolist(), map=m)


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] == "rare":
    J = [(nm, 40, k, 0.002, P, st, s, fr) for s in range(int(sys.argv[1])) for nm, k, P in (("no task", 0.0, 0), ("fixed goal", 0.3, 0), ("goal moves slowly", 0.3, 40), ("goal moves fast", 0.3, 5)) for st, fr in ((0.02, 2), (0.5, 3))]
    with Pool(6) as p:
        R = p.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13134_sex3.json", "w"), indent=1)
    for nm in dict.fromkeys(r["name"] for r in R):
        for fr in (2, 3):
            q = [r for r in R if (r["name"], r["fair"]) == (nm, fr)]
            print(nm, {2: "good mate, 2% at start", 3: "good mate, costly"}[fr], "mixers", [round(float(np.mean(r["mixers"][-10:])), 2) for r in q], "fit", [round(float(np.mean(r["fit"][-10:])), 2) for r in q], "dim", [round(r["map"]["dim"], 2) for r in q], flush=True)
elif __name__ == "__main__" and len(sys.argv) > 2:
    J = [(f"G{G} k{k} P{P}", G, k, 0.002, P, 0.5, s, fr) for s in range(int(sys.argv[1])) for G, k, P in ((40, 0.3, 5), (200, 0.3, 40), (200, 0.3, 5), (200, 0.3, 1), (200, 1.0, 1)) for fr in (1, 2)]
    with Pool(6) as p:
        R = p.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13134_sex2.json", "w"), indent=1)
    for nm in dict.fromkeys(r["name"] for r in R):
        for fr in (1, 2):
            q = [r for r in R if (r["name"], r["fair"]) == (nm, fr)]
            print(nm, {1: "any mate", 2: "good mate"}[fr], "mixers", [round(float(np.mean(r["mixers"][-10:])), 2) for r in q], "fit", [round(float(np.mean(r["fit"][-10:])), 2) for r in q], "dim", [round(r["map"]["dim"], 2) for r in q], "joined", [round(r["map"]["joined"], 2) for r in q], flush=True)
elif __name__ == "__main__":
    J = []
    for s in range(int(sys.argv[1])):
        for nm, k, P in (("no task", 0.0, 0), ("fixed goal", 0.3, 0), ("goal moves slowly", 0.3, 40), ("goal moves fast", 0.3, 5)):
            J += [(nm, 40, k, 0.002, P, 0.5, s, 1), (nm, 40, k, 0.002, P, 0.02, s, 1)]
            if s == 0:
                J.append((nm, 40, k, 0.002, P, 0.5, s, 0))
    with Pool(6) as p:
        R = p.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13134_sex.json", "w"), indent=1)
    for nm in ("no task", "fixed goal", "goal moves slowly", "goal moves fast"):
        for fair, st in ((1, 0.5), (1, 0.02), (0, 0.5)):
            q = [r for r in R if (r["name"], r["start"], r["fair"]) == (nm, st, fair)]
            print(nm, "fair" if fair else "costly", st, "mixers", [round(float(np.mean(r["mixers"][-10:])), 2) for r in q], "fit", [round(float(np.mean(r["fit"][-10:])), 2) for r in q], "dim", [round(r["map"]["dim"], 2) for r in q], "joined", [round(r["map"]["joined"], 2) for r in q], flush=True)
