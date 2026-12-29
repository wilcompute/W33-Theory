"""Pass 13139d3: the invented three-letter space against the real crystal Zr4Al3 (pattern Z): hexagonal, c/a = .99, places
(1/2,0,1/2)x3, (1/3,2/3,0)x2, (0,0,+-1/4).  Delaunay partners; texts within 1..4 steps for each kind of place, in both.
Light on it: lowest wave band along the axis and across."""
import json
from collections import Counter

import numpy as np
from scipy.spatial import Delaunay
from toe_pass13139_invent import grow


def crystal(n=9):
    f = np.array([(0.5, 0, 0.5), (0, 0.5, 0.5), (0.5, 0.5, 0.5), (1 / 3, 2 / 3, 0), (2 / 3, 1 / 3, 0), (0, 0, 0.25), (0, 0, 0.75)])
    A = np.array([(1, 0, 0), (-0.5, 3**0.5 / 2, 0), (0, 0, 0.993)])
    P = np.concatenate([f + v for v in np.ndindex(n, n, n)]) @ A
    T = Delaunay(P + np.random.default_rng(0).normal(0, 1e-7, P.shape)).simplices
    e = np.unique(np.sort(np.concatenate([T[:, [a, b]] for a in range(4) for b in range(a + 1, 4)]), 1), axis=0)
    c = np.linalg.norm(P - np.array([n / 2, n / 2, n / 2]) @ A, axis=1)
    link = [set() for _ in P]
    for a, b in e:
        link[a].add(int(b))
        link[b].add(int(a))
    return P, link, np.argsort(c)


def balls(link, v, m=4):
    seen, fr, g = {v}, {v}, []
    for _ in range(m):
        fr = {y for q in fr for y in link[q]} - seen
        seen |= fr
        g.append(len(seen))
    return tuple(g)


if __name__ == "__main__":
    P, link, order = crystal()
    real = Counter((len(link[v]), balls(link, v)) for v in order[:21])
    R = json.load(open("../data/toe_pass13139_invent.json"))
    same, seen = [], 0
    for w in R:
        for x in w["found"]:
            if x["letters_used"] != 3 or x["goes_on"][1] != "flat?":
                continue
            rule = {(tuple(a), b): c for a, b, c in x["table"]}
            n, how, _, W = grow(rule, {(a, b): c for a, b, c in x["pairs"]}, w["K"], 4000, np.random.default_rng(0), x["start"])
            g = {(len(W[1][v]), balls(W[1], v)) for v in range(4)}  # the first family
            same.append(g <= set(real))
            seen |= 0
    print("real crystal", dict(real), "\ninvented worlds with the same counts", sum(same), "of", len(same))
    c = order[:7]
    B = {}
    cell = P[c]
    f = []
    # wave speeds from the harmonic (cell problem) limit: rayleigh quotient of the lowest band
    f0 = np.array([(0.5, 0, 0.5), (0, 0.5, 0.5), (0.5, 0.5, 0.5), (1 / 3, 2 / 3, 0), (2 / 3, 1 / 3, 0), (0, 0, 0.25), (0, 0, 0.75)])
    mid = 7 * (4 * 81 + 4 * 9 + 4)
    bond = [(i, w % 7, P[w] - P[mid + i]) for i in range(7) for w in link[mid + i]]

    def w(k):
        H = np.zeros((7, 7), complex)
        for i, j, d in bond:
            H[i, i] += 1
            H[i, j] -= np.exp(1j * (k @ d))
        return float(np.sqrt(np.linalg.eigvalsh(H)[0]))

    k = 1e-3
    s = [w(k * np.array(v)) / k for v in ((1.0, 0, 0), (0, 1.0, 0), (0, 0, 1.0))]
    print("wave speeds x, y, axis", np.round(s, 5))
    json.dump(dict(real=[[a, list(b), n] for (a, b), n in real.items()], same=int(sum(same)), of=len(same), speeds=s), open("../data/toe_pass13139_real.json", "w"), indent=1)
