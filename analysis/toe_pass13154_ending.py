"""Pass 13154b: how a partnership ends.  Growing round world (tents.py), now with its whole QUANTUM state: a Gaussian state is a set of complex wave solutions (one column per wave).
Start: every wave as quiet as allowed.  New pair (two families -> three): one more column, the new length in a quiet state.  End of a pair (three families around it -> two): the pair becomes
an inner line of the finished past, so its push must vanish,  p_e + dS/dx_e = 0 : ONE condition on the columns, one column goes.  So births may happen anywhere; list always finished to the hull.
usage: ending.py SEED TICK ROUNDS BIRTHS [WIDTH]"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial import ConvexHull
from toe_pass13151_curved import ETA, P4, TRI, second
from toe_pass13151_rule import World, sphere
from toe_pass13152_tents import Front, key, waves
from toe_pass13152_time import share
from toe_pass13153_friends import pairs
from toe_pass13153_inertia import inertia


class Still:
    """dice for the place of birth, no noise for the lengths"""

    def __init__(s, r):
        s.dirichlet = r.dirichlet

    def normal(s, size):
        return np.zeros(size)


class Quantum(Front):
    ended = 0

    def tangent(f, v):
        """four directions in which text v can be pushed in the growing world"""
        k = (v, f.t[v])
        if k not in f.memo:
            f.memo[k] = np.linalg.svd((f.Z[v] * ETA)[None])[2][1:]
        return f.memo[k]

    def columns(f, B):
        for q in (f.x, f.p, f.b):
            for k in q:
                q[k] = q[k] @ B
        f.nw = B.shape[1]

    def norm(f):
        x, p = np.array(list(f.x.values())), np.array([f.p[k] for k in f.x])
        return 1j * (x.conj().T @ p - p.conj().T @ x)

    def begin(f, tr, rng):
        two = [q for q in f.T if set(tr) <= set(q)]
        e = key(*(set(two[0]) ^ set(two[1])))
        if not f.flip(tr, "straight", rng):
            return False
        f.columns(np.eye(f.nw, f.nw + 1))
        # new column: new length 1 and what the tile adds.  Which part of the length is real?  u.x = length with all pushes of texts taken out (u.push = 0, shortest such u).
        # old waves are given u.x = 0 (that is only a choice of columns), then the quiet factor exp(- g (u.x)^2 / 2) gives the new column the push i g u and leaves the old ones alone
        vs = list(tr) + [e[0], e[1]]
        ks = [key(vs[a], vs[b]) for a, b in P4]
        z = ks.index(e)
        G = f.block([f.Z[u] for u in vs])
        S, BB = second(G)[0], f.bends(G)
        every = list(f.x)
        at = every.index(e)
        Z = np.array(f.Z)
        D = np.zeros((len(every), 4 * len(Z)))
        for k, (a, b) in enumerate(every):
            for v, o in ((a, b), (b, a)):
                D[k, 4 * v : 4 * v + 4] = f.tangent(v) @ (ETA * Z[o])
        q, r = np.linalg.eigh(D.T @ D)
        r = r[:, q > 1e-10 * q[-1]] / np.sqrt(q[q > 1e-10 * q[-1]])
        u = -(D @ r) @ (r.T @ D[at])
        u[at] += 1
        f.reach.append(float(u[at]))
        u /= u[at]
        X = np.array([f.x[k] for k in every])
        dx = np.zeros((10, f.nw), complex)
        dx[z] = -(u @ X)
        dx[z, -1] += 1
        f.x[e] = f.x[e] + dx[z]
        for k, q in zip(ks, S @ dx):
            f.p[k] = f.p[k] + q
        g = f.width * f.unit
        for k, q in zip(every, u):
            f.p[k] = f.p[k] + f.sign * 1j * g * q * np.eye(f.nw)[-1]
        for t3, val in zip(TRI, BB @ dx):
            k = key(*[vs[a] for a in t3])
            if k in f.b:
                f.b[k] = f.b[k] + val
        return True

    def end(f, e):
        fam = [q for q in f.T if set(e) <= set(q)]
        if len(fam) != 3:
            return False
        tr = sorted({u for q in fam for u in q} - set(e))
        if len(tr) != 3 or any(set(tr) <= set(q) for q in f.T):
            return False
        vs = tr + list(e)
        z = np.array([f.Z[u] for u in vs])
        n = np.linalg.svd(z[:, 1:].T)[2][-1]
        n = n * np.sign(n[0])
        if not ((n[:3] > 0).all() and (n[3:] < 0).all() and -n[3:] @ z[3:, 0] < n[:3] @ z[:3, 0]):
            return False  # the triangle must lie in the future of the pair
        f.add(vs, {})
        c = f.p[key(*e)]
        w = np.linalg.svd(c[None])[2][1:].conj().T
        f.columns(w)
        del f.x[key(*e)], f.p[key(*e)]
        for u in tr:
            del f.b[key(u, *e)]
        for q in fam:
            f.T.remove(q)
        f.T |= {key(*tr, u) for u in e}
        f.ended += 1
        return True


def start(seed, dt, width=1.0):
    N = 120
    Y, T = sphere(N, seed)
    T = np.sort(T, 1)
    w = World(T, N)
    i, j = w.E.T
    l = np.arccos((Y[i] * Y[j]).sum(1))
    P, _ = share(w.E, l, N)
    H = w.second(l)
    H = (H + H.T) / 2
    A = P.T @ H
    W = np.linalg.pinv(A @ P, rcond=1e-9, hermitian=True)
    K = -(H - A.T @ W @ A)
    e, v = np.linalg.eigh((K + K.T) / 2)
    v, e = v[:, e > 1e-8], e[e > 1e-8]
    v = v - P @ (W @ (A @ v))
    return Y, T, w, l, K, v, e


def inertia_matrix(Y, T):
    """as inertia(), but the matrix itself, in the variable cos l"""
    import toe_pass13153_inertia as I

    keep = {}
    old = np.linalg.eigh

    def spy(C):
        keep["C"] = C
        return old(C)

    np.linalg.eigh = spy
    try:
        I.inertia(Y, T, t0=0.001, tick=0.01)
    finally:
        np.linalg.eigh = old
    return keep["C"]


if __name__ == "__main__":
    seed, dt, rounds, births = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    width = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
    Y, T, w, l, K, v, ek = start(seed, dt)
    g = -np.sin(l)
    C = inertia_matrix(Y, T) * g[:, None] * g[None]  # in lengths
    a, b = v.T @ C @ v, np.diag(ek)
    s = np.linalg.cholesky(np.linalg.inv((a + a.T) / 2)) if np.linalg.eigvalsh((a + a.T) / 2).min() > 0 else None
    o2, q = np.linalg.eigh(s.T @ b @ s)
    modes = v @ s @ q  # C-normal
    unit = 8 / o2[:10].mean()  # lowest group: pitch^2 = 8
    om = np.sqrt(o2 * unit)
    print("pitch^2", np.round((om**2)[[0, 9, 10, 33, 34, 75, -1]], 2))
    f = Quantum(Y, T, 0.0, (g[:, None] * modes).astype(complex) / np.sqrt(2 * om), w.E, len(om))
    f.kick, f.dt, f.low, f.width, f.sign = 0.0, dt, 1e-3, width, 1
    M = (K @ modes) / g[:, None]  # push per time, in cos l
    # size of one unit of push: found by the first check below (free evolution of the lowest wave)
    beta = float(sys.argv[6]) if len(sys.argv) > 6 else 1.1671
    for k, c in enumerate(w.E):
        f.p[key(int(c[0]), int(c[1]))] = -1j * beta * M[k] / om / np.sqrt(2 * om)
    nn = f.norm()
    print("norm at start", np.round(np.diag(nn).real[[0, 5, 100, -1]], 5), "off", float(abs(nn - np.diag(np.diag(nn))).max()))
    # p = i g x has norm -2 g |x|^2 with this norm(), the old waves have the sign of nn
    f.sign = -1 if nn[0, 0].real > 0 else 1
    f.memo, f.reach = {}, []
    # usual stiffness of a quiet old wave per unit of cos l: median of push / length over pairs
    x0, p0 = np.array(list(f.x.values())), np.array([f.p[k] for k in f.x])
    f.unit = float(np.sqrt((abs(p0) ** 2).sum() / (abs(x0) ** 2).sum()))
    print("unit", f.unit)
    rng = np.random.default_rng(seed)
    ode = solve_ivp(lambda t, y: [y[1], -3 * np.tanh(t) * y[1] - 8 / np.cosh(t) ** 2 * y[0]], (0, dt * rounds + 0.1), [1, -1j * np.sqrt(8)], rtol=1e-10, atol=1e-12, dense_output=True)
    dl = modes[:, :10] / l[:, None]
    rows, made, stuck = [], 0, 0

    def look(t):
        n = f.norm()
        n = (n + n.conj().T) / 2 * np.sign(nn[0, 0].real)
        ev = np.linalg.eigvalsh(n)
        sel = np.array([key(int(a), int(b)) in f.x for a, b in w.E])
        c = waves(f, 120, dl[sel], l[sel], w.E[sel])[0]
        pw = np.diag(c @ np.linalg.inv(n) @ c.conj().T).real * 2 * om[:10]
        return [t, float(pw.mean()), float(pw.std()), float(abs(ode.sol(t)[0]) ** 2), len(f.Y), f.nw, len(f.x) - 4 * len(f.Y) + 10, f.free, f.ended, float(ev.min()), float(f.worst)]

    for r in range(rounds):
        for u in rng.permutation(len(f.Y)):
            f.tent(int(u), (r + 1) * dt - f.t[u])
        rows.append(look((r + 1) * dt))
        for _ in range(2 if made < births else 0):
            q = sorted(f.T)[rng.integers(len(f.T))]
            f.birth(q, Still(rng))
            made += 1
            goal = {key(*map(int, t)) for t in ConvexHull(np.array(f.Y)).simplices}
            going = True
            while going and f.T != goal:
                going = False
                have, want = set(f.x), pairs(goal)
                for e in sorted(have - want):
                    if f.end(e):
                        going = True
                        break
                if going:
                    continue
                tri = {}
                for t in f.T:
                    for tr in combinations(t, 3):
                        tri.setdefault(tr, []).append(t)
                for tr, two in sorted(tri.items()):
                    if key(*(set(two[0]) ^ set(two[1]))) in want - have and f.begin(tr, rng):
                        going = True
                        break
            stuck += f.T != goal
    print("births", made, "begun", f.free, "ended", f.ended, "unfinished", stuck, "wrong", inertia(np.array(f.Y), np.array(sorted(f.T)))["wrong_sign"])
    for q in rows[:: max(1, rounds // 6)] + [rows[-1]]:
        print([float("%.4g" % z) for z in q])
    json.dump(dict(seed=seed, tick=dt, births=made, begun=f.free, ended=f.ended, unfinished=int(stuck), width=width, rows=rows), open(f"../data/toe_pass13154_ending_{seed}_{dt}_{rounds}_{births}_{width}.json", "w"), indent=1)
