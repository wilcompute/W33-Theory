"""Pass 13154c: why does one wrong partnership make one wave of negative inertia, and why not always?
Take a list as in friends.py law with ONE wrong swap (texts a b c | d e).  Slide text e outward until it leaves the ball of a b c d (depth 0) and a little beyond, keep both lists, and watch
the inertia of the waves; also the signed volume of the tile (4-simplex) a b c d e.     usage: ball.py N SEED"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.spatial import ConvexHull
from toe_pass13151_rule import sphere
from toe_pass13152_tents import key
from toe_pass13153_friends import pairs
from toe_pass13153_inertia import inertia


def case(N, seed):
    rng = np.random.default_rng(seed)
    Y = rng.normal(size=(N, 4))
    Y /= np.linalg.norm(Y, axis=1)[:, None]
    if seed % 2:
        Y = sphere(N, seed)[0]
    T = np.sort(ConvexHull(Y).simplices, 1)
    E = pairs(T)
    tri = {}
    for t in map(tuple, T.tolist()):
        for q in combinations(t, 3):
            tri.setdefault(q, []).append(t)
    for q in rng.permutation(len(tri)):
        q = list(tri)[q]
        d, e = [next(iter(set(t) - set(q))) for t in tri[q]]
        c = np.linalg.solve(np.array([*Y[list(q)], Y[d]]).T, Y[e])
        if key(d, e) not in E and c[3] < 0 and (c[:3] > 0.05).all():
            break
    S = {tuple(t) for t in T.tolist()} - set(tri[q])
    S |= {key(*[u for u in q if u != w], d, e) for w in q}
    return Y, T, np.array(sorted(S)), q, d, e


if __name__ == "__main__":
    N, seed = int(sys.argv[1]), int(sys.argv[2])
    Y, T, S, q, d, e = case(N, seed)
    n = np.linalg.solve(Y[[*q, d]], np.ones(4))
    # direction along which the depth 1 - n.y changes fastest
    rows = []
    y0 = Y[e].copy()
    g = n - (n @ y0) * y0
    g /= np.linalg.norm(g)
    f = lambda a: 1 - n @ (np.cos(a) * y0 + np.sin(a) * g)
    al = np.linspace(-0.3, np.pi / 2, 4000)
    zero = al[np.argmin(abs(np.array([f(a) for a in al])))]
    for a in np.r_[zero * np.linspace(0, 0.98, 11), zero + 0.02, zero + 0.06]:
        Z = Y.copy()
        Z[e] = np.cos(a) * y0 + np.sin(a) * g
        r, h = inertia(Z, S), inertia(Z, T)
        rows.append([float(f(a)), r["wrong_sign"], r["least"], h["wrong_sign"], h["least"]])
    print(seed, "slide", round(float(zero), 3))
    for r in rows:
        print([float("%.3g" % z) for z in r])
    json.dump(dict(texts=N, seed=seed, rows=rows), open(f"../data/toe_pass13154_ball_{N}_{seed}.json", "w"), indent=1)
