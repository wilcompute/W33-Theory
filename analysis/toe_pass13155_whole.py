"""Pass 13155b: a start for new partnerships that is quiet for the WHOLE world, and a world grown from five texts.
In 13154 a new pair was quiet by itself; the old long waves then became 6 to 12 times stronger.  New rule: the quiet state of the finished world is one bell curve for all lengths together.
It says what the new length should be when the others are known (mean = a weighted sum of the others) and how much it may still wander.  The new pair is born with just that:
 P(world with new pair) = P(old) x P(new | old).   Old lengths keep their distribution, and nothing pushes on texts (the rule knows only bends).
Quiet state of a list at time t: waves m of the list (inertia C, stiffness K, pitch w), each as wide as Einstein's equation makes a wave that began quiet at the waist: |s(t)|^2 / 2w.
Third rule 'deafK': the wandering part of a new pair has no overlap with the K = 10 longest waves (50: also with those ten times the place).
usage: whole.py SEED TICK ROUNDS BIRTHS whole|own        120 tidy texts, births two per round
       whole.py SEED TICK ROUNDS 0 whole|own N0        starts with N0 texts, their number follows N0 cosh^3 t"""
import json
import os
import sys
from itertools import combinations

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from scipy.spatial import ConvexHull
from toe_pass13151_curved import ETA
from toe_pass13151_rule import World, sphere
from toe_pass13152_tents import key
from toe_pass13152_time import share
from toe_pass13153_friends import pairs
from toe_pass13154_ending import Quantum, Still, inertia_matrix, start

WIDTH = float(os.environ.get("WIDTH", 5.7))  # stiffness of a new pair, in units of the usual old one
UNIT = 1.1671  # pitch^2 of the thin layer in units of the smooth one (tidy world: lowest group 8), from 13154


def width2(w, t):
    """|s|^2 of waves with pitch w at time t; quiet at the waist"""
    if t == 0:
        return np.ones(len(w))
    n = len(w)

    def fr(u, y):
        s, v = y[:n], y[n:]
        return np.r_[v, -3 * np.tanh(u) * v - w**2 / np.cosh(u) ** 2 * s]

    q = solve_ivp(fr, (0, t), np.r_[np.ones(n) + 0j, -1j * w], rtol=1e-8, atol=1e-10)
    assert q.success
    return abs(q.y[:n, -1]) ** 2


def spectrum(Y, T):
    """waves of the finished list on the unit world: pairs, modes (columns, in angles), pitch"""
    N = len(Y)
    w = World(T, N)
    i, j = w.E.T
    l = np.arccos(np.clip((Y[i] * Y[j]).sum(1), -1, 1))
    P, _ = share(w.E, 2 * np.tan(l / 2), N)  # exact answer of lengths to a clock on a round world (l / 2 for short pairs): four clock motions are pushes and must stay so
    H = w.second(l)
    H = (H + H.T) / 2
    A = P.T @ H
    W = np.linalg.pinv(A @ P, rcond=1e-9, hermitian=True)
    K = -(H - A.T @ W @ A)
    e, v = np.linalg.eigh((K + K.T) / 2)
    n = w.m - 4 * N + 10
    if n == 0:
        return w.E, l, np.zeros((w.m, 0)), np.zeros(0), 0
    bad = int((e < -1e-8 * abs(e).max()).sum())
    v = v[:, np.argsort(-abs(e))[:n]]
    v = v - P @ (W @ (A @ v))
    g = -np.sin(l)
    C = inertia_matrix(Y, T) * g[:, None] * g[None]
    c, k = v.T @ C @ v, v.T @ K @ v
    o2, q = eigh((k + k.T) / 2, (c + c.T) / 2)
    return w.E, l, v @ q, np.sqrt(np.maximum(o2 * UNIT, 1e-9)), bad


def layer(Y, T, t, tick=1e-3):
    """thin layer of blocks above the list at time t:  p = B x + C x'   (x = small change of the numbers <Z_i, Z_j>)"""
    import toe_pass13153_inertia as I

    keep, old = {}, np.linalg.eigh
    pin = np.linalg.pinv

    def spy(c):
        keep["C"] = c
        return old(c)

    def spy2(a, **k):
        keep["frame"] = sys._getframe(1)
        return pin(a, **k)

    np.linalg.eigh, np.linalg.pinv = spy, spy2
    try:
        I.inertia(Y, T, t0=t, tick=tick)
        q = keep["frame"].f_locals
        Q, m = np.array(q["Q"]), q["m"]
    finally:
        np.linalg.eigh, np.linalg.pinv = old, pin
    return -(Q[:m, :m] + Q[:m, m:]), keep["C"]


def longest(Y, E, k=10):
    """the ten longest gravity waves of the round world, exact: a constant table of squeezes in the frame that is carried along by (left or right) turning.  A straight line keeps its direction in that
    frame, so the change of a pair is  l v C v / 2  with v = direction of  conj(y_i) y_j  or  y_j conj(y_i).   k = 40: the same ten times 1 and times the place (four numbers, taken at the middle)"""
    a, b = np.array(E).T
    p, q = Y[a], Y[b]
    c = np.arccos(np.clip((p * q).sum(1), -1, 1))
    cross = np.cross(p[:, 1:], q[:, 1:])
    even = p[:, :1] * q[:, 1:] - q[:, :1] * p[:, 1:]
    out = []
    for v in (even - cross, even + cross):
        v = v / np.sin(c)[:, None]
        x, y, z = v.T
        out += [x * y, y * z, x * z, x * x - y * y, x * x + y * y - 2 * z * z]
    L = np.array(out).T * (c * np.sin(c))[:, None]
    if k > 10:
        m = (p + q) / np.linalg.norm(p + q, axis=1)[:, None]
        L = np.concatenate([L] + [L * m[:, [r]] for r in range(4)], 1)
    return L


class Whole(Quantum):
    def tent(f, v, dt):
        """as before; a text with only four partners has no freedom at all (its pairs follow from pushes): the search for the widest gap needs at least one entry"""
        if len({u for q in f.T if v in q for u in q}) > 5 or f.nw:
            return super().tent(v, dt)
        t2 = f.t[v] + dt  # no waves in the world yet: only places move
        f.Z[v], f.t[v] = np.r_[np.sinh(t2), np.cosh(t2) * f.Y[v]], t2

    def push_table(f, every):
        D = np.zeros((len(every), 4 * len(f.Z)))
        for k, (a, b) in enumerate(every):
            for v, o in ((a, b), (b, a)):
                D[k, 4 * v : 4 * v + 4] = f.tangent(v) @ (ETA * f.Z[o])
        return D

    def quiet(f, T):
        """list of pairs, coordinates of all waves as sums over lengths (rows), pitch, width^2"""
        E, l, M, w, bad = spectrum(np.array(f.Y), np.array(sorted(T)))
        t = float(np.mean(f.t))
        E = [key(int(a), int(b)) for a, b in E]
        if not len(w):
            return E, np.zeros((0, len(E))), w, w, bad
        M = M * (-np.sin(l) * np.cosh(t) ** 2)[:, None]
        # rows n with n . wave = 1 and n . push = 0
        u, s, _ = np.linalg.svd(f.push_table(E), full_matrices=False)
        u = u[:, s > 1e-8 * s[0]]
        B = np.c_[M, u]
        assert B.shape[0] == B.shape[1], B.shape
        return E, np.linalg.inv(B)[: len(w)], w, width2(w, t), bad

    def expect(f):
        """bell curve of all lengths of the finished list"""
        E, n, w, s2, bad = f.quiet(f.goal)
        f.badlists += bad > 0
        f.A = (n.T * (w / s2)) @ n
        f.names = E

    def begin(f, tr, rng):
        if f.mode == "own":
            return super().begin(tr, rng)
        if f.mode.startswith("deaf"):
            return f.deaf(tr, rng, int(f.mode[4:]))
        two = [q for q in f.T if set(tr) <= set(q)]
        e = key(*(set(two[0]) ^ set(two[1])))
        if not f.flip(tr, "straight", rng):
            return False
        f.columns(np.eye(f.nw, f.nw + 1))
        z = f.names.index(e)
        miss = [k for k, q in enumerate(f.names) if q not in f.x and q != e]
        have = [k for k, q in enumerate(f.names) if q in f.x and q != e]
        A = f.A
        row = A[z]
        if miss:  # pairs that are not there yet: averaged over
            row = row - A[z, miss] @ np.linalg.solve(A[np.ix_(miss, miss)], A[miss])
        g = row[z]
        u = {f.names[k]: row[k] / g for k in have}
        u[e] = 1.0
        f.reach.append(float(g))
        f.new.append((e, dict(u)))
        # the length of the new pair:  u.x = new wandering part.  flip() gave it a value for every old wave: move it so that u.x = 0 for old waves, 1 for the new column
        d = -sum(q * f.x[k] for k, q in u.items())
        d = d + np.eye(f.nw)[-1]
        f.shift(tr, e, d)
        for k, q in u.items():
            f.p[k] = f.p[k] + f.sign * 1j * g * q * np.eye(f.nw)[-1]
        return True

    def deaf(f, tr, rng, k):
        """new pair whose wandering part has nothing in common with the k longest old waves: u.push = 0 and u.(long wave) = 0, shortest such u"""
        two = [q for q in f.T if set(tr) <= set(q)]
        e = key(*(set(two[0]) ^ set(two[1])))
        if not f.flip(tr, "straight", rng):
            return False
        f.columns(np.eye(f.nw, f.nw + 1))
        every = list(f.x)
        at = every.index(e)
        X = np.array([f.x[q] for q in every])
        L = longest(np.array(f.Y), every, k)
        D = f.push_table(every)
        D = np.c_[D / np.linalg.norm(D, axis=0).max(), L / np.linalg.norm(L, axis=0).max()]
        q, s, _ = np.linalg.svd(D, full_matrices=False)
        q = q[:, s > 1e-7 * s[0]]
        u = -q @ q[at]
        u[at] += 1
        f.reach.append(float(u[at]))
        u /= u[at]
        f.shift(tr, e, -(u @ X) + np.eye(f.nw)[-1])
        for c, z in zip(every, u):
            f.p[c] = f.p[c] + f.sign * 1j * f.width * f.unit * z * np.eye(f.nw)[-1]
        return True

    def shift(f, tr, e, d):
        from toe_pass13151_curved import P4, TRI, second

        vs = list(tr) + [e[0], e[1]]
        ks = [key(vs[a], vs[b]) for a, b in P4]
        z = ks.index(e)
        G = f.block([f.Z[u] for u in vs])
        S, B = second(G)[0], f.bends(G)
        dx = np.zeros((10, f.nw), complex)
        dx[z] = d
        f.x[e] = f.x[e] + d
        for k, q in zip(ks, S @ dx):
            f.p[k] = f.p[k] + q
        for t3, val in zip(TRI, B @ dx):
            k = key(*[vs[a] for a in t3])
            if k in f.b:
                f.b[k] = f.b[k] + val

    def finish(f, rng):
        """partner changes until the list is the hull"""
        f.goal = {key(*map(int, t)) for t in ConvexHull(np.array(f.Y)).simplices}
        want = pairs(f.goal)
        if f.mode == "whole" and want - set(f.x):
            f.expect()
        going = True
        while going and f.T != f.goal:
            going = False
            for e in sorted(set(f.x) - want):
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
                if key(*(set(two[0]) ^ set(two[1]))) in want - set(f.x) and f.begin(tr, rng):
                    going = True
                    break
        return f.T == f.goal

    def motion(f):
        """all waves of the list: q = size, v = speed (from the pushes, background taken out), and the quiet value of v / q"""
        Y, T = np.array(f.Y), np.array(sorted(f.T))
        E, n, w, s2, bad = f.quiet(f.T)
        t = float(np.mean(f.t))
        B, C = layer(Y, T, t)
        x, p = np.array([f.x[k] for k in E]), np.array([f.p[k] for k in E])
        M = np.linalg.pinv(n)
        q = n @ x
        c = M.T @ C @ M
        v = np.linalg.solve((c + c.T) / 2, M.T @ (p - B @ x))
        h = 1e-4
        real = 2 * np.tanh(t) + (np.log(width2(w, t + h)) - np.log(width2(w, max(0, t - h)))) / (2 * (h + min(h, t)))
        return E, w, s2, q, v, real, M, (c + c.T) / 2

    def speed(f):
        """a new pair must also move as the quiet whole moves (set one tick after birth, when all texts are at one time again).  For every new pair one number: p += a u (u.x)"""
        E, w, s2, q, v, real, M, c = f.motion()
        R = c @ (v @ np.linalg.inv(q)).real - c * ((real[None] + real[:, None]) / 2)
        R = (R + R.T) / 2
        n = f.quiet(f.T)[1]
        A = (n.T * (w / s2)) @ n
        z = [E.index(e) for e, _ in f.new if e in E]
        U = A[z] / A[z, z][:, None]  # knows only bends: nothing pushes on texts
        W = U @ M  # new pairs x waves
        G = (W @ W.T) ** 2
        a = -np.linalg.lstsq(G, np.einsum("ei,ij,ej->e", W, R, W), rcond=1e-10)[0]
        x = np.array([f.x[k] for k in E])
        f.before = float(np.linalg.norm(R))
        f.after = float(np.linalg.norm(R + W.T @ (a[:, None] * W)))
        dp = U.T @ (a[:, None] * (U @ x))
        for k, z in zip(E, dp):
            f.p[k] = f.p[k] + z
        f.chirps.append((f.before, f.after))
        f.new = []

    def read(f):
        """power of every wave of the finished list, divided by what Einstein's equation gives for a wave that began quiet"""
        E, n, w, s2, bad = f.quiet(f.T)
        if not len(w):
            return w, w
        x = np.array([f.x[k] for k in E])
        nn = f.norm()
        nn = (nn + nn.conj().T) / 2 * -f.sign
        f.least = float(np.linalg.eigvalsh(nn).min())
        q = n @ x
        pw = np.einsum("ij,jk,ik->i", q, np.linalg.inv(nn), q.conj()).real
        return w, pw * 2 * w / s2


def fresh(Y, T, seed, dt, mode, five):
    if five:
        w = World(T, 5)
        f = Whole(Y, T, 0.0, np.zeros((w.m, 0), complex), w.E, 0)
        f.sign = -1
        f.unit = 40.0
    else:
        Y, T, w, l, K, v, ek = start(seed, dt) if Y is None else plain(Y, T)
        E, l, M, om, _ = spectrum(Y, T)
        g = -np.sin(l)
        f = Whole(Y, T, 0.0, ((g[:, None] * M) / np.sqrt(2 * om)).astype(complex), w.E, len(om))
        f.sign = -1
        q = -1j * UNIT * ((K @ M) / g[:, None]) / om / np.sqrt(2 * om)
        for k, c in enumerate(w.E):
            f.p[key(int(c[0]), int(c[1]))] = q[k]
        x0 = np.array(list(f.x.values()))
        f.unit = float(np.sqrt((abs(q) ** 2).sum() / (abs(x0) ** 2).sum()))
    f.kick, f.dt, f.low, f.width, f.mode, f.memo, f.reach, f.badlists, f.least, f.chirps, f.new = 0.0, dt, 1e-3, WIDTH, mode, {}, [], 0, 1.0, [], []
    return f


def plain(Y, T):
    T = np.sort(T, 1)
    w = World(T, len(Y))
    i, j = w.E.T
    l = np.arccos((Y[i] * Y[j]).sum(1))
    P, _ = share(w.E, 2 * np.tan(l / 2), len(Y))
    H = w.second(l)
    H = (H + H.T) / 2
    A = P.T @ H
    return Y, T, w, l, -(H - A.T @ np.linalg.pinv(A @ P, rcond=1e-9, hermitian=True) @ A), None, None


def simplex(seed):
    Y = np.linalg.svd(np.eye(5) - 0.2)[0][:, :4]
    Y = Y / np.linalg.norm(Y, axis=1)[:, None] @ np.linalg.qr(np.random.default_rng(seed).normal(size=(4, 4)))[0]
    return Y, np.array(list(combinations(range(5), 4)))


def grow_step(f, rng, five):
    if five:  # newborn goes to the biggest family
        q = max(sorted(f.T), key=lambda q: abs(np.linalg.det(np.array([f.Y[u] for u in q]))) if min(np.linalg.solve(np.array([f.Y[u] for u in q]).T, sum(f.Y[u] for u in q))) > 0 else 0)
    else:
        q = sorted(f.T)[rng.integers(len(f.T))]
    f.birth(q, Still(rng))
    return f.finish(rng)


if __name__ == "__main__":
    seed, dt, rounds, births, mode = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    five = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    f = fresh(*((simplex(seed) if five == 5 else sphere(five, seed)) if five else (None, None)), seed, dt, mode, five == 5)
    rng = np.random.default_rng(seed)
    rows, made, stuck = [], 0, 0
    for r in range(rounds):
        for u in rng.permutation(len(f.Y)):
            f.tent(int(u), (r + 1) * dt - f.t[u])
        t = (r + 1) * dt
        if f.mode == "whole" and f.new:
            f.speed()
        f.new = []
        todo = int(five * np.cosh(t) ** 3) - len(f.Y) if five else min(2, births - made)
        last = r == rounds - 1
        for _ in range(0 if last else todo):
            stuck += not grow_step(f, rng, five)
            made += 1
        if last or r % max(1, rounds // 8) == 0:
            for u in range(len(f.Y)):  # newborn texts catch up is done by the next round; read only on even fronts
                pass
            if last or not todo:
                w, p = f.read()
                rows.append(dict(t=t, texts=len(f.Y), waves=len(w), pitch=w.tolist(), power=p.tolist(), least_norm=f.least))
                k = min(10, len(w))
                if k:
                    print(round(t, 3), len(f.Y), len(w), "ten longest: mean power / Einstein", round(float(p[:k].mean()), 3), "scatter", round(float(p[:k].std()), 3), "reach", round(min(f.reach, default=1), 3), "next 24", round(float(p[10:34].mean()), 3), "all: median", round(float(np.median(p)), 3), "least norm", round(f.least, 3), "error", "%.1e" % f.worst, flush=True)
    print(sys.argv[1:], "births", made, "begun", f.free, "ended", f.ended, "unfinished", int(stuck), "lists with wrong stiffness", f.badlists, "speed misfit before, after", np.round(f.chirps[-3:], 3).tolist())
    json.dump(dict(args=sys.argv[1:], births=made, begun=f.free, ended=f.ended, unfinished=int(stuck), rows=rows), open(f"../data/toe_pass13155_whole_{f'from{five}' if five else 'tidy'}_{seed}_{dt}_{rounds}_{births}_{mode}_{WIDTH}.json", "w"), indent=1)
