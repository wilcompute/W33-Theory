"""Pass 13141b: every closed universe found: sphere?  symmetry group; number of kinds of families; the bound
   families <= (symmetries) x (kinds of families),   kinds of families <= rules.
For the endless ones: texts, partners, families per pair, growth of balls (flat: exponent 3).
usage: symmetry LISTFILE"""
import json
import os
import subprocess
import sys
from collections import Counter
from multiprocessing import Pool

import numpy as np
from toe_pass13140_closed import families, sphere, symmetries


def regrow(line, size):
    """python twin of universes.cpp for a finished rule table"""
    head, start, table, pairs = [x.split() for x in line.split("|")]
    pairs = [int(x) for x in pairs[1:]]
    K = int(round(len(pairs) ** 0.5))
    rule = dict(tuple(map(int, x.split(":"))) for x in table[1:])
    L = [int(x) for x in start[1:]]
    from itertools import combinations

    lim = lambda a, b: pairs[min(L[a], L[b]) * K + max(L[a], L[b])] or 5
    link = [set() for _ in L]
    F, cnt, at, T, todo, old = {}, {}, {}, [], [], []

    def tet(v):
        v = tuple(sorted(v))
        T.append(v)
        for f in combinations(v, 3):
            if f in F:
                del F[f]
                for e in combinations(f, 2):
                    at[e].discard(f)
            else:
                F[f] = next(x for x in v if x not in f)
                for e in combinations(f, 2):
                    at.setdefault(e, set()).add(f)
        for e in combinations(v, 2):
            cnt[e] = cnt.get(e, 0) + 1
            link[e[0]].add(e[1])
            link[e[1]].add(e[0])
            todo.append(e)

    tet((0, 1, 2, 3))
    while True:
        while todo:
            e = todo.pop()
            fs = at.get(e, ())
            if len(fs) != 2 or cnt[e] < lim(*e) - 1:
                continue
            p, q = [next(x for x in f if x not in e) for f in fs]
            t = sorted((*e, p, q))
            if q in link[p] and (sum(f not in F for f in combinations(t, 3)) > 1 or not at.get((min(p, q), max(p, q)))):
                continue
            tet(t)
        if not F or len(L) >= size:
            return L, link, cnt, T, F
        f = next(f for f in F if all(cnt[e] + 1 <= lim(*e) - 1 for e in combinations(f, 2)))
        a, b, c = sorted(L[x] for x in f)
        L.append(rule[((a * K + b) * K + c) * K + L[F[f]]])
        link.append(set())
        tet((*f, len(L) - 1))


def replay(line, size, *env):
    """grow a finished table with the C++ program ($UNIVERSES = command, input on stdin)"""
    head, start, table, pairs = [x.split() for x in line.split("|")]
    pairs = pairs[1:]
    K = int(round(len(pairs) ** 0.5))
    o = [str(K), " ".join(start[1:]), str(len(table) - 1)]
    for x in table[1:]:
        a, b = map(int, x.split(":"))
        o.append(f"{a // K**3} {a // K**2 % K} {a // K % K} {a % K} {b}")
    z = [(a, b, pairs[a * K + b]) for a in range(K) for b in range(a, K) if pairs[a * K + b] != "0"]
    o += [str(len(z))] + [f"{a} {b} {c}" for a, b, c in z]
    cmd = os.environ.get("UNIVERSES", "./universes")
    t = subprocess.run(["wsl", "-e", "bash", "-c", f"{' '.join(env)} {cmd} replay {size}"] if os.name == "nt" else ["bash", "-c", f"{' '.join(env)} {cmd} replay {size}"], input="\n".join(o) + "\n", capture_output=True, text=True).stdout.split("\n")
    h = t[0].split()
    return h, t[1:]


def closed_world(line):
    h, t = replay(line, 10**6, "FAMS=1")
    L = [int(x) for x in t[0].split()]
    T = [tuple(sorted(map(int, x.split()))) for x in t[1:] if x]
    from itertools import combinations

    cnt = dict(Counter(p for x in T for p in combinations(x, 2)))
    link = [set() for _ in L]
    for a, b in cnt:
        link[a].add(b)
        link[b].add(a)
    return L, link, cnt, T, {} if h[1] == "1" else {0: 0}


def one(line):
    h = line.split("|")[0].split()
    if h[0] == "open":
        q, _ = replay(line, 400000, "BALLS=1")
        g = [int(x) for x in q[q.index("balls") + 1 :]]
        m = len(g)
        x = [float(np.log(g[i] / g[i - 1]) / np.log((i + 1.5) / (i + 0.5))) for i in (m // 3, 2 * m // 3, m - 1)]
        return dict(kind="open", rules=int(h[7]), letters=int(h[5]), grown=int(q[3]), balls=g, exponents=np.round(x, 3).tolist())
    L, link, cnt, T, F = closed_world(line)
    assert not F
    out = dict(kind="closed", letters=int(h[5]), rules=int(h[7]), euler=len(L) - len(cnt) + len(T))
    few, order, orb = symmetries(T, cnt)
    kinds = len({tuple(sorted(L[x] for x in t)) for t in T})
    out.update(n=len(L), families=len(T), per_pair=round(6 * len(T) / len(cnt), 4), sphere=sphere(T), candidates=few, symmetry=order, places=orb[0] if orb else None, kinds=kinds, partners=dict(sorted(Counter(map(len, link)).items())), bound=bool(order and len(T) <= order * kinds and kinds <= int(h[7])))
    return out


if __name__ == "__main__":
    seen = {}
    for x in open(sys.argv[1]):
        h = x.split("|")[0].split()
        k = (h[0], h[3] if h[0] == "closed" else h[7])
        if k not in seen or int(h[7]) < int(seen[k].split("|")[0].split()[7]):
            seen[k] = x
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 3) as p:
        R = []
        for x in p.imap_unordered(one, sorted(seen.values(), key=lambda x: int(x.split()[1]))):
            R.append(x)
            print(x, flush=True)
            json.dump(R, open("../data/toe_pass13141_symmetry.json", "w"), indent=1)
