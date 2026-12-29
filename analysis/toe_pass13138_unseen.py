"""Pass 13138e: a fact nobody can look up, not even rarely - but it matters: who acts on the wrong belief dies with chance d per round.
Sheet 30 x 30.  A share q are liars: they know, act right, and say the opposite.  The fact changes every P rounds.
All honest texts change their mind at random with chance 0.002.  A free place gets the child of a random living neighbour (liar or honest
is inherited); a child starts with its parent's belief.  Every round an honest text meets one neighbour with chance 0.3 and
 none : learns nothing      words: takes what the neighbour SAYS      deeds: takes what the neighbour DOES
 old  : takes what the neighbour does if that one has done it for longer than I have done mine (years survived with this belief)
To keep the share of liars fixed, only honest texts die and a child in an honest place is honest."""
import json
from multiprocessing import Pool

import numpy as np
from numba import njit

S = 30


@njit(cache=True)
def run(rule, q, d, P, T, seed):
    np.random.seed(seed)
    N = S * S
    liar = np.random.random(N) < q
    b = np.where(np.random.random(N) < 0.5, 1, -1)
    age = np.zeros(N)
    truth = 1
    h = np.zeros(20)
    n = np.zeros(20)
    dead = 0
    for t in range(T):
        if t % P == 0:
            truth = -truth
            for i in range(N):
                if liar[i]:
                    b[i], age[i] = truth, 0
        for _ in range(N):
            i = np.random.randint(N)
            age[i] += 1
            if liar[i]:
                continue
            x, y = i // S, i % S
            k = np.random.randint(4)
            j = ((x + (k == 0) - (k == 1)) % S) * S + (y + (k == 2) - (k == 3)) % S
            if b[i] != truth and np.random.random() < d:
                b[i], age[i] = b[j], age[j]
                dead += t >= T // 2
                continue
            if np.random.random() < 0.002:
                b[i], age[i] = -b[i], 0
            if np.random.random() < 0.3:
                if rule == 1:
                    w = -b[j] if liar[j] else b[j]
                    if w != b[i]:
                        b[i], age[i] = w, 0
                elif rule == 2 or (rule == 3 and age[j] > age[i]):
                    if b[j] != b[i]:
                        b[i], age[i] = b[j], (age[j] if rule == 3 else 0)
        if t >= T // 2:
            z = (t % P) * 20 // P
            for i in range(N):
                if not liar[i]:
                    h[z] += b[i] == truth
                    n[z] += 1
    return h / n, dead / (n.sum())


def one(a):
    rule, q, d, P, s = a
    h, m = run(rule, q, d, P, 16 * P, s)
    return dict(rule=("none", "words", "deeds", "old")[rule], liars=q, danger=d, period=P, seed=s, right=float(h.mean()), end=float(h[-5:].mean()), deaths=float(m))


if __name__ == "__main__":
    A = [(r, q, d, P, s) for s in range(3) for r in range(4) for q in (0.0, 0.1, 0.3, 0.6) for d in (0.0, 0.01, 0.05) for P in (500, 2000)]
    with Pool(4) as p:
        R = p.map(one, A, chunksize=1)
    json.dump(R, open("../data/toe_pass13138_unseen.json", "w"), indent=1)
    for P in (500, 2000):
        for d in (0.0, 0.01, 0.05):
            for q in (0.0, 0.1, 0.3, 0.6):
                print("period", P, "danger", d, "liars", q, {r: tuple(round(float(np.mean([x[k] for x in R if (x["rule"], x["liars"], x["danger"], x["period"]) == (r, q, d, P)])), 3) for k in ("right", "end")) for r in ("none", "words", "deeds", "old")}, flush=True)
