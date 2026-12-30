"""Pass 13141f: mistakes that move.  As 13140 (families may be re-dealt), and now texts may also be born and die:
 death: a text v is absorbed by a partner w;  birth: a text u splits, the newcomer takes over a patch of u's surroundings.
The world pays (number - target)^2, so births and deaths must balance in the long run; dE by chance exp(-dE/T).
 gap: target N-1, extra: target N+1 -> does the mistake wander?   both: one extra and one gap far apart, target N -> do they cancel?"""
import json
import sys
from itertools import combinations
from multiprocessing import Pool

import numpy as np
from toe_pass13140_defect import World, dist, f, group, torus


class Living(World):
    target = 0
    count = 0
    price = 4.0

    def try_(s, old, new, dn, T):
        d = {}
        for q, z in ((old, -1), (new, 1)):
            for t in q:
                for e in combinations(t, 2):
                    d[e] = d.get(e, 0) + z
        dE = 0
        for e, k in d.items():
            if k:
                n = len(s.e.get(e, ()))
                dE += f(n + k) - f(n)
        c = s.price * ((s.count + dn - s.target) ** 2 - (s.count - s.target) ** 2)
        if dE + c > 0 and s.r.random() >= np.exp(-(dE + c) / T):
            return False
        for t in old:
            s.sub(t)
        for t in new:
            s.add(t)
        s.E += dE
        s.count += dn
        return True

    def star(s, v, some):
        """families of v"""
        out, st = {some}, [some]
        for t in st:
            for w in t:
                if w != v:
                    for u in s.e[(min(v, w), max(v, w))]:
                        if u not in out:
                            out.add(u)
                            st.append(u)
        return out

    def death(s, v, w, T):
        st = s.star(v, next(iter(s.e[(min(v, w), max(v, w))])))
        N = {x for t in st for x in t} - {v}
        lw = {x for t in st if w in t for x in t} - {v, w}
        if any((min(w, x), max(w, x)) in s.e for x in N - lw - {w}):
            return False
        new = [tuple(sorted((*(x for x in t if x != v), w))) for t in st if w not in t]
        return s.try_(list(st), new, -1, T)

    def birth(s, u, some, T):
        st = sorted(s.star(u, some))
        faces = [tuple(x for x in t if x != u) for t in st]
        by = {}
        for i, q in enumerate(faces):
            for e in combinations(q, 2):
                by.setdefault(e, []).append(i)
        if len(faces) < 8:
            return False
        m = int(s.r.integers(3, len(faces) // 2 + 1))
        disc = {int(s.r.integers(len(faces)))}
        while len(disc) < m:
            rim = [e for e, x in by.items() if (x[0] in disc) != (x[1] in disc)]
            deg = {}
            for i in {y for e in rim for y in by[e]} - disc:
                deg[i] = sum(e in by and ((by[e][0] in disc) != (by[e][1] in disc)) for e in combinations(faces[i], 2))
            k = list(deg)
            p = np.array([1.0 + 6 * (deg[i] > 1) for i in k])
            disc.add(k[int(s.r.choice(len(k), p=p / p.sum()))])
        rim = [e for e, x in by.items() if (x[0] in disc) != (x[1] in disc)]
        c = {}
        for a, b in rim:
            c[a] = c.get(a, 0) + 1
            c[b] = c.get(b, 0) + 1
        if any(x != 2 for x in c.values()) or len(rim) < 4 or len(rim) > 8:
            return False
        # one single loop?
        seen, a = set(), rim[0][0]
        while a not in seen:
            seen.add(a)
            a = next((q for e in rim if a in e for q in e if q not in seen), a)
        if len(seen) != len(c):
            return False
        x = s.fresh
        s.fresh += 1
        new = [tuple(sorted((*faces[i], x))) for i in disc] + [tuple(sorted((*e, u, x))) for e in rim]
        s.where[x] = u
        return s.try_([st[i] for i in disc], new, 1, T)

    def live(s, T, hot):
        s.step(T)
        if s.r.random() < 0.25:
            t = s.t[int(s.r.integers(len(s.t)))]
            if hot and s.r.random() < 0.9:
                q = s.spots
                if q:
                    v = q[int(s.r.integers(len(q)))]
                    t = s.near(v) or t
            a, b = (int(x) for x in s.r.permutation(4)[:2])
            if s.r.random() < 0.2:
                s.death(t[a], t[b], T)
            else:
                s.birth(t[a], t, T)

    def near(s, v):
        for e in s.byv.get(v, ()):
            x = s.e.get(e)
            if x:
                return next(iter(x))
        return None

    def look(s):
        b = {}
        for e, x in s.e.items():
            if f(len(x)):
                for v in e:
                    b.setdefault(v, []).append(e)
        s.byv = b
        s.spots = list(b)


def one(a):
    pat, kind, seed, steps = a
    n = 4
    T, P, A = torus(pat, n)
    W = Living(T, [seed, 5])
    N = len(P)
    W.fresh, W.where, W.spots, W.byv = N + 5, {}, [], {}
    r = W.r
    c = T[int(r.integers(len(T)))]
    if kind in ("extra", "both"):
        W.insert(c, N)
        W.where[N] = c[0]
        W.count += 1
    if kind in ("gap", "both"):
        for v in r.permutation(N):
            if (kind == "gap" or dist(P, A, n, int(v), c[0]) > 1.5) and W.remove(int(v)):
                W.count -= 1
                break
    W.target = dict(gap=-1, extra=1, both=0)[kind]
    root = lambda v: v if v < N else root(W.where[v])
    start, path, tot, last, zero, births = int(W.E), [], np.zeros(3), None, None, W.fresh
    calm = 6 if kind == "gap" else 12
    for i in range(steps):
        if i % 40 == 0:
            W.look()
        W.live(0.75 if kind != "both" else 0.8 - 0.35 * ((4 * i / steps) % 1), True)
        if W.E == 0 and zero is None and W.count == 0:
            zero = i
            if kind == "both":
                break
        if kind != "both" and i % 200 == 0 and W.E <= calm and W.count == W.target:
            b = [root(v) for v in W.bad()]
            if b:
                x = P[b]
                m = x[0] + (x - x[0] - n * np.round((x - x[0]) / n)).mean(0)
                if last is not None:
                    d = m - last
                    tot = tot + (d - n * np.round(d / n)) @ A
                last = m
                path.append([i, int(W.E), round(float(np.linalg.norm(tot)), 2)])
    return dict(pattern=pat, kind=kind, seed=seed, start=start, end=int(W.E), number=W.count, cancelled=zero, seen=len(path), least=min((p[1] for p in path), default=None), walked=[p[2] for p in path[:: max(1, len(path) // 12)]], far=max((p[2] for p in path), default=0))


if __name__ == "__main__":
    J = [(p, k, s, int(sys.argv[1])) for k in ("gap", "both", "extra") for p in ("Z", "A15") for s in range(3)]
    R = []
    with Pool(4) as p:
        for x in p.imap(one, J):
            R.append(x)
            print(x, flush=True)
            json.dump(R, open("../data/toe_pass13141_jumps.json", "w"), indent=1)
