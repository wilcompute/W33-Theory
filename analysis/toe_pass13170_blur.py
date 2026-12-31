"""Pass 13170 A: which law wins if the exchange lengths come from a real tree and the clock is blurred?
Tree: one place splits into five, every branch equally likely, waiting times by chance (Yule; mean 1/k with k branches).  Way between two places = 2 x age of their last
common ancestor.  odds of an exchange 2^(-way/unit).  The clock tells two ways apart only if they differ by more than its blur b:
overlap of two ways = exp(-(difference/b)^2/2).   chance to keep a law = sum over pairs of exchanges with the same end of sqrt(w w') overlap (divided by the total).
b may be fixed ("same blur") or grow with the way ("share of the way", as in most clocks: Weber).   usage: blur.py"""
import json
from collections import Counter
from itertools import combinations
import numpy as np
from toe_pass13166_rivals import union
from incidence import edges
P, w0, tet = union(); n = P.shape[1]; ix = {e: i for i, e in enumerate(edges)}
SAME = np.stack([P[a] == P[b] for a in range(10) for b in range(10)], 1).reshape(n, 10, 10); KEEP = (P == np.arange(n)).T.astype(float)
FAM = np.array([0] * 40 + [1] * 36 + [2] * 27)


def tree(r):
    age = np.zeros(10); bl = [[i] for i in range(5)]; t = r.exponential(1 / 5)
    while len(bl) > 1:
        k = len(bl); a, b = r.choice(k, 2, replace=False)
        for i in bl[a]:
            for j in bl[b]: age[ix[tuple(sorted((i, j)))]] = t
        last = sorted((len(bl[a]), len(bl[b]))); bl = [c for q, c in enumerate(bl) if q not in (a, b)] + [bl[a] + bl[b]]; t += r.exponential(1 / (k - 1)) if k > 2 else 0
    return age, last[0]


def winner(age, unit, b, rel):
    w = 2.0 ** (-2 * age / unit); w /= w.sum(); d = abs(age[:, None] - age[None]) * 2; s = b * (age[:, None] + age[None]) if rel else b
    G = np.sqrt(np.outer(w, w)) * np.exp(-.5 * (d / np.maximum(s, 1e-9)) ** 2); tot = (SAME * G).sum((1, 2)); kept = np.einsum("za,ab,zb->z", KEEP, G, KEEP); mu = 1 - kept / tot
    m = mu.min(); return FAM[np.nonzero(mu < m + 1e-9)[0][0]], m


if __name__ == "__main__":
    r = np.random.default_rng(1); T = [tree(r) for _ in range(1500)]; out = []; print("first split 4+1:", np.mean([k == 1 for _, k in T]))
    for rel in (False, True):
        for unit in (.3, 1, 3):
            for b in (.01, .1, .2, .3, .5, 1., 3.):
                c = Counter(); f = Counter()
                for a, k in T: x, m = winner(a, unit, b, rel); c[x] += 1; f[(x, k)] += 1
                out.append(dict(blur="share of the way" if rel else "same", unit=unit, b=b, SU3=c[0] / len(T), SU6=c[1] / len(T), SO10=c[2] / len(T), SU3_given_41=f[(0, 1)] / max(1, sum(v for k, v in f.items() if k[1] == 1))))
    json.dump(out, open("../data/toe_pass13170_blur.json", "w"), indent=1)
    for q in out: print(q["blur"][:5], q["unit"], q["b"], *(round(q[k], 2) for k in ("SU3", "SU6", "SO10", "SU3_given_41")))
