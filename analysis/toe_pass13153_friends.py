"""Pass 13153g: who may be partners?
part law  : random round lists.  hull = no fifth text lies in the ball of a family.  Then ONE wrong swap (two families sharing a triangle -> three families around a new pair).
            Number of waves with inertia of the wrong sign, before and after.
part waves: births while waves pass as in tents.py, but swaps go on until the list is the hull again (birth places that would end a friendship are passed over).
usage: friends.py law N SEEDS | waves SEED TICK ROUNDS BIRTHS"""
import copy
import json
import sys
from itertools import combinations

import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial import ConvexHull
from toe_pass13151_curved import ETA
from toe_pass13151_rule import World, sphere
from toe_pass13152_tents import Front, key, waves
from toe_pass13152_time import share
from toe_pass13153_inertia import inertia


def pairs(T):
    return {tuple(p) for t in T for p in combinations(sorted(map(int, t)), 2)}


if __name__ == "__main__":
    if sys.argv[1] == "law":
        N, rows = int(sys.argv[2]), []
        for seed in range(1, int(sys.argv[3]) + 1):
            rng = np.random.default_rng(seed)
            Y = rng.normal(size=(N, 4))
            Y /= np.linalg.norm(Y, axis=1)[:, None]
            if seed % 2:
                Y = sphere(N, seed)[0]
            T = np.sort(ConvexHull(Y).simplices, 1)
            if np.linalg.eigvalsh(np.einsum("bic,bjc->bij", Y[T], Y[T])).min() < 0 or (ConvexHull(Y).equations[:, 4] >= 0).any():
                continue
            E = pairs(T)
            good = inertia(Y, T)["wrong_sign"]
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
            else:
                continue
            S = {tuple(t) for t in T.tolist()} - set(tri[q])
            S |= {key(*[u for u in q if u != w], d, e) for w in q}
            # how far the fifth text is inside the ball of a family (0 = on it)
            n = np.linalg.solve(Y[list(tri[q][0])], np.ones(4))
            bad = inertia(Y, np.array(sorted(S)))
            rows.append(dict(seed=seed, even=bool(seed % 2), hull=good, swapped=bad["wrong_sign"], least=bad["least"], depth=float(1 - n @ Y[e])))
        out = dict(texts=N, lists=len(rows), hull_wrong=[r["hull"] for r in rows], swapped_wrong=[r["swapped"] for r in rows], rows=rows)
        print({k: v for k, v in out.items() if k != "rows"}, flush=True)
        json.dump(out, open(f"../data/toe_pass13153_friends_law_{N}.json", "w"), indent=1)
        sys.exit()
    seed, dt, rounds, births = int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    N = 120
    Y, T = sphere(N, seed)
    T = np.sort(T, 1)
    w = World(T, N)
    i, j = w.E.T
    l = np.arccos((Y[i] * Y[j]).sum(1))
    P, _ = share(w.E, l, N)
    H = w.second(l)
    H = (H + H.T) / 2
    A = P.T @ H
    W = np.linalg.pinv(A @ P, rcond=1e-9, hermitian=True)
    e, v = np.linalg.eigh(-(H - A.T @ W @ A))
    v = v[:, e > 1e-8][:, :10]
    v = v - P @ (W @ (A @ v))
    dl = v / l[:, None]
    dl /= np.sqrt((dl**2).mean(0))
    f = Front(Y, T, 0.0, -np.sin(l)[:, None] * dl * l[:, None], w.E, 10)
    f.kick, f.dt, f.low = 0.0, dt, 1e-3
    rng = np.random.default_rng(seed)
    rows, made, passed = [], 0, 0
    for r in range(rounds):
        for u in rng.permutation(len(f.Y)):
            f.tent(int(u), (r + 1) * dt - f.t[u])
        c, left, _ = waves(f, N, dl, l, w.E)
        d = np.diag(c)
        rows.append([(r + 1) * dt, float(d.mean()), float(d.std()), float(left), len(f.Y), len(f.x) - 4 * len(f.Y) + 10, float(f.worst)])
        for _ in range(2 if made < births else 0):
            while True:  # tried on a copy first
                g = copy.deepcopy(f)
                q = sorted(g.T)[rng.integers(len(g.T))]
                g.birth(q, rng)
                goal = {key(*map(int, t)) for t in ConvexHull(np.array(g.Y)).simplices}
                if not set(g.x) <= pairs(goal):
                    passed += 1
                    continue
                going = True
                while going and g.T != goal:
                    going = False
                    want = pairs(goal) - set(g.x)
                    tri = {}
                    for t in g.T:
                        for tr in combinations(t, 3):
                            tri.setdefault(tr, []).append(t)
                    for tr, two in sorted(tri.items()):
                        if key(*(set(two[0]) ^ set(two[1]))) in want and g.flip(tr, "straight", rng):
                            going = True
                            break
                if g.T == goal:
                    f = g
                    made += 1
                    break
                passed += 1
    out = dict(seed=seed, tick=dt, births=made, passed_over=passed, new_pairs=f.free, wrong_sign=inertia(np.array(f.Y), np.array(sorted(f.T)))["wrong_sign"], rows=rows)
    print({k: v for k, v in out.items() if k != "rows"})
    for q in rows[:: max(1, rounds // 6)] + [rows[-1]]:
        print([float("%.4g" % z) for z in q])
    json.dump(out, open(f"../data/toe_pass13153_friends_waves_{seed}_{dt}_{rounds}_{births}.json", "w"), indent=1)
