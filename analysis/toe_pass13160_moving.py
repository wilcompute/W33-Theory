"""Pass 13160c3: grains that MOVE through the closed world.  A text that carries a grain follows the grain; light reads only m x (own time of the grain), the length of its strut.
Balance needed now: not only the weights, also the turning momenta:  sum m (Z x U) = 0  (Z place, U direction in time: ten numbers).
Test: which ways through the world does darkness allow?  free fall (straightest way) / the same start but then slowing down by itself / a way that is bent sideways.
usage: moving.py N SEED TICKS SPEED"""
import copy
import json
import sys

import numpy as np
import toe_pass13158_local as L
import toe_pass13159_squeeze as Q
from scipy.optimize import nnls
from toe_pass13151_curved import ETA
from toe_pass13151_rule import sphere
from toe_pass13160_live import Grain, pushes


def way(z0, u0, s):
    """free fall in the round growing world: a plane cut"""
    return np.cosh(s) * z0 + np.sinh(s) * u0


def arrive(z0, u0, t):
    """own time at which the free grain reaches world time t"""
    lo, hi = -1.0, 5.0
    for _ in range(80):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if way(z0, u0, s)[0] < np.sinh(t) else (lo, s)
    return s


if __name__ == "__main__":
    N, seed, ticks, speed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    Y, T = sphere(N, seed)
    T, t0 = np.sort(T, 1), 0.05
    n = np.c_[np.full(N, np.cosh(t0)), np.sinh(t0) * Y]
    Z = np.c_[np.full(N, np.sinh(t0)), np.cosh(t0) * Y]
    # grain 0: mass 1, given speed; helpers on the other side get the smallest side momenta that balance, then their energies, then their masses
    e = np.linalg.svd(Y[0][None])[2][1]
    q = {0: speed / np.sqrt(1 - speed**2) * e}
    near = np.argsort(Y @ Y[0])[:14]
    frame = {v: np.linalg.svd(Y[v][None])[2][1:] for v in near}
    wedge = lambda y, k: (np.outer(y, k) - np.outer(k, y))[np.triu_indices(4, 1)]
    A = np.array([wedge(Y[v], b) for v in near for b in frame[v]]).T
    E0 = np.sqrt(1 + q[0] @ q[0])
    En = nnls(Y[near].T, -E0 * Y[0])[0]
    for _ in range(200):  # only helpers with energy may carry momentum; both balances together
        side = (np.repeat(En, 3) * np.linalg.lstsq(A * np.repeat(En, 3), -wedge(Y[0], q[0]), rcond=1e-12)[0]).reshape(-1, 3)
        for v, k in zip(near, side):
            q[int(v)] = k @ frame[v]
        # boosts:  Z^0 P^i - P^0 Z^i  =  sinh t0 q^i - E Y^i  (per grain)
        En, left = nnls(Y[near].T, sum(q.values()) * np.sinh(t0) / 1.0 - E0 * Y[0])
    energy = {0: E0, **{int(v): z for v, z in zip(near, En)}}
    carry = [v for v in energy]
    m, P = np.zeros(N), np.zeros((N, 5))
    for v in carry:
        P[v] = energy[v] * n[v] + np.r_[0, q[v]]
        m2 = energy[v] ** 2 - q[v] @ q[v]
        assert m2 > -1e-12, "helper lighter than its momentum"
        m[v] = np.sqrt(max(m2, 0))
    charge = sum(np.outer(Z[v], P[v]) - np.outer(P[v], Z[v]) for v in carry)
    print("unbalanced", left, abs(charge).max(), "masses", m[m > 0].round(3), flush=True)
    U = np.array([P[v] / m[v] if m[v] > 1e-6 else n[v] for v in range(N)])
    w = L.make(seed, 0.01, 5, None)
    w.lifting = True
    from itertools import combinations

    pairs = np.array(sorted({tuple(sorted(p)) for k in T.tolist() for p in combinations(k, 2)}))
    f = Grain(Y, T, t0, np.zeros((len(pairs), 1)), pairs, 1)
    f.m = m
    F = w.frame(np.array(f.Y), np.array(sorted(f.T)), np.array(f.t))
    D, _ = pushes(f, F["names"])
    B = [np.linalg.svd((z * ETA)[None])[2][1:] for z in f.Z]
    want = -8 * np.pi * np.concatenate([B[v] @ (ETA * P[v]) for v in range(N)])
    p = np.linalg.lstsq(D.T, want, rcond=1e-9)[0]
    out = dict(N=N, seed=seed, speed=speed, masses=m[m > 0].tolist(), start_leftover=float(np.linalg.norm(D.T @ p - want) / np.linalg.norm(want)))
    for sign in (1, -1):  # sign of the rule: fixed once by the grain at rest (live.py)
        g = copy.deepcopy(f)
        for k, v in zip(F["names"], p):
            g.p[k] = np.array([v * sign])
        g.trial = sign
        f.start = getattr(f, "start", {})
        f.start[sign] = g
    rng = np.random.default_rng(1)
    for case in ("free fall", "slows down", "bent sideways", "rest instead"):
        best = None
        for sign in (1, -1) if case == "free fall" else (good,):
            g = copy.deepcopy(f.start[sign])
            g.worst, g.pull = 0, 8 * np.pi
            t, trace = t0, []
            for k in range(ticks):
                t += 0.02
                for v in rng.permutation(N):
                    if m[v] > 1e-6:
                        s = arrive(Z[v], U[v], t)
                        z = way(Z[v], U[v], s)
                        y = z[1:] / np.linalg.norm(z[1:])
                        if v == 0 and k >= 1:
                            if case == "slows down":
                                y = Y[0] * np.cos(a := 0.9 * np.arccos(min(1, y @ Y[0]))) + e * np.sin(a)
                            if case == "bent sideways":
                                o = np.linalg.svd(np.array([Y[0], e]))[2][2]
                                y = y + 0.1 * (t - t0 - 0.02) * o
                                y /= np.linalg.norm(y)
                            if case == "rest instead":
                                y = g.Y[0]
                        old = g.Z[v]
                        g.Y[v] = y
                        z2 = np.r_[np.sinh(t), np.cosh(t) * y]
                        own = np.arccosh((old * ETA) @ z2)
                        g.m = m * np.sinh(t - g.t[v]) / np.sinh(own)  # Grain divides by sinh(tick): own time of the grain instead
                    else:
                        g.m = m
                    g.tent(int(v), t - g.t[v])
                trace.append(float(g.worst))
            if best is None or trace[-1] < best[0]:
                best = (trace[-1], sign, trace)
        if case == "free fall":
            good = best[1]
        out[case] = best[2]
        print(case, "sign", best[1], "leftover", ["%.1e" % x for x in best[2]], flush=True)
    out["moved"] = float(np.arccos(min(1, way(Z[0], U[0], arrive(Z[0], U[0], t))[1:] @ Y[0] / np.cosh(t))))
    print("moved", out["moved"], "start", out["start_leftover"])
    json.dump(out, open(f"../data/toe_pass13160_moving_{N}_{seed}_{speed:g}.json", "w"), indent=1)
