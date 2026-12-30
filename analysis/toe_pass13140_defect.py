"""Pass 13140a: a mistake in a finished space.  Torus of the invented pattern Z (or A15).  Families may only be re-dealt:
2 families sharing a trio -> 3 around a new pair, and back.  Such steps never change the number of texts.
Discomfort E = sum over pairs of (distance of the number of its families from {5,6})^2; steps by chance exp(-dE/T).
 flips : a few random re-deals (mistake in the relations);  extra: one text too many;  gap: one text missing;
 two extras near each other / far; extra + gap.   Cooling to the least discomfort; motion of one extra at constant T."""
import json
import sys
from itertools import combinations
from multiprocessing import Pool

import numpy as np
from toe_pass13140_cell import torus

f = lambda d: 0 if d in (0, 5, 6) else (5 - d if d < 5 else d - 6) ** 2


class World:
    def __init__(s, T, seed):
        s.r = np.random.default_rng(seed)
        s.t, s.ix, s.e = [], {}, {}
        for t in T:
            s.add(t)
        s.E = sum(f(len(x)) for x in s.e.values())

    def add(s, t):
        s.ix[t] = len(s.t)
        s.t.append(t)
        for e in combinations(t, 2):
            s.e.setdefault(e, set()).add(t)

    def sub(s, t):
        i, l = s.ix.pop(t), s.t.pop()
        if l != t:
            s.t[i] = l
            s.ix[l] = i
        for e in combinations(t, 2):
            x = s.e[e]
            x.discard(t)
            if not x:
                del s.e[e]

    def change(s, old, new, T):
        d = {}
        for t in old:
            for e in combinations(t, 2):
                d[e] = d.get(e, 0) - 1
        for t in new:
            for e in combinations(t, 2):
                d[e] = d.get(e, 0) + 1
        dE = 0
        for e, k in d.items():
            if k:
                n = len(s.e.get(e, ()))
                dE += f(n + k) - f(n)
        if dE > 0 and (T == 0 or s.r.random() >= np.exp(-dE / T)):
            return False
        for t in old:
            s.sub(t)
        for t in new:
            s.add(t)
        s.E += dE
        return True

    def step(s, T, near=None):
        q = s.r.random(3)
        t = s.t[int(q[0] * len(s.t))]
        if q[1] < 0.5:
            a = t[int(q[2] * 4)]
            x = tuple(v for v in t if v != a)
            o = [u for u in s.e[x[:2]] if x[2] in u and u != t]
            b = next(v for v in o[0] if v not in x)
            if (min(a, b), max(a, b)) in s.e or a == b:
                return False
            return s.change([t, o[0]], [tuple(sorted((a, b, *c))) for c in combinations(x, 2)], T)
        e = tuple(combinations(t, 2))[int(q[2] * 6)]
        if len(s.e[e]) != 3:
            return False
        y = sorted({v for u in s.e[e] for v in u} - set(e))
        if len(y) != 3 or any(tuple(sorted((*y, w))) in s.ix for w in e):
            return False
        return s.change(list(s.e[e]), [tuple(sorted((*y, w))) for w in e], T)

    def insert(s, t, v):
        s.sub(t)
        for c in combinations(t, 3):
            s.add(tuple(sorted((*c, v))))
        s.E = sum(f(len(x)) for x in s.e.values())

    def remove(s, v):
        """contract v into a partner w"""
        st = [t for t in s.t if v in t]
        N = {x for t in st for x in t} - {v}
        for w in sorted(N):
            lw = {x for t in st if w in t for x in t} - {v, w}
            if not any((min(w, x), max(w, x)) in s.e for x in N - lw - {w}):
                for t in st:
                    s.sub(t)
                for t in st:
                    if w not in t:
                        s.add(tuple(sorted((*(x for x in t if x != v), w))))
                s.E = sum(f(len(x)) for x in s.e.values())
                return True
        return False

    def bad(s):
        return {v for e, x in s.e.items() if f(len(x)) for v in e}


def dist(P, A, n, a, b):
    d = P[a] - P[b]
    return float(np.linalg.norm((d - n * np.round(d / n)) @ A))


def group(W, P, A, n, far=1.3):
    """uneasy texts, split into groups that lie together -> list of (size, centre)"""
    b = sorted(v for v in W.bad() if v < len(P))
    out = []
    while b:
        g = [b.pop()]
        for a in g:
            for c in [c for c in b if dist(P, A, n, a, c) < far]:
                b.remove(c)
                g.append(c)
        x = P[g]
        out.append((len(g), x[0] + (x - x[0] - n * np.round((x - x[0]) / n)).mean(0)))
    return out


def one(a):
    pat, n, kind, seed, steps = a
    T, P, A = torus(pat, n)
    W = World(T, [seed, len(kind), n])
    N = len(P)
    assert W.E == 0
    r = W.r
    c = T[int(r.integers(len(T)))]
    near = sorted(T, key=lambda t: min(dist(P, A, n, t[0], c[0]), 9) + (len(set(t) & set(c)) > 0) * 99)
    if kind == "flips":
        k = 0
        while k < 4:
            k += W.step(50.0)
    if "extra" in kind or "extras" in kind:
        W.insert(c, N)
    if kind.startswith("two extras"):
        W.insert(near[0] if "near" in kind else near[-200], N + 1)
    if "gap" in kind:
        k = 2 if "gaps" in kind else 1
        order = r.permutation(N) if "far" in kind or kind.endswith("gap") else [v for t in near[1:] for v in t]
        if "far" in kind:
            order = [v for v in order if dist(P, A, n, v, c[0]) > 1.7]
        for v in order:
            k -= bool(k) and v in {x for t in W.t for x in t} and W.remove(int(v))
            if not k:
                break
    E0 = W.E
    hot = kind.startswith("move")
    best, path, last, tot = W.E, [], None, np.zeros(3)
    for i in range(steps):
        W.step(0.62 if hot else 0.55 * (1 - i / steps) + 0.12)
        best = min(best, W.E)
        if hot and i % 500 == 0 and W.E <= (5 if "gap" in kind else 12):
            g = group(W, P, A, n)
            if len(g) == 1:
                if last is not None:
                    d = g[0][1] - last
                    tot = tot + (d - n * np.round(d / n)) @ A
                last = g[0][1]
                path.append([i, *tot.round(3).tolist()])
    out = dict(pattern=pat, n=n, kind=kind, seed=seed, start=int(E0), least=int(best), end=int(W.E), texts=len({v for t in W.t for v in t}) - N)
    out["groups"] = [g[0] for g in group(W, P, A, n)]
    s = {}
    for (u, v), x in W.e.items():
        s[u] = s.get(u, 0) + 1
        s[v] = s.get(v, 0) + 1
    base = {}
    for t in {e for t in T for e in combinations(t, 2)}:
        base[t[0]] = base.get(t[0], 0) + 1
        base[t[1]] = base.get(t[1], 0) + 1
    h = lambda q: {k: list(q.values()).count(k) for k in set(q.values())}
    p, q = h(s), h(base)
    out["partners"] = {str(k): p.get(k, 0) - q.get(k, 0) for k in sorted(set(p) | set(q)) if p.get(k, 0) != q.get(k, 0)}
    if hot:
        out["path"] = path
    return out


KINDS = ("move extra", "move gap", "flips", "extra", "gap", "two extras near", "two extras far", "two gaps near", "extra+gap near", "extra+gap far")
if __name__ == "__main__":
    steps = int(sys.argv[1])
    J = [(p, 4, k, s, steps) for k in KINDS for p in ("Z", "A15") for s in range(4)]
    with Pool(6) as p:
        R = []
        for x in p.imap(one, J, chunksize=1):
            R.append(x)
            print(len(R), x["pattern"], x["kind"], x["start"], x["least"], x["end"], x["groups"], file=sys.stderr, flush=True)
    json.dump(R, open("../data/toe_pass13140_defect.json", "w"), indent=1)
    for p in ("Z", "A15"):
        for k in KINDS:
            q = [x for x in R if (x["pattern"], x["kind"]) == (p, k)]
            print(p, k, "start", [x["start"] for x in q], "least", [x["least"] for x in q], "end", [x["end"] for x in q], "groups", [x["groups"] for x in q], "texts", q[0]["texts"], flush=True)
            if "move" in k:
                for x in q:
                    y = x["path"]
                    print("   seen", len(y), "walked", [round(float(np.linalg.norm(z[1:])), 2) for z in y[:: max(1, len(y) // 8)]])
            else:
                print("   partners", [x["partners"] for x in q])
