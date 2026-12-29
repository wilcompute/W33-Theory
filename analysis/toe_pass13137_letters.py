"""Pass 13137d: flat space from a few letters.  The texts of the flat pattern of 13136 (A15) get one of 4 letters: O (no six) or
X, Y, Z (on a line of sixes in one of three directions).  A pair lives through 6 families if both have the same line letter, else 5.
Birth rule read off the pattern: letters of the three parents + letter of the fourth text behind them -> letter of the child
(28 situations, 25 with one answer, 3 with two).  Growth from ONE family with this rule only, no coordinates.
Ambiguous cases: by dice.  eps: a child's letter is wrong with this chance."""
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
from scipy.spatial import Delaunay


def table(cell, n=9):
    """letters = place in the pattern, repeated after cell = (a,b,c) unit cells; cell 0 = the four letters O X Y Z"""
    B = np.array([(0, 0, 0), (2, 2, 2), (1, 2, 0), (3, 2, 0), (0, 1, 2), (0, 3, 2), (2, 0, 1), (2, 0, 3)]) / 4
    P = np.concatenate([B + v for v in np.ndindex(n, n, n)])
    D = Delaunay(P + np.random.default_rng(0).normal(0, 1e-7, P.shape))
    G = np.array(list(np.ndindex(n, n, n)))
    if cell == 0:
        S = np.tile([0, 0, 1, 1, 2, 2, 3, 3], n**3)
    else:
        g = G % np.array(cell)
        S = (8 * (g[:, :1] + cell[0] * (g[:, 1:2] + cell[1] * g[:, 2:])) + np.arange(8)[None]).ravel()
    mid = (np.abs(P - n / 2) < n / 2 - 1.6).all(1)
    tab, pair = defaultdict(Counter), defaultdict(Counter)
    c = Counter()
    for t in D.simplices:
        c.update(combinations(sorted(t.tolist()), 2))
    for (a, b), k in c.items():
        if mid[a] and mid[b]:
            pair[tuple(sorted((int(S[a]), int(S[b]))))][k] += 1
    for t, nb in zip(D.simplices, D.neighbors):
        for a in range(4):
            f = [t[b] for b in range(4) if b != a]
            if nb[a] < 0 or not mid[f].all():
                continue
            e = next(x for x in D.simplices[nb[a]] if x not in f)
            tab[tuple(sorted(int(x) for x in S[f])), int(S[t[a]])][int(S[e])] += 1
    i0 = np.nonzero(mid[D.simplices].all(1))[0][0]
    return {k: dict(v) for k, v in tab.items()}, {k: dict(v) for k, v in pair.items()}, [int(x) for x in S[D.simplices[i0]]], int(S.max()) + 1


def grow(tab, pair, start, nl, size, seed, eps=0.0, use=True):
    r = np.random.default_rng(seed)
    F, cnt, link, at, L = {}, {}, [], {}, []
    six = {k: max(v) for k, v in pair.items()}
    limit = lambda e: six.get(tuple(sorted((L[e[0]], L[e[1]]))), 5)
    bad = 0

    def tet(v):
        for f in combinations(sorted(v), 3):
            es = list(combinations(f, 2))
            if f in F:
                del F[f]
                for e in es:
                    at[e].discard(f)
            else:
                F[f] = next(x for x in v if x not in f)
                for e in es:
                    at.setdefault(e, set()).add(f)
        for e in combinations(sorted(v), 2):
            cnt[e] = cnt.get(e, 0) + 1
            link[e[0]].add(e[1])
            link[e[1]].add(e[0])

    def allowed(f, back):
        return tab.get((tuple(sorted(L[x] for x in f)), L[back]), {})

    L += start
    link += [set() for _ in range(4)]
    tet((0, 1, 2, 3))
    todo = list(combinations(range(4), 2))
    stuck = False
    while len(L) < size and F:
        while todo:
            e = todo.pop()
            fs = list(at.get(e, ()))
            if len(fs) != 2 or cnt[e] != limit(e) - 1:
                continue
            p, q = [next(x for x in f if x not in e) for f in fs]
            v = sorted((*e, p, q))
            if q in link[p] and (sum(f not in F for f in combinations(v, 3)) > 1 or not at.get((min(p, q), max(p, q)))):
                continue
            if any(cnt.get(x, 0) + 1 > limit(x) for x in combinations(v, 2)):
                continue
            bad += L[q] not in allowed(fs[0], F[fs[0]])
            tet(v)
            todo += list(combinations(v, 2))
        f = next((f for f in F if all(cnt[e] + 1 <= limit(e) - 1 for e in combinations(f, 2))), None)
        if f is None:
            stuck = True
            break
        a = allowed(f, F[f]) if use else {k: 1 for k in range(nl)}
        if not a or r.random() < eps:
            a = {k: 1 for k in range(nl)}
        k = list(a)
        w = np.array([a[x] for x in k], float)
        c = len(L)
        L.append(int(r.choice(k, p=w / w.sum())))
        link.append(set())
        tet((*f, c))
        todo += list(combinations((*f, c), 2))
    left = sum(1 for e in at if len(at[e]) == 2 and cnt[e] >= limit(e) - 1)
    n = len(L)
    i = np.repeat(np.arange(n), [len(a) for a in link])
    j = np.concatenate([list(a) for a in link])
    D = shortest_path(csr_matrix((np.ones(len(i)), (i, j)), shape=(n, n)), unweighted=True, indices=np.arange(min(n, 4)))
    g = np.array([(D <= k).sum(1).mean() for k in range(13)])
    inner = [x for x in range(n) if not any(at.get((min(x, y), max(x, y))) for y in link[x])]
    six = Counter(sum(cnt[min(x, y), max(x, y)] == 6 for y in link[x]) for x in inner)
    return dict(texts=n, stuck=bool(stuck), unclosable=left, off_rule=int(bad), balls=g.tolist(), sixes_per_text={str(k): v for k, v in sorted(six.items())}, letters=np.bincount(L, minlength=nl).tolist())


if __name__ == "__main__":
    size = int(sys.argv[1])
    out = []
    for cell, eps, S in ((0, 0, 3), ((1, 1, 1), 0, 2), ((2, 1, 1), 0, 2), ((2, 2, 1), 0, 2), ((2, 2, 2), 0, 2), ((2, 2, 2), 0.001, 2), ((2, 2, 2), 0.01, 2)):
        tab, pair, start, nl = table(cell)
        for sd in range(S):
            x = grow(tab, pair, start, nl, size, sd, eps)
            out.append(dict(letters=nl, situations=len(tab), ambiguous=sum(len(v) > 1 for v in tab.values()), pair_ambiguous=sum(len(v) > 1 for v in pair.values()), eps=eps, seed=sd, **{k: v for k, v in x.items() if k != "letters"}))
            print({k: v for k, v in out[-1].items() if k != "balls"}, "balls", np.round(x["balls"][1:9]), flush=True)
    json.dump(out, open("../data/toe_pass13137_letters.json", "w"), indent=1)
