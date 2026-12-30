"""Pass 13141c: the notes of a closed universe.  Waves on the texts of the 5880 world: levels must come in groups 1,4,9,16,.. (l+1)^2 at
l(l+2)/R^2 like on a perfect three-sphere.  The four waves of the first note give every text a place in four dimensions.
Quotient: turning by the 120 corners (binary icosahedral group) moves every text; glueing texts that are turned into each other gives a
49-text universe with the same rules (Poincare's space) that lacks the low notes.  Light: the wave on pairs of the 600-cell."""
import json

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
from toe_pass13141_symmetry import regrow

if __name__ == "__main__":
    U = [x for x in open("../data/toe_pass13141_universes.txt")]
    out = {}
    for size in (5880, 6600):
        line = next(x for x in U if x.startswith(f"closed {size} "))
        try:
            L, link, cnt, T, F = regrow(line, 10**6)
        except (StopIteration, KeyError):
            print(size, "python twin failed")
            continue
        n = len(L)
        e = np.array(list(cnt))
        A = coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(n, n))
        A = (A + A.T).tocsc()
        lap = (diags(np.asarray(A.sum(1)).ravel()) - A).tocsc()
        w, v = eigsh(lap, 204 + 60, sigma=-1e-3)
        o = np.argsort(w)
        w, v = w[o], v[:, o]
        i, G = 0, []
        for l in range(8):
            m = (l + 1) ** 2
            g = w[i : i + m]
            G.append(dict(l=l, count=m, level=float(g.mean()), spread=float(np.ptp(g)), ratio=float(g.mean() / w[1:5].mean() * 3 / max(l * (l + 2), 1)), gap_next=float(w[i + m] - g.max())))
            i += m
            print(size, {k: round(x, 5) for k, x in G[-1].items()})
        X = v[:, 1:5] * np.sqrt(n / 4)
        r = np.linalg.norm(X, axis=1)
        print("distance from centre", r.min().round(4), r.max().round(4))
        X = X / r[:, None]
        # corners of the 600-cell: texts of the 120 kind = farthest from all others of the same partners: found by quaternion closure
        q = lambda a, b: np.stack([a[..., 0] * b[..., 0] - (a[..., 1:] * b[..., 1:]).sum(-1), *(a[..., 0] * b[..., k + 1] + b[..., 0] * a[..., k + 1] + a[..., (k + 1) % 3 + 1] * b[..., (k + 2) % 3 + 1] - a[..., (k + 2) % 3 + 1] * b[..., (k + 1) % 3 + 1] for k in range(3))], -1)
        found = None
        for v0 in range(n):
            c = X @ X[v0]
            near = np.flatnonzero((abs(c - np.cos(np.pi / 5)) < 1e-6) & (abs(r - r[v0]) < 1e-6))
            if len(near) < 12:
                continue
            u = X[near]
            inv = X[v0] * np.array([1, -1, -1, -1])
            perms = []
            for y in u:
                g = q(y, inv)
                Y = q(np.broadcast_to(g, X.shape), X)
                j = np.argmax(Y @ X.T, 1)
                if (np.einsum("ij,ij->i", Y, X[j]) > 1 - 1e-6).all() and len(set(j)) == n and abs(lap[j][:, j] - lap).max() < 1e-9:
                    perms.append(j)
            if len(perms) >= 2:
                found = (v0, perms)
                break
        if found:
            v0, perms = found
            lab = -np.ones(n, int)
            k = 0
            sizes = []
            for a in range(n):
                if lab[a] < 0:
                    orb, st = {a}, [a]
                    for x in st:
                        for p in perms:
                            if p[x] not in orb:
                                orb.add(int(p[x]))
                                st.append(int(p[x]))
                    lab[list(orb)] = k
                    sizes.append(len(orb))
                    k += 1
            P = coo_matrix((np.ones(n), (np.arange(n), lab)), shape=(n, k)).tocsr()
            Q = (P.T @ lap @ P).toarray() / 120
            s = np.linalg.eigvalsh(Q)
            fold = [int((lab[list(link[a])] == lab[a]).sum()) for a in range(n)]
            a1 = w[1:5].mean() / 3
            print("glued universe: texts", k, "each from", set(sizes), "notes l(l+2):", (s[:20] / a1).round(1).tolist(), "a text its own partner:", max(fold), "distinct partners kept:", all(len(set(lab[list(link[a])])) == len(link[a]) for a in range(n)))
            out[str(size)] = dict(groups=G, glued=k, orbit=sorted(set(sizes)), glued_notes=(s / a1).tolist(), radius=[float(r.min()), float(r.max())], own_partner=max(fold))
        else:
            out[str(size)] = dict(groups=G)
            print("no free turning found")
    # light and matter on the 600-cell itself
    from itertools import combinations

    L, link, cnt, T, F = regrow(next(x for x in U if x.startswith("closed 120 ") and "rules 1 " in x), 10**6)
    S = [sorted({c for t in T for c in combinations(t, k)}) for k in (1, 2, 3, 4)]
    ix = [{x: i for i, x in enumerate(s)} for s in S]
    d = []
    for k in range(3):
        M = np.zeros((len(S[k + 1]), len(S[k])))
        for x, i in ix[k + 1].items():
            for m in range(k + 2):
                M[i, ix[k][x[:m] + x[m + 1 :]]] = (-1) ** m
        d.append(M)
    grp = lambda M: [(round(float(a), 4), int(b)) for a, b in zip(*np.unique(np.linalg.eigvalsh(M).round(6), return_counts=True))][:6]
    sc, li = grp(d[0].T @ d[0]), grp(d[1].T @ d[1])
    print("600-cell: wave on texts", sc, "\n light (pairs, curl)", li)
    out["cell600"] = dict(texts=sc, light=li, counts=[len(s) for s in S])
    json.dump(out, open("../data/toe_pass13141_notes.json", "w"), indent=1)
