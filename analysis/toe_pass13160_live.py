"""Pass 13160c2: the grains of 13160c live through time.  A grain that stays at a text adds to light one phase only: (mass) x (time between the text now and the text a tick later).
So in the move of one text by one tick, one number is new: the slope of the strut gets  8 pi G m / sinh(tick).  Nothing else in the law is touched.
Tests: (1) the rule at rest found in 13160c is the rule of the 4-dimensional blocks, with 8 pi G and nothing fitted; (2) the moves still have an answer (they would not, were the source inconsistent);
(3) the weights read from the bend alone stay what they were; (4) what happens if a weight is changed on the way.
usage: live.py N SEED TICKS"""
import json
import sys
from itertools import combinations

import numpy as np
import toe_pass13158_local as L
import toe_pass13159_squeeze as Q
from scipy.optimize import nnls
from toe_pass13151_curved import ETA
from toe_pass13151_rule import sphere
from toe_pass13152_tents import Front, key
from toe_pass13160_balance import rules



class Grain(Front):
    """tent of 13152 with the strut row completed: the row of zeros in rhs becomes the grain"""

    def tent(f, v, dt):
        import toe_pass13152_tents as M

        real = M.np.zeros
        def zeros(shape, *a, **k):
            r = real(shape, *a, **k)
            if shape == (1, f.nw):  # the strut's own slope before the move
                r = r + f.pull * f.m[v] / np.sinh(dt)
            return r

        class N:
            def __getattr__(s, n):
                return zeros if n == "zeros" else getattr(np, n)

        M.np = N()
        try:
            super().tent(v, dt)
        finally:
            M.np = np


def pushes(f, names):
    D, n = np.zeros((len(names), 4 * len(f.Z))), np.zeros(4 * len(f.Z))
    B = [np.linalg.svd((z * ETA)[None])[2][1:] for z in f.Z]
    for k, (i, j) in enumerate(names):
        D[k, 4 * i : 4 * i + 4], D[k, 4 * j : 4 * j + 4] = B[i] @ (ETA * f.Z[j]), B[j] @ (ETA * f.Z[i])
    for v, (t, y) in enumerate(zip(f.t, f.Y)):
        n[4 * v : 4 * v + 4] = B[v] @ (ETA * np.r_[np.cosh(t), np.sinh(t) * y])
    return D, n


def weights(f, w):
    """read the weights from the bend: rules of all pushes = m x (time direction)"""
    F = w.frame(np.array(f.Y), np.array(sorted(f.T)), np.array(f.t))
    D, n = pushes(f, F["names"])
    x, p = np.array([f.x[q] for q in F["names"]])[:, 0], np.array([f.p[q] for q in F["names"]])[:, 0]
    r = D.T @ (p + F["Q0"] @ x)
    N = len(f.Y)
    r, n = r.reshape(N, 4), n.reshape(N, 4)
    m = (r * n).sum(1) / (n * n).sum(1)
    side = r - m[:, None] * n
    return m, float(abs(side).max() / abs(m).max()), F, D, n


if __name__ == "__main__":
    N, seed, ticks = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    Y, T = sphere(N, seed)
    T = np.sort(T, 1)
    E, l, H, _ = rules(Y, T)
    a, b = E.T
    C = np.zeros((N, len(E)))
    C[a, np.arange(len(E))] = C[b, np.arange(len(E))] = np.tan(l / 2)
    U = 2 * C.T
    m = np.zeros(N)
    m[0] = 1
    for many in (5, 14, 30):
        near = np.argsort(np.arccos(np.clip(-Y @ Y[0], -1, 1)))[:many]
        z, left = nnls(Y[near].T, -Y[0])
        if left < 1e-9:
            break
    m[near] += z
    u = np.linalg.lstsq(C @ H @ U, 8 * np.pi * m, rcond=1e-9)[0]
    dl = U @ u
    w = L.make(seed, 0.01, 5, None)
    w.lifting = True
    t0 = 1e-3
    f = Grain(Y, T, t0, np.cosh(t0) ** 2 * (-np.sin(l) * dl)[:, None], E, 1)
    f.m = m
    got, side, F, D, n = weights(f, w)
    s = float(got @ m / (m @ m))
    out = dict(N=N, seed=seed, strength_of_4d_rule_over_8piG=s / (8 * np.pi), weights_error_at_start=float(abs(got / s - m).max()), sideways=side)
    print(out, flush=True)
    # exact start of the 4-dimensional rule: smallest speeds that repair what is left
    F = w.frame(np.array(f.Y), np.array(sorted(f.T)), np.array(f.t))
    x = np.array([f.x[q] for q in F["names"]])[:, 0]
    sg = np.sign(s)
    want = sg * 8 * np.pi * (n.reshape(N, 4) * m[:, None]).ravel()
    p = -F["Q0"] @ x + np.linalg.lstsq(D.T, want, rcond=1e-9)[0]
    for q, v in zip(F["names"], p):
        f.p[q] = np.array([v])
    rng = np.random.default_rng(1)
    for case, scale in (("true", 1.0), ("no grain in the law", 0.0), ("double", 2.0), ("wrong sign", -1.0), ("weight + 1 per cent after two ticks", 1.0)):
        import copy

        g = copy.deepcopy(f)
        g.pull, rows = -scale * sg * 8 * np.pi, []  # minus: the phase of a grain is -m x (own time);  <Z, Z'> = cosh(tick)
        g.worst = 0
        for k in range(ticks if case == "true" else 3):
            if k == 2 and case.startswith("weight"):
                rows.append(dict(leftover_before=float(g.worst)))
                g.m = 1.01 * m
            for v in rng.permutation(N):
                g.tent(int(v), 0.02)
            if k in (0, 2, ticks // 2, ticks - 1):
                got, side, *_ = weights(g, w)
                got = got * sg / (8 * np.pi)
                rows.append(dict(t=float(g.t[0]), grain=float(got[0]), largest_error=float(abs(got - m).max()), sideways=side, leftover=float(g.worst)))
        out[case] = rows
        print(case, [{a: float("%.4g" % b) for a, b in r.items()} for r in rows], flush=True)
    json.dump(out, open(f"../data/toe_pass13160_live_{N}_{seed}.json", "w"), indent=1)
