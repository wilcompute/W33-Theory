"""Pass 13136c: flat space as an average?  Three-parent families of 13135; each pair is closed after 5 or 6 families.  Which?
decided only when a pair has 4 families.  Flat on average needs a share .1043 of sixes.
 dice  : six with chance .1043       debt : each text keeps count, 5 costs .1043, 6 pays .8957; six if the two texts owe > w together
 spaced: debt, and no two sixes in one trio (rule of the Frank-Kasper alloys)
Compared: texts within k steps, against evenly packed flat space (about 13.4 partners: 1, 14.4, ~ (10/3) k^3 a...)."""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

P6 = 5.10430 - 5


def grow(rule, w, size, seed):
    r = np.random.default_rng(seed)
    F, cnt, lim, link, at, debt = {}, {}, {}, [], {}, []

    def limit(e):
        if e in lim:
            return lim[e]
        if cnt.get(e, 0) < 4:
            return 5
        a, b = e
        if rule == "dice":
            six = r.random() < P6
        else:
            six = debt[a] + debt[b] > w
            if six and rule == "spaced":
                six = not any(lim.get((min(a, c), max(a, c))) == 6 or lim.get((min(b, c), max(b, c))) == 6 for c in link[a] & link[b])
        lim[e] = 5 + six
        for v in e:
            debt[v] += P6 - six
        return lim[e]

    def tet(v):
        for f in combinations(sorted(v), 3):
            es = list(combinations(f, 2))
            if f in F:
                del F[f]
                for e in es:
                    at[e].discard(f)
            else:
                F[f] = 1
                for e in es:
                    at.setdefault(e, set()).add(f)
        for e in combinations(sorted(v), 2):
            cnt[e] = cnt.get(e, 0) + 1
            link[e[0]].add(e[1])
            link[e[1]].add(e[0])

    for _ in range(4):
        link.append(set())
        debt.append(0.0)
    tet((0, 1, 2, 3))
    todo = list(combinations(range(4), 2))
    stuck = 0
    while len(link) < size and F:
        while todo:
            e = todo.pop()
            fs = at.get(e, ())
            if len(fs) != 2 or cnt[e] < limit(e) - 1:
                continue
            p, q = [next(iter(set(f) - set(e))) for f in fs]
            v = sorted((*e, p, q))
            if q in link[p]:
                if sum(f not in F for f in combinations(v, 3)) > 1 or not at.get((min(p, q), max(p, q))):
                    continue
            if any(cnt.get(x, 0) + 1 > limit(x) for x in combinations(v, 2)):
                continue
            tet(v)
            todo += list(combinations(v, 2))
        f = next((f for f in F if all(cnt[e] + 1 <= limit(e) - 1 for e in combinations(f, 2))), None)
        if f is None:
            stuck = 1
            break
        c = len(link)
        link.append(set())
        debt.append(0.0)
        tet((*f, c))
        todo += list(combinations((*f, c), 2))
    inner = [e for e in cnt if not at.get(e)]
    deg = np.mean([cnt[e] for e in inner]) if inner else 0
    left = sum(1 for e in at if len(at[e]) == 2 and cnt[e] >= limit(e) - 1)  # pairs that should be closed but cannot
    return link, len(F), stuck, float(deg), left


if __name__ == "__main__":
    size, seeds = int(sys.argv[1]), int(sys.argv[2])
    out = []
    for rule, w in (("dice", 0), ("debt", 0.5), ("debt", 1.0), ("debt", 2.0), ("spaced", 0.5), ("spaced", 1.0), ("spaced", 2.0)):
        for s in range(seeds if rule == "dice" else 1):
            L, op, stuck, deg, left = grow(rule, w, size, s)
            n = len(L)
            i = np.repeat(np.arange(n), [len(a) for a in L])
            j = np.concatenate([list(a) for a in L])
            D = shortest_path(csr_matrix((np.ones(len(i)), (i, j)), shape=(n, n)), unweighted=True, indices=np.arange(min(n, 12)))
            g = np.array([(D <= k).sum(1).mean() for k in range(40)])
            out.append(dict(rule=rule, w=w, seed=s, texts=n, open_faces=op, stuck=stuck, families_per_inner_pair=deg, unclosable=left, balls=g[:12].tolist()))
            print(rule, w, s, "texts", n, "open", op, "stuck", stuck, "families per pair %.3f" % deg, "cannot close", left, np.round(g[1:9], 0), flush=True)
    json.dump(out, open("data/toe_pass13136_flat.json", "w"), indent=1)
