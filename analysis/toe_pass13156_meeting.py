"""Pass 13156e: how many must meet?  13155 asked whether empty places of a horizon fill when 2 or 3 of them meet.  Count it: a round world of N texts whose list was only stacked (every newborn has just its
four partners), then every local swap that heals a family (2 families -> 3 or 3 -> 2, a text inside the ball of a neighbour family) happens at random, each with the same chance per time.
Missing pairs u = pairs of the healed list - pairs now.   du/dt ~ - u^p ?     usage: meeting.py N SEED"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.spatial import ConvexHull

N, seed = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(seed)
Y = rng.normal(size=(N, 4))
Y /= np.linalg.norm(Y, axis=1)[:, None]
s = np.linalg.svd(np.eye(5) - 0.2)[0][:, :4]
Y[:5] = s / np.linalg.norm(s, axis=1)[:, None]
T, tri = set(), {}
k = lambda *q: tuple(sorted(q))


def put(q):
    T.add(q)
    for t in combinations(q, 3):
        tri.setdefault(t, set()).add(q)


def cut(q):
    T.discard(q)
    for t in combinations(q, 3):
        tri[t].discard(q)
        if not tri[t]:
            del tri[t]


for q in combinations(range(5), 4):
    put(q)
for v in range(5, N):
    A = list(T)
    c = np.linalg.solve(Y[np.array(A)].transpose(0, 2, 1), np.repeat(Y[v][None, :, None], len(A), 0))[..., 0]
    q = A[int(np.argmax(c.min(1)))]
    cut(q)
    for u in q:
        put(k(*(set(q) - {u}), v))


def look(t):
    """can this wall be healed?  returns kind and what to do"""
    a, b = tri[t]
    d, e = (set(a) - set(t)).pop(), (set(b) - set(t)).pop()
    n = np.linalg.solve(Y[list(a)], np.ones(4))
    if n @ Y[e] <= 1 + 1e-12:
        return None  # nobody inside the ball
    c = np.linalg.solve(np.array([Y[u] for u in t] + [Y[d]]).T, Y[e])
    low = [t[i] for i in range(3) if c[i] < 0]
    if not low:
        return ("2-3", t, d, e) if k(d, e) not in E else None
    if len(low) == 1:
        o = [u for u in t if u != low[0]]
        x = k(*o, d, e)
        return ("3-2", o, low[0], d, e) if x in T and E[k(*o)] == 3 else None
    return None


E = {}
for q in T:
    for e in combinations(q, 2):
        E[e] = E.get(e, 0) + 1
goal = len({e for q in ConvexHull(Y).simplices for e in combinations(sorted(map(int, q)), 2)})
ready = {t: r for t in tri if (r := look(t))}
time, rows = 0.0, [[0.0, goal - len(E), len(ready)]]
while ready and len(rows) < 40 * N:
    time += rng.exponential(1 / len(ready))
    ts = list(ready)
    r = ready[ts[rng.integers(len(ts))]]
    if r[0] == "2-3":
        _, t, d, e = r
        old, new = [k(*t, d), k(*t, e)], [k(*(set(t) - {u}), d, e) for u in t]
    else:
        _, o, x, d, e = r
        old, new = [k(*o, x, d), k(*o, x, e), k(*o, d, e)], [k(o[0], x, d, e), k(o[1], x, d, e)]
    for q in old:
        cut(q)
        for z in combinations(q, 2):
            E[z] -= 1
            if not E[z]:
                del E[z]
    for q in new:
        put(q)
        for z in combinations(q, 2):
            E[z] = E.get(z, 0) + 1
    # only walls that touch the changed texts can change their mind
    near = {t for q in old + new for z in combinations(q, 3) for t in (z,)}
    pair = {z for q in old + new for z in combinations(q, 2)}
    near |= {t for q in new for z in combinations(q, 3) if z in tri for p in tri[z] for t in combinations(p, 3)}
    near |= {t for t in list(ready) if any(z in pair for z in combinations(t, 2))}
    for t in near:
        ready.pop(t, None)
        if t in tri and (g := look(t)):
            ready[t] = g
    rows.append([time, goal - len(E), len(ready)])
R = np.array(rows)
out = dict(texts=N, seed=seed, pairs_goal=goal, missing_start=int(R[0, 1]), missing_end=int(R[-1, 1]), swaps=len(R) - 1, healed=not ready)
# rate of healing against what is missing, between 60 and 3 per cent of the start
u = R[:, 1] / R[0, 1]
lev = np.array([0.8, 0.6, 0.45, 0.34, 0.25, 0.19, 0.14, 0.1, 0.075, 0.055, 0.04, 0.03])
at = np.array([R[np.argmax(u <= z), 0] if (u <= z).any() else np.nan for z in lev])
rate, mid = (lev[:-1] - lev[1:]) / np.diff(at), np.sqrt(lev[:-1] * lev[1:])
ok = np.isfinite(rate) & (rate > 0)
for nm, z in (("order_early", ok & (mid > 0.25)), ("order_late", ok & (mid < 0.25))):
    out[nm] = float(np.polyfit(np.log(mid[z]), np.log(rate[z]), 1)[0]) if z.sum() > 2 else None
out["curve"] = [[float(a), float(b)] for a, b in zip(lev, at)]
print(out)
json.dump(out, open(f"../data/toe_pass13156_meeting_{N}_{seed}.json", "w"), indent=1)
