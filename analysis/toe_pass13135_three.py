"""Pass 13135c: families with three parents.  Four texts, all partners, start.  A child of three mutual partners is partner of
all three: it glues a tetrahedron on.  Three partners have at most two children in common.  Limit: at most n families
(tetrahedra) may share the same PAIR.  When a pair has n-1 and still an open side, the two outer neighbours become partners
and close it.  Known exactly: n=3,4,5 close after 5, 8, 120 texts (regular solids in four dimensions); flat space would need
n = 5.104, no whole number.  Here also n = 5 or 6 by chance.   args: SIZE SEEDS"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

E2 = lambda a, b: (a, b) if a < b else (b, a)


def grow(p6, size, seed, n0=5):
    r = np.random.default_rng(seed)
    F, cnt, lim, link, at = {}, {}, {}, [], {}  # open faces (ordered), tetrahedra per pair, limit per pair

    def limit(e):
        if e not in lim:
            lim[e] = n0 + (r.random() < p6)
        return lim[e]

    def tet(v):
        for f in combinations(sorted(v), 3):
            if f in F:
                del F[f]
                for e in combinations(f, 2):
                    at[e].discard(f)
            else:
                F[f] = 1
                for e in combinations(f, 2):
                    at.setdefault(e, set()).add(f)
        for e in combinations(sorted(v), 2):
            cnt[e] = cnt.get(e, 0) + 1
            limit(e)
            link[e[0]].add(e[1])
            link[e[1]].add(e[0])

    link += [set() for _ in range(4)]
    tet((0, 1, 2, 3))
    todo = list(combinations(range(4), 2))
    stuck = 0
    while len(link) < size and F:
        while todo:
            e = todo.pop()
            fs = at.get(e, ())
            if len(fs) != 2 or cnt[e] < lim[e] - 1:
                continue
            p, q = [next(iter(set(f) - set(e))) for f in fs]
            v = sorted((*e, p, q))
            new = [f for f in combinations(v, 3) if f not in F]
            g = E2(p, q)
            if q in link[p]:  # allowed only if the pair is on the open side and at least three faces close
                if len(new) > 1 or not at.get(g):
                    continue
            if any(cnt.get(x, 0) + 1 > limit(x) for x in combinations(v, 2)):
                continue
            tet(v)
            todo += list(combinations(v, 2))
        if not F:
            break
        f = next((f for f in F if all(cnt[e] + 1 <= lim[e] - 1 for e in combinations(f, 2))), None)
        if f is None:
            stuck = 1
            break
        c = len(link)
        link.append(set())
        tet((*f, c))
        todo += list(combinations((*f, c), 2))
    return link, len(F), stuck


if __name__ == "__main__":
    size, seeds = int(sys.argv[1]), int(sys.argv[2])
    out = []
    for n0, p6 in ((3, 0), (4, 0), (5, 0), (5, 0.05), (5, 0.1), (5, 0.2), (5, 0.5)):
        for s in range(seeds if p6 else 1):
            L, op, stuck = grow(p6, size, s, n0)
            n = len(L)
            i = np.repeat(np.arange(n), [len(a) for a in L])
            j = np.concatenate([list(a) for a in L])
            D = shortest_path(csr_matrix((np.ones(len(i)), (i, j)), shape=(n, n)), unweighted=True, indices=np.arange(min(n, 10)))
            g = np.array([(D <= k).sum(1).mean() for k in range(60)])
            rr = np.array([k for k in range(1, 60) if g[k] < n / 3])
            dim = float(np.polyfit(np.log(rr + 0.5), np.log(g[rr]), 1)[0]) if len(rr) > 2 else None
            out.append(dict(limit=n0, share_plus_one=p6, seed=s, texts=n, open_faces=op, stuck=bool(stuck), dim=dim, balls=g[:12].tolist()))
            print(n0, p6, s, "texts", n, "open", op, "stuck", stuck, "dim", dim and round(dim, 2), np.round(g[1:10], 0), flush=True)
    json.dump(out, open("data/toe_pass13135_three.json", "w"), indent=1)
