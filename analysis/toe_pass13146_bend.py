"""Pass 13146a2: how far does a lump bend space?  Curvature at a text = half the sum over its pairs of (2 pi - families * angle), angle = arccos(1/3).
Average over runs, by number of steps from the lump, minus runs without a lump.  Also: number of texts within r steps.
Exact: the sum of all curvatures = 2 pi pairs - 6 angle families = 2 pi (texts + families) - 6 angle families: only counting.
usage: bend.py PATTERN SEEDS   (files PATTERN_w_seed)"""
import json
import sys

import numpy as np

TH = np.arccos(1 / 3)


def read(p):
    e = np.array([list(map(int, x.split())) for x in open(p).read().strip().split("\n")[1:]])
    n = e[:, :2].max() + 1
    K = np.bincount(np.r_[e[:, 0], e[:, 1]], np.tile(2 * np.pi - e[:, 2] * TH, 2) / 2, n)
    nb = [[] for _ in range(n)]
    for a, b, _ in e.tolist():
        nb[a].append(b)
        nb[b].append(a)
    return K, nb, e


def shells(K, nb, src):
    d = {src: 0}
    f = [src]
    s = [[K[src]]]
    while f:
        g = []
        for a in f:
            for b in nb[a]:
                if b not in d:
                    d[b] = len(s)
                    g.append(b)
        if g:
            s.append([K[a] for a in g])
        f = g
    return np.array([sum(x) for x in s][:12]), np.array([len(x) for x in s][:12])


if __name__ == "__main__":
    pat, seeds = sys.argv[1], sys.argv[2].split(",")
    src = int(open(sys.argv[3]).read().split()[0])
    res = {}
    for w in ("0", "-2", "1"):
        k, c = zip(*(shells(*read(f"{pat}_{w}_{s}")[:2], src) for s in seeds))
        res[w] = (np.array(k), np.array(c))
        K, nb, e = read(f"{pat}_{w}_{seeds[0]}")
        P, F = len(e), e[:, 2].sum() / 6
        assert abs(K.sum() - (2 * np.pi * P - 6 * TH * F)) < 1e-6
    out = dict(all_curvature_is_counting=True)
    for w in ("-2", "1"):
        dk, dc = res[w][0] - res["0"][0].mean(0), res[w][1] - res["0"][1].mean(0)
        er = lambda a, b: np.sqrt(a.var(0, ddof=1) / len(a) + b.var(0, ddof=1) / len(b))
        out[w] = dict(curvature=dk.mean(0).tolist(), curvature_err=er(res[w][0], res["0"][0]).tolist(), total=np.cumsum(dk.mean(0)).tolist(), texts=dc.mean(0).tolist(), texts_err=er(res[w][1], res["0"][1]).tolist())
        print("lump", w, "extra curvature by step", dk.mean(0).round(2).tolist(), "+-", er(res[w][0], res["0"][0]).round(2).tolist())
        print("    summed", np.cumsum(dk.mean(0)).round(2).tolist(), "texts", dc.mean(0).round(1).tolist(), "+-", out[w]["texts_err"] and np.round(out[w]["texts_err"], 1).tolist())
    json.dump(out, open("../data/toe_pass13146_bend.json", "w"), indent=1)
