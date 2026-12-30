"""Pass 13147e: twists in the directions.  Turning the frames themselves changes nothing (free choice).  What can be real: a sign.  Flip the spin sign of
some pairs: an electron going around the edge of the flipped set comes back with a minus.  Energy = change of the filled sea.  A15 torus 4^3."""
import json

import numpy as np
import toe_pass13145_frames as F

if __name__ == "__main__":
    w = F.world("A15", 2) if False else None
    from itertools import combinations

    from toe_pass13140_cell import torus

    T, X, A = torus("A15", 4)
    e = np.array(sorted({tuple(sorted(c)) for t in T for c in combinations(map(int, t), 2)}))
    p = "../data/_tmp_twist.txt"
    open(p, "w").write("x\n" + "\n".join(f"{a} {b} 0" for a, b in e))
    w = F.world(p)
    e = w["e"]
    keep = F.splu

    def grab(M, **k):
        w["M"] = M
        raise StopIteration

    F.splu = grab
    try:
        F.electron(w, True)
    except StopIteration:
        pass
    M = w["M"].toarray()
    n = w["n"]
    sv = np.linalg.svd(M, compute_uv=False)
    E0 = -2 * sv.sum()
    U = np.linalg.svd(M)
    out = dict(sea=float(E0), lowest=float(sv.min()), rows=[])
    print("sea", E0 / n, "per text; lowest", sv.min(), flush=True)
    d = X[e[:, 1]] - X[e[:, 0]]
    d -= 4 * np.round(d / 4)
    mid = X[e[:, 0]] + d / 2
    # flipped set: all pairs that pierce a disc of radius r in the plane x = x0, centre c
    for r in (0, 0.3, 0.5, 0.7, 0.9, 1.1, 1.4):
        x0, c = 1.63, np.array([2.02, 1.97])
        a = (X[e[:, 0]][:, 0] - x0 + 2) % 4 - 2
        b = a + d[:, 0]
        cut = a * b < 0
        s = np.where(cut, -a / np.where(d[:, 0] == 0, 1, d[:, 0]), 0)
        y = X[e[:, 0]][:, 1:] + s[:, None] * d[:, 1:]
        y = np.linalg.norm((y - c + 2) % 4 - 2, axis=1)
        fl = cut & (y < r)
        if r == 0:
            fl = np.zeros(len(e), bool)
            fl[int(np.argmin(np.linalg.norm(mid - 2, axis=1)))] = True
        Z = M.copy()
        for i, j in e[fl]:
            Z[2 * i : 2 * i + 2, 2 * j : 2 * j + 2] *= -1
            Z[2 * j : 2 * j + 2, 2 * i : 2 * i + 2] *= -1
        t = np.linalg.svd(Z, compute_uv=False)
        # number of trios with a minus = length of the ring
        P = {tuple(x): bool(y) for x, y in zip(e.tolist(), fl)}
        tri = {tuple(sorted(c)) for q in T for c in combinations(map(int, q), 3)}
        ring = sum((P[a, b] ^ P[b, c] ^ P[a, c]) for a, b, c in tri)
        out["rows"].append(dict(radius=r, flipped=int(fl.sum()), ring=int(ring), energy=float(-2 * t.sum() - E0), lowest=float(t.min())))
        print(out["rows"][-1], flush=True)
    json.dump(out, open("../data/toe_pass13147_twist.json", "w"), indent=1)
