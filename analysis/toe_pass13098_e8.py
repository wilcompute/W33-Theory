"""Pass 13098: the B-L flux class on dP8 and the quadratic form behind the q-Pascal polar ladder (632c6d259).
For D in K^perp = E8(-1) and generic S:  N_X = h1(O(D)) = |D|^2/2 - 1,  N_U = h1(O(2D)) = 2|D|^2 - 1 = 4 N_X + 3.
|D|^2/2 mod 2 is the quadric q on E8/2E8, so N_X = q(D) + 1 mod 2."""
import itertools, json, math, os
from collections import Counter
import numpy as np
def roots():
    r = [tuple(2 * s if k == i else 2 * t if k == j else 0 for k in range(8)) for i, j in itertools.combinations(range(8), 2) for s in (1, -1) for t in (1, -1)]
    return np.array(r + [s for s in itertools.product((1, -1), repeat=8) if np.prod(s) == 1])             # doubled coordinates
def simple(R):
    h = R @ np.array([1, 3, 9, 27, 81, 243, 729, 10007]); P = R[h > 0]; S = {tuple(p) for p in P}
    return np.array([p for p in P if not any(tuple(p - q) in S for q in P)])
def delpezzo():
    """classes with K.D = 0 on dP8 found directly in Pic: (h; m1..m8), sum m = 3h, norm = sum m^2 - h^2"""
    c = Counter()
    for h in range(-6, 7):
        def rec(k, s, n, lim):
            if k == 0: c[n - h * h] += (s == 3 * h); return
            for m in range(-lim, lim + 1):
                r, t = 3 * h - s - m, n + m * m
                if (r * r <= (k - 1) * (h * h + 4 - t)) if k > 1 else r == 0:
                    if t <= h * h + 4: rec(k - 1, s + m, t, lim)
        rec(8, 0, 0, 6)
    return {int(k): int(v) for k, v in c.items() if 0 <= k <= 4}
def polar(R):
    B = simple(R); assert len(B) == 8; G = B @ B.T // 4; inv = np.linalg.inv(B); vec = lambda x: np.rint(x @ inv).astype(int) % 2
    code = lambda v: int(sum(int(b) << i for i, b in enumerate(v))); V = [np.array([(n >> i) & 1 for i in range(8)]) for n in range(256)]
    q = [int(v @ G @ v // 2) % 2 for v in V]; b = lambda x, y: int(V[x] @ G @ V[y]) % 2
    nons = {code(vec(r)) for r in R}; assert all(q[n] for n in nons)
    sing = [n for n in range(1, 256) if q[n] == 0]; lev = [{frozenset([0])}]
    for k in range(4):
        new = set()
        for U in lev[-1]:
            for p in sing:
                if p not in U and all(b(p, u) == 0 for u in U): new.add(U | {p ^ u for u in U})
        lev.append(new)
    L = sorted(nons); orth = {n: {m for m in L if m != n and b(n, m) == 0} for n in L}; frames = 0
    for U in lev[3]: frames += len([n for n in L if all(b(n, u) == 0 for u in U)]) == 8                      # 8 mutually orthogonal root lines per rank-3 space
    return dict(nonsingular=len(nons), singular=len(sing), ranks=[len(x) for x in lev], frames=frames)
def N(m, k, q):
    g = 1
    for i in range(k): g = g * (q**(m - i) - 1) // (q**(i + 1) - 1) if False else g * ((q**(m - i) - 1) if q != 1 else m - i)
    d = 1
    for i in range(k): d *= (q**(i + 1) - 1) if q != 1 else i + 1
    return g // d * math.prod(1 + q**(m - i - 1) for i in range(k))
if __name__ == "__main__":
    R = roots(); dp = delpezzo(); p = polar(R); o = dict(dP8_norm_counts=dp, polar=p, formula=[N(4, k, 2) for k in range(5)], formula_q1=[N(4, k, 1) for k in range(5)],
        exotics={n: dict(N_X=n // 2 - 1, N_U=2 * n - 1, quadric=n // 2 % 2) for n in (2, 4, 6, 8)}); print(o)
    json.dump(o, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13098_e8.json"), "w"), indent=1)
