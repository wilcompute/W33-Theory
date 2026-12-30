"""Pass 13142d: quantum flight of a mistake.  1) lowest discomfort of a gap for every kind of place (all partners that can absorb the
text).  2) a gap jumps to a neighbouring place when the text there jumps into the gap: amplitude -t for each pair, resting energy =
discomfort.  Band of the lowest kind in the A15 and Z floor: width, inertia in three directions; 3) spreading in time: straight flight
(distance ~ time) against the warm random walk (distance ~ sqrt(time))."""
import json

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import expm_multiply
from toe_pass13140_cell import cell, torus
from toe_pass13140_defect import World


def gap_costs(pat):
    T, P, A = torus(pat, 4)
    k = len(P) // 64
    best = {}
    for v in range(k):
        v0 = v + k * (1 * 16 + 1 * 4 + 1)
        base = World(T, 0)
        st = [t for t in base.t if v0 in t]
        N = {x for t in st for x in t} - {v0}
        res = []
        for w in sorted(N):
            lw = {x for t in st if w in t for x in t} - {v0, w}
            if any((min(w, x), max(w, x)) in base.e for x in N - lw - {w}):
                continue
            new = [tuple(sorted((*(x for x in t if x != v0), w))) for t in st if w not in t]
            W = World(T, 0)
            for t in st:
                W.sub(t)
            for t in new:
                W.add(t)
            from toe_pass13140_defect import f

            res.append(sum(f(len(x)) for x in W.e.values()))
        best[v] = (len(N), int(min(res)), res.count(min(res)))
    return best


def bonds(pat):
    C, f, A = cell(pat)
    out = set()
    for t in C:
        for i in range(4):
            for j in range(4):
                if i != j:
                    a, b = t[i], t[j]
                    out.add((a[3], b[3], b[0] - a[0], b[1] - a[1], b[2] - a[2]))
    return sorted(out), len(f), f, A


if __name__ == "__main__":
    out = {}
    for pat in ("A15", "Z"):
        g = gap_costs(pat)
        B, k, f, A = bonds(pat)
        print(pat, "place: partners, lowest discomfort of the gap, ways", g)
        e = np.array([g[i][1] for i in range(k)], float)
        rec = dict(gap={str(i): g[i] for i in g}, bands=[])
        for t in (0.02, 0.05, 0.1):
            def H(q):
                M = np.diag(e).astype(complex)
                for a, b, *s in B:
                    M[a, b] -= t * np.exp(1j * (q @ ((f[b] + s - f[a]) @ A)))
                return M

            low = lambda q: np.linalg.eigvalsh(H(np.array(q, float)))[0]
            h = 0.05
            E0 = low((0, 0, 0))
            inv = [2 * (low(h * np.array(u) / np.linalg.norm(u)) - E0) / h**2 for u in ((1, 0, 0), (0, 0, 1), (1, 1, 1), (1, 2, 3))]
            grid = np.linspace(0, 1, 9)[:8]
            R = 2 * np.pi * np.linalg.inv(A).T
            lev = [low(np.array([a, b, c]) @ R) for a in grid for b in grid for c in grid]
            rec["bands"].append(dict(t=t, bottom=E0, width=float(np.ptp(lev)), inverse_mass=inv))
            print("  t", t, "bottom %.4f" % E0, "width %.5f" % np.ptp(lev), "1/mass over directions", np.round(inv, 5), "width/t^2 %.2f" % (np.ptp(lev) / t**2))
        n, t = 16, 0.1
        num = lambda x, y, z, p: ((((x % n) * n + y % n) * n) + z % n) * k + p
        G = np.array(list(np.ndindex(n, n, n)))
        I = np.concatenate([num(*G.T, a) for a, *_ in B])
        J = np.concatenate([num(G[:, 0] + s[0], G[:, 1] + s[1], G[:, 2] + s[2], b) for a, b, *s in B])
        X = (np.repeat(G, k, 0) + np.tile(f, (n**3, 1))) @ A
        hop = coo_matrix((np.ones(len(I)), (I, J)), shape=(n**3 * k,) * 2).tocsr()
        Ham = diags(np.tile(e, n**3)) - t * hop
        s0 = int(np.argmin(e))
        o = num(n // 2, n // 2, n // 2, s0)
        psi = np.zeros(n**3 * k, complex)
        psi[o] = 1
        r2 = ((X - X[o]) ** 2).sum(1)
        warm = np.zeros(n**3 * k)
        warm[o] = 1
        Tm = 0.6
        ee = np.tile(e, n**3)
        rt = coo_matrix((np.exp(-np.maximum(ee[J] - ee[I], 0) / Tm), (J, I)), shape=hop.shape).tocsr()
        gen = rt - diags(np.asarray(rt.sum(0)).ravel())
        rows, times = [], (5, 10, 20, 40)
        last = 0
        for tm in times:
            psi = expm_multiply(-1j * (tm - last) * Ham, psi)
            warm = expm_multiply(0.01 * (tm - last) * gen, warm)
            last = tm
            rows.append([tm, float((abs(psi) ** 2 @ r2) ** 0.5), float((warm @ r2) ** 0.5)])
        rec["spread"] = rows
        print("  time, distance quantum, warm:", np.round(rows, 3).tolist(), "doubling factors", [round(rows[i + 1][j] / rows[i][j], 2) for i in range(3) for j in (1, 2)])
        out[pat] = rec
    json.dump(out, open("../data/toe_pass13142_flight.json", "w"), indent=1)
