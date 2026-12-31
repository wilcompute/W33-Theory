"""Pass 13166 A: can the law of forces be inherited and repaired?

E6 has 40 ways to hold SU(3)^3 (A2^3 subsystems = points of W(3,3)).  The ten exchange mirrors
move them.  Every cell of a cubic world carries one of the 40 as its 'law'.  One step per cell:
with chance eps an exchange happens (mirror drawn with the other track's odds 1/8, 1/16) and
the law is carried along; otherwise the cell repairs itself: it takes the law most common
among its six neighbours (itself decides a tie).
usage: law.py table | run L eps seed start | tree
"""
import json, os, sys
from itertools import combinations
import numpy as np
from toe_pass13165_gates import closure, kind
from clock import labels, branches
from incidence import pentagram, edges

HERE = os.path.dirname(os.path.abspath(__file__))


def laws():
    R = np.array(pentagram()["doubled_E7_roots"], dtype=np.int64)
    A = closure(R); pos = {}
    for i, r in enumerate(A): pos[tuple(r)] = i
    ip = A @ A.T // 4
    planes = set()
    for i in range(72):
        for j in range(72):
            if ip[i, j] == -1:
                k = pos[tuple(-A[i] - A[j])]
                planes.add(frozenset([i, j, k, pos[tuple(-A[i])], pos[tuple(-A[j])], pos[tuple(-A[k])]]))
    planes = list(planes)
    ort = lambda p, q: not ip[np.ix_(sorted(p), sorted(q))].any()
    S = set()
    for a in planes:
        near = [b for b in planes if ort(a, b)]
        for b, c in combinations(near, 2):
            if ort(b, c): S.add(a | b | c)
    S = sorted(S, key=sorted); assert len(S) == 40
    idx = {s: i for i, s in enumerate(S)}
    perms = []
    for r in R:
        m = [pos[tuple(v - (v @ r // 4) * r)] for v in A]
        perms.append([idx[frozenset(m[x] for x in s)] for s in S])
    P = np.array(perms); w = 2.0 ** (-branches() / 2)
    tet = [idx[frozenset(pos[tuple(v)] for v in closure(R[[i for i, e in enumerate(edges) if x not in e]]))] for x in range(5)]
    return S, P, w, tet


def table():
    S, P, w, tet = laws()
    mut = np.array([(w * (P[:, z] != z)).sum() for z in range(40)])
    fixed = np.array([(P[:, z] == z).sum() for z in range(40)])
    T = sum(a * np.eye(40)[p] for a, p in zip(w, P))
    ev = np.sort(np.linalg.eigvalsh(T))[::-1]
    c = [i for i in range(40) if mut[i] == mut.min()]
    out = dict(mutation=mut.tolist(), mirrors_that_keep_it=fixed.tolist(), tetrahedra=tet, short_tetrahedron=[t for t in tet if abs(mut[t] - .25) < 1e-12],
               most_faithful=c, second_eigenvalue=float(ev[1]), distinct=sorted({float(x): int((mut == x).sum()) for x in mut}.items()),
               branching_needed=float(1 / ev[1] ** 2), branching_here=float(2 ** (1 / 12.5)))
    json.dump(out, open(HERE + "/../data/toe_pass13166_law_table.json", "w"), indent=1)
    return out


def odds(name, w):
    """controls: which exchanges are the frequent ones"""
    if name == "theirs": return w
    if name == "equal": return np.full(10, .1)
    fast = dict(edge_and_triangle=lambda e: e not in [(0, 4), (1, 2), (1, 3), (2, 3)], other_tetrahedron=lambda e: 2 not in e)[name]
    v = np.array([.125 if fast(e) else .0625 for e in edges]); assert abs(v.sum() - 1) < 1e-12; return v


def run(L, eps, seed, start, steps=600, which="theirs", cool=None):
    S, P, w, tet = laws(); w = odds(which, w); T0 = json.load(open(HERE + "/../data/toe_pass13166_law_table.json"))["most_faithful"][0]
    rng = np.random.default_rng(seed)
    x = rng.integers(0, 40, (L, L, L)) if start == "random" else np.full((L, L, L), T0 if start == "faithful" else int(start))
    PT = P; cw = np.cumsum(w); par = np.indices((L, L, L)).sum(0) % 2; trace = []
    e0 = eps
    for t in range(steps):
        if cool: eps = e0 + (cool - e0) * min(1, t / (0.8 * steps))
        for q in (0, 1):
            nb = np.stack([np.roll(x, s, a) for a in range(3) for s in (1, -1)])
            cnt = (nb[:, None] == nb[None]).sum(1) + 0.5 * (nb == x) + 1e-3 * rng.random(nb.shape)
            own = (nb == x).sum(0) + 0.5
            m = cnt.max(0); best = np.take_along_axis(nb, cnt.argmax(0)[None], 0)[0]
            rep = np.where(own >= m - 1e-2, x, best)
            g = np.searchsorted(cw, rng.random(x.shape)); g = np.minimum(g, 9)
            new = np.where(rng.random(x.shape) < eps, PT[g, x], rep)
            x = np.where(par == q, new, x)
        if t % 10 == 9:
            c = np.bincount(x.ravel(), minlength=40); trace.append([int(c.argmax()), float(c.max() / x.size)])
    tail = trace[len(trace) // 2:]
    mu = np.array([sum(a for a, p in zip(w, P) if p[z] != z) for z in range(40)])
    return dict(odds=which, cooled_to=cool, is_tetrahedron=trace[-1][0] in tet, is_a_most_faithful=bool(mu[trace[-1][0]] < mu.min() + 1e-9), lowest_mutation=float(mu.min()), how_many_lowest=int((mu < mu.min() + 1e-9).sum()), final_share=trace[-1][1], L=L, eps=e0, seed=seed, start=start, winner=trace[-1][0], share=float(np.mean([b for _, b in tail])), faithful=trace[-1][0] == T0,
                winner_mutation=float(sum(a for a, p in zip(w, P) if p[trace[-1][0]] != trace[-1][0])), trace=trace[::6])


if __name__ == "__main__":
    if sys.argv[1] == "table":
        o = table(); o.pop("mutation"); print(o)
    elif sys.argv[1] == "extra":
        k = sys.argv[2]; rows = []
        if k == "seeds": rows = [run(20, .3, s, "random", 300) for s in range(11, 21)]
        if k == "cool": rows = [run(24, .4, s, "random", 500, cool=.01) for s in (1, 2, 3, 4)]
        if k == "odds": rows = [run(20, .35, s, "random", 400, which=o) for o in ("equal", "edge_and_triangle", "other_tetrahedron") for s in (1, 2, 3)]
        for r in rows: r.pop("trace")
        json.dump(rows, open(HERE + f"/../data/toe_pass13166_law_{k}.json", "w"), indent=1)
        for r in rows: print({a: r[a] for a in ("odds", "seed", "winner", "faithful", "is_tetrahedron", "is_a_most_faithful", "winner_mutation", "lowest_mutation", "how_many_lowest", "final_share")})
    else:
        L, eps, s, st = int(sys.argv[2]), [float(v) for v in sys.argv[3].split(",")], [int(v) for v in sys.argv[4].split(",")], sys.argv[5]
        rows = [run(L, e, k, st, int(sys.argv[6]) if len(sys.argv) > 6 else 600) for e in eps for k in s]
        json.dump(rows, open(HERE + f"/../data/toe_pass13166_law_{st}_{L}_{sys.argv[3].replace(',', '-')}.json", "w"))
        for r in rows: r.pop("trace"); print(r)
