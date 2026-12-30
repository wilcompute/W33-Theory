"""Pass 13148c: can electrons hold a ring open?  Ring = edge of a set of flipped spin signs (13147).  Energy with N electrons on top of the filled
sea = sea + N lowest levels.  A15 torus n^3.  For every N: which ring length is best?  usage: ring.py n"""
import json
import sys
from itertools import combinations

import numpy as np
import toe_pass13145_frames as F
from toe_pass13140_cell import torus

if __name__ == "__main__":
    n = int(sys.argv[1])
    T, X, A = torus("A15", n)
    e = np.array(sorted({tuple(sorted(c)) for t in T for c in combinations(map(int, t), 2)}))
    p = f"../data/_tmp_ring{n}.txt"
    open(p, "w").write("x\n" + "\n".join(f"{a} {b} 0" for a, b in e))
    w = F.world(p)
    e = w["e"]

    def grab(M, **k):
        w["M"] = M
        raise StopIteration

    F.splu = grab
    try:
        F.electron(w, True)
    except StopIteration:
        pass
    M = w["M"].toarray()
    d = X[e[:, 1]] - X[e[:, 0]]
    d -= n * np.round(d / n)
    tri = np.array(sorted({tuple(sorted(c)) for q in T for c in combinations(map(int, q), 3)}))
    out = dict(n=n, rows=[])
    for r in (None, 0, 0.3, 0.5, 0.7, 0.9, 1.1, 1.4, 1.7, 2.0):
        if r and r > n / 2 - 0.4:
            break
        fl = np.zeros(len(e), bool)
        c = np.array([1.63, 2.02, 1.97])
        a = (X[e[:, 0]][:, 0] - c[0] + n / 2) % n - n / 2
        cut = a * (a + d[:, 0]) < 0
        s = np.where(cut, -a / np.where(d[:, 0] == 0, 1, d[:, 0]), 0)
        y = X[e[:, 0]][:, 1:] + s[:, None] * d[:, 1:]
        y = np.linalg.norm((y - c[1:] + n / 2) % n - n / 2, axis=1)
        if r == 0:
            fl[np.where(cut)[0][np.argmin(y[cut])]] = True
        elif r:
            fl = cut & (y < r)
        Z = M.copy()
        for i, j in e[fl]:
            Z[2 * i : 2 * i + 2, 2 * j : 2 * j + 2] *= -1
            Z[2 * j : 2 * j + 2, 2 * i : 2 * i + 2] *= -1
        t = np.sort(np.linalg.svd(Z, compute_uv=False))
        P = dict(zip(map(tuple, e.tolist()), fl))
        ring = sum(P[a, b] ^ P[b, c] ^ P[a, c] for a, b, c in tri.tolist())
        out["rows"].append(dict(radius=r, ring=int(ring), sea=float(-2 * t.sum()), low=t[:150].tolist()))
        print(r, ring, round(-2 * t.sum(), 4), t[:6].round(4), flush=True)
    R = out["rows"]
    tot = lambda x, N: x["sea"] + np.repeat(x["low"], 2)[:N].sum()
    out["best"] = []
    for N in (0, 1, 2, 4, 8, 12, 16, 24, 32, 48, 64, 100, 150, 200, 300):
        E = [tot(x, N) - tot(R[0], N) for x in R]
        i = int(np.argmin(E))
        out["best"].append(dict(electrons=N, best_ring=R[i]["ring"], gain=float(E[i]), all=[float(x) for x in E]))
        print(N, "best ring", R[i]["ring"], np.round(E, 3), flush=True)
    json.dump(out, open(f"../data/toe_pass13148_ring_{n}.json", "w"), indent=1)
