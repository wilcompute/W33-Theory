"""Pass 13158b: what is a birth where space (and time) is bent?
One text sits inside a ball of flat four-dimensional simplices (Regge blocks, no cosmic push).  The outer lengths are fixed.
(a) outside = ONE simplex, bent or not: the inner text has five lengths; the simplex fits into flat space whatever its ten lengths are, so the text can sit anywhere: four free pushes, exactly.  This is a birth.
(b) outside = the boundary of a bigger ball (joined pairs of simplices, 2-3 or 3-3 partners) whose lengths come from a space with tides of strength e (vacuum: Weyl curvature, squares of coordinates).  Then the inner text feels a force: the four free pushes get a stiffness.
We solve the inner lengths and read the second variation of the action at the solution: four eigenvalues which vanish for e = 0.  How do they grow with e?
The action is Regge's: sum over triangles of area x deficit (all lengths real: the test is done with the sign + + + +)."""
import json
import sys
from itertools import combinations

import mpmath as mp
import numpy as np

mp.mp.dps = 30


def gram(l2, vs):
    o = vs[0]
    g = lambda a, b: mp.mpf(0) if a == b else l2[tuple(sorted((a, b)))]
    return mp.matrix([[(g(o, a) + g(o, b) - g(a, b)) / 2 for b in vs[1:]] for a in vs[1:]])


def angles(l2, s):
    """angle at every triangle of one 4-simplex"""
    G = gram(l2, s) ** -1
    n = 5
    C = mp.matrix(n, n)  # <grad of barycentric coordinates>
    for i in range(4):
        for j in range(4):
            C[i + 1, j + 1] = G[i, j]
    for i in range(4):
        C[0, i + 1] = C[i + 1, 0] = -mp.fsum(G[i, j] for j in range(4))
    C[0, 0] = mp.fsum(G[i, j] for i in range(4) for j in range(4))
    out = {}
    for i, j in combinations(range(n), 2):
        t = tuple(sorted(s[k] for k in range(n) if k not in (i, j)))
        out[t] = mp.acos(-C[i, j] / mp.sqrt(C[i, i] * C[j, j]))
    return out


def area(l2, t):
    a, b, c = (l2[p] for p in combinations(t, 2))
    return mp.sqrt(2 * (a * b + b * c + a * c) - a * a - b * b - c * c) / 4


def darea(l2, t, e):
    if not set(e) <= set(t):
        return mp.mpf(0)
    a, b, c = (l2[p] for p in combinations(t, 2))
    return (a + b + c - 2 * l2[e]) / (16 * area(l2, t))


def force(l2, inner, blocks):
    """d(action)/d(square of inner length) = sum of d(area) x deficit (Schlaefli: the angles themselves do not count)"""
    sums = {}
    for s in blocks:
        for t, a in angles(l2, s).items():
            sums[t] = sums.get(t, 0) + a
    return mp.matrix([mp.fsum(darea(l2, t, e) * (2 * mp.pi - sums[t]) for t in sums if set(e) <= set(t)) for e in inner])


def hessian(l2, inner, blocks, h=mp.mpf(10) ** -10):
    n = len(inner)
    H = mp.matrix(n, n)
    for j, e in enumerate(inner):
        up, dn = dict(l2), dict(l2)
        up[e] += h
        dn[e] -= h
        d = (force(up, inner, blocks) - force(dn, inner, blocks)) / (2 * h)
        for i in range(n):
            H[i, j] = d[i]
    return (H + H.T) / 2


def spectrum(H):
    return sorted((v for v in mp.eigsy(H, eigvals_only=True)), key=abs)


def tide(rng):
    """random curvature table with all traces zero (vacuum), Riemann symmetries; length one"""
    A = rng.normal(size=(4, 4, 4, 4))
    R = A - A.transpose(1, 0, 2, 3)
    R = R - R.transpose(0, 1, 3, 2)
    R = R + R.transpose(2, 3, 0, 1)
    R = R - (R + R.transpose(0, 2, 3, 1) + R.transpose(0, 3, 1, 2)) / 3
    d = np.eye(4)
    kn = lambda h: np.einsum("ac,bd->abcd", h, d) + np.einsum("ac,bd->abcd", d, h) - np.einsum("ad,bc->abcd", h, d) - np.einsum("ad,bc->abcd", d, h)
    ric = np.einsum("abcb->ac", R)
    s = np.trace(ric)
    R = R - kn(ric) / 2 + s / 12 * kn(d)
    assert abs(np.einsum("abcb->ac", R)).max() < 1e-12
    return R / np.linalg.norm(R)


def squares(X, R, e):
    """squared lengths in normal coordinates: |x-y|^2 - e/3 R(x,y,x,y) (first order in the tide, enough: the inner lengths are solved exactly)"""
    out = {}
    for a, b in combinations(range(len(X)), 2):
        d = X[a] - X[b]
        out[a, b] = mp.mpf(float(d @ d)) - mp.mpf(e) * mp.mpf(float(np.einsum("abcd,a,b,c,d", R, X[a], X[b], X[a], X[b]))) / 3
    return out


def ball(kind):
    """outer texts and boundary cells of a ball around text 0"""
    if kind == "birth":
        X = np.array([[1, 1, 1, -1 / 5**0.5], [1, -1, -1, -1 / 5**0.5], [-1, 1, -1, -1 / 5**0.5], [-1, -1, 1, -1 / 5**0.5], [0, 0, 0, 4 / 5**0.5]], float)
        cells = list(combinations(range(1, 6), 4))
    elif kind == "cross":  # 8 texts at +- the axes, 16 cells
        X = np.concatenate([np.eye(4), -np.eye(4)])
        cells = [tuple(1 + k + 4 * s for k, s in enumerate(q)) for q in np.ndindex(2, 2, 2, 2)]
    else:  # 3-3: six texts, 9 cells (join of two triangles)
        c, s = np.cos(2 * np.pi * np.arange(3) / 3), np.sin(2 * np.pi * np.arange(3) / 3)
        X = np.r_[np.c_[c, s, 0 * c, 0 * c], np.c_[0 * c, 0 * c, c, s]]
        cells = [tuple(sorted(a + b)) for a in combinations((1, 2, 3), 2) for b in combinations((4, 5, 6), 2)]
    return X, [(0,) + tuple(c) for c in cells]


def solve(l2, inner, blocks):
    """inner lengths with no force; soft directions are not moved when they are free (least squares step)"""
    for it in range(40):
        F = force(l2, inner, blocks)
        big = max(abs(v) for v in F)
        if big < mp.mpf(10) ** -22:
            break
        H = hessian(l2, inner, blocks)
        w, v = mp.eigsy(H)
        c = v.T * F
        step = v * mp.matrix([(-c[k] / w[k]) if abs(w[k]) > mp.mpf(10) ** -13 else 0 for k in range(len(w))])
        big_step = max(abs(z) for z in step)
        q = min(1, mp.mpf("0.1") / big_step)
        for k, e in enumerate(inner):
            l2[e] += q * step[k]
    return l2, big, it


def run(kind, seed, es):
    rng = np.random.default_rng(seed)
    X, blocks = ball(kind)
    X = X + 0.08 * rng.normal(size=X.shape)
    X = np.r_[[0.05 * rng.normal(size=4)], X]
    R = tide(rng)
    n = len(X)
    pairs = {tuple(sorted(p)) for s in blocks for p in combinations(s, 2)}
    inner = [(0, k) for k in range(1, n)]
    rows = []
    for e in es:
        l2 = {p: v for p, v in squares(X, R, e).items() if p in pairs}
        l2, left, it = solve(l2, inner, blocks)
        w = [float(v) for v in spectrum(hessian(l2, inner, blocks))]
        sums = {}
        for s in blocks:
            for t, a in angles(l2, s).items():
                sums[t] = sums.get(t, 0) + a
        bend = max(abs(float(2 * mp.pi - v)) for t, v in sums.items() if 0 in t)
        rows.append(dict(tide=float(e), force_left=float(left), steps=it, soft=w[:4], next=w[4] if len(w) > 4 else None, largest_bend=bend))
        print(kind, seed, "tide %.3g" % e, "bend %.2e" % bend, "soft", ["%.2e" % z for z in w[:4]], "next %.2e" % w[4], "left %.0e" % left, it, flush=True)
    return rows


if __name__ == "__main__":
    kind, seed = sys.argv[1], int(sys.argv[2])
    rows = run(kind, seed, [float(v) for v in sys.argv[3:]] or [0, 0.03, 0.06, 0.12, 0.24])
    json.dump(dict(kind=kind, seed=seed, rows=rows), open(f"../data/toe_pass13158_bent_{kind}_{seed}.json", "w"), indent=1)
