"""Pass 13152e: births while gravity waves pass.  Einstein's empty growing world (de Sitter), curved blocks, real time.  The front moves on one text at a time (tent): a text moves on by one tick,
every family around it becomes one block.  State of the front: small changes x of all pairs, their momenta p (= slope of the action of everything behind the front),
and the bend b at every triangle.  All three are kept as linear functions of the starting waves.
Birth: a text appears inside a family = one block.  It brings four pairs.  New partners: two families that share a triangle become three families around a new pair = one block;
the new length is NOT fixed by the law.  Choices: 'straight' = triangle that disappears inside gets no curvature; 'random' = straight + unit kick.
Start: at the narrowest moment, the 10 longest waves let go at rest.
usage: tents.py N SEED TICK ROUNDS BIRTHS FLIPS CHOICE"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.integrate import solve_ivp
from toe_pass13151_curved import ETA, P4, TRI, dang, second
from toe_pass13151_rule import World, sphere
from toe_pass13152_time import share

E10 = np.zeros((10, 5, 5))
for k_, (a_, b_) in enumerate(P4):
    E10[k_, a_, b_] = E10[k_, b_, a_] = 1
key = lambda *q: tuple(sorted(q))


class Front:
    def __init__(f, Y, T, t, x, pairs, nw):
        f.Z = [np.r_[np.sinh(t), np.cosh(t) * y] for y in Y]
        f.Y, f.t = [np.array(y) for y in Y], [t] * len(Y)
        f.T = {key(*map(int, q)) for q in T}
        f.x = {key(int(a), int(b)): x[k] for k, (a, b) in enumerate(pairs)}
        f.nw = nw
        f.p = {e: np.zeros(nw) for e in f.x}
        f.b = {tr: np.zeros(nw) for q in f.T for tr in combinations(q, 3)}
        f.worst, f.gap, f.pushes = 0.0, 0.0, set()
        f.free = f.past = 0
        f.low = 0.1  # swaps of nearly flat double families are refused

    def block(f, Zs):
        Zs = np.array(Zs)
        G = (Zs * ETA) @ Zs.T
        assert np.linalg.det(G) < 0
        return G[None]

    def bends(f, G):
        """d(angle) at each of the ten triangles (real factor 1/sqrt|det| x area root); returns 10 x 10"""
        r = []
        for tr in TRI:
            i, j = [v for v in range(5) if v not in tr]
            g = G[0][np.ix_(tr, tr)]
            r.append(dang(G, E10, i, j)[0] * np.sqrt(abs(np.linalg.det(G[0]))) / np.sqrt(abs(np.linalg.det(g))))
        return np.array(r)

    def tent(f, v, dt):
        star = [q for q in f.T if v in q]
        link = sorted({u for q in star for u in q} - {v})
        d = len(link)
        pos = {u: k for k, u in enumerate(link)}
        t2 = f.t[v] + dt
        Z2 = np.r_[np.sinh(t2), np.cosh(t2) * f.Y[v]]
        out = [e for e in {key(a, b) for q in star for a, b in combinations([u for u in q if u != v], 2)}]
        oi = {e: 2 * d + 1 + k for k, e in enumerate(out)}
        n = 2 * d + 1 + len(out)  # old pairs, new pairs, strut, outer pairs
        S = np.zeros((n, n))
        Gs, ids = [], []
        for q in star:
            o = [u for u in q if u != v]
            Gs.append(f.block([f.Z[u] for u in o] + [f.Z[v], Z2])[0])
            r = []
            for a, b in P4:
                if b < 3:
                    r.append(oi[key(o[a], o[b])])
                elif a == 3:
                    r.append(2 * d)
                else:
                    r.append(pos[o[a]] + (0 if b == 3 else d))
            ids.append(r)
        hs = second(np.array(Gs))
        for r, h in zip(ids, hs):
            S[np.ix_(r, r)] += h
        old, new, rest = slice(0, d), slice(d, 2 * d + 1), slice(2 * d + 1, n)
        xo = np.array([f.x[key(u, v)] for u in link])
        po = np.array([f.p[key(u, v)] for u in link])
        xr = np.array([f.x[e] for e in out])
        inner = list(range(d)) + [2 * d]
        A = S[np.ix_(inner, range(d, 2 * d + 1))]
        rhs = -(np.r_[po, np.zeros((1, f.nw))] + S[inner, old] @ xo + S[inner, rest] @ xr)
        # scale columns, four pushes stay free: set by least change
        u, s, w = np.linalg.svd(A)
        # the pushes of the moving text (four, three at the narrowest moment) cost nothing: cut at the widest gap near the end
        q = np.maximum(s, 1e-15 * s[0])
        lo = max(d - 5, 0)  # a text with only four partners: its strut alone is fixed (13159)
        k = lo + int(np.argmin(q[lo + 1 :] / q[lo:-1])) + 1
        f.gap = max(f.gap, q[k] / q[k - 1] if k < len(q) else 0)
        f.pushes.add(len(q) - k)
        y = w[:k].T @ ((u[:, :k].T @ rhs) / s[:k, None])
        f.worst = max(f.worst, np.abs(A @ y - rhs).max() / (np.abs(po).max() + np.abs(S[inner, old] @ xo).max()))
        full = np.r_[xo, y, xr]
        dp = S @ full
        for k, e in enumerate(out):
            f.p[e] = f.p[e] + dp[2 * d + 1 + k]
        for u, k in pos.items():
            f.x[key(u, v)], f.p[key(u, v)] = y[k], dp[d + k]
        # bends of the front (triangles around v are new, triangles of the link get more)
        nb = {}
        for q, g, r in zip(star, Gs, ids):
            o = [u for u in q if u != v]
            B = f.bends(g[None]) @ full[r]
            for tr, val in zip(TRI, B):
                if 3 in tr:
                    continue
                names = key(*[o[a] if a < 3 else v for a in tr])
                nb[names] = nb.get(names, 0) + val
        for tr, val in nb.items():
            f.b[tr] = val if v in tr else f.b[tr] + val
        f.Z[v], f.t[v] = Z2, t2

    def add(f, vs, new_pair_values):
        """one block on five texts of the front"""
        G = f.block([f.Z[u] for u in vs])
        es = [key(vs[a], vs[b]) for a, b in P4]
        for e, val in new_pair_values.items():
            f.x[e], f.p[e] = val, np.zeros(f.nw)
        x = np.array([f.x[e] for e in es])
        dp = second(G)[0] @ x
        for e, q in zip(es, dp):
            f.p[e] = f.p[e] + q
        for tr, val in zip(TRI, f.bends(G) @ x):
            tr = key(*[vs[a] for a in tr])
            f.b[tr] = f.b.get(tr, 0) + val

    def birth(f, q, rng):
        c = rng.dirichlet(np.full(4, 6.0))
        y = c @ np.array([f.Y[u] for u in q])
        y /= np.linalg.norm(y)
        # the family itself bulges into the future: the newborn is placed .3 tick after the family at that very place
        z = np.linalg.solve(np.array([f.Z[u][1:] for u in q]).T, y) @ np.array([f.Z[u] for u in q])
        t = np.arctanh(z[0]) + 0.3 * f.dt
        v = len(f.Y)
        f.Y.append(y)
        f.Z.append(np.r_[np.sinh(t), np.cosh(t) * y])
        f.t.append(t)
        f.T.remove(q)
        f.T |= {key(*[u for u in q if u != w], v) for w in q}
        f.add(list(q) + [v], {key(u, v): 0.05 * rng.normal(size=f.nw) for u in q})
        return v

    def flip(f, tr, choice, rng):
        """tr: triangle with families on both sides"""
        two = [q for q in f.T if set(tr) <= set(q)]
        d, e = [next(iter(set(q) - set(tr))) for q in two]
        if key(d, e) in f.x:
            return False
        M = np.array([f.Y[u] for u in tr] + [f.Y[d]]).T
        c = np.linalg.solve(M, f.Y[e])
        # e = combination: segment d-e crosses the triangle if e + s d lies in the cone of the triangle
        if not (c[3] < 0 and (c[:3] > f.low).all()):
            return False
        vs = list(tr) + [d, e]
        G = f.block([f.Z[u] for u in vs]) if np.linalg.det((np.array([f.Z[u] for u in vs]) * ETA) @ np.array([f.Z[u] for u in vs]).T) < -1e-9 else None
        if G is None:
            return False
        # the new pair must lie in the future of the triangle it replaces
        z = np.array([f.Z[u] for u in vs])
        n = np.linalg.svd(z[:, 1:].T)[2][-1]
        n = n * np.sign(n[0])
        if not ((n[:3] > 0).all() and (n[3:] < 0).all() and -n[3:] @ z[3:, 0] > n[:3] @ z[:3, 0]):
            f.past += 1
            return False
        es = [key(vs[a], vs[b]) for a, b in P4]
        B = f.bends(G)[TRI.index((0, 1, 2))]
        z = es.index(key(d, e))
        r = sum(B[k] * f.x[q] for k, q in enumerate(es) if k != z) + f.b[key(*tr)]
        y = -r / B[z]
        if choice == "random":
            y = y + f.kick * rng.normal(size=f.nw)
        for q in two:
            f.T.remove(q)
        f.T |= {key(*[u for u in tr if u != w], d, e) for w in tr}
        f.add(vs, {key(d, e): y})
        f.free += 1
        return True


def waves(f, n0, modes, l0, E0):
    """old pairs only, common time: dl/l modulo pushes of all old texts, compared with the starting waves"""
    Z = np.array(f.Z[:n0])
    a, b = E0.T
    g = (Z[a] * ETA * Z[b]).sum(1)
    l = np.arccos(g)
    r = np.array([f.x[key(int(p), int(q))] for p, q in E0]) / (-np.sin(l) * l)[:, None]
    D = np.zeros((len(E0), 4 * n0))
    for z in range(n0):
        B = np.linalg.svd((Z[z] * ETA)[None])[2][1:]
        for e in np.where((E0 == z).any(1))[0]:
            o = E0[e].sum() - z
            D[e, 4 * z : 4 * z + 4] = (B * ETA) @ Z[o]
    D /= (-np.sin(l) * l)[:, None]
    u, s, _ = np.linalg.svd(D, full_matrices=False)
    u = u[:, s > 1e-9 * s[0]]
    c = lambda q: q - u @ (u.T @ q)
    r, m = c(r), c(modes)
    coef = np.linalg.lstsq(m, r, rcond=None)[0]
    return coef, np.linalg.norm(r - m @ coef) / np.linalg.norm(r), r


if __name__ == "__main__":
    N, seed, dt, rounds, births, flips, choice = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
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
    e, v = np.linalg.eigh(-(H - A.T @ W @ A))
    v = v[:, e > 1e-8][:, :10]
    v = v - P @ (W @ (A @ v))  # own curvature zero: allowed at rest
    dl = v / l[:, None]
    dl /= np.sqrt((dl**2).mean(0))
    f = Front(Y, T, 0.0, -np.sin(l)[:, None] * dl * l[:, None], w.E, 10)
    f.kick, f.dt = 0.05, dt
    rng = np.random.default_rng(seed)
    ode = solve_ivp(lambda t, y: [y[1], -3 * np.tanh(t) * y[1] - 8 / np.cosh(t) ** 2 * y[0]], (0, dt * rounds + 0.1), [1, 0], rtol=1e-10, atol=1e-12, dense_output=True)
    assert ode.success
    rows, made = [], 0
    for r in range(rounds):
        for v in rng.permutation(len(f.Y)):
            f.tent(int(v), (r + 1) * dt - f.t[v])
        c, left, raw = waves(f, N, dl, l, w.E) if all((key(int(a), int(b)) in f.x) for a, b in w.E) else (np.zeros((10, 10)), 1, 0)
        d = np.diag(c)
        rows.append([(r + 1) * dt, float(d.mean()), float(d.std()), float(np.abs(c - np.diag(d)).max()), float(left), float(ode.sol((r + 1) * dt)[0]), len(f.Y), len(f.x), len(f.x) - 4 * len(f.Y) + 10, float(f.worst)])
        if made < births:
            todo = births // max(1, rounds // 2) + 1
            for _ in range(min(todo, births - made)):
                q = sorted(f.T)[rng.integers(len(f.T))]
                n = f.birth(q, rng)
                made += 1
                k = 0
                for tr in combinations(q, 3):
                    if k < flips and f.flip(tr, choice, rng):
                        k += 1
    np.savez(f"_tents_{N}_{seed}_{births}_{flips}_{choice}.npz", raw=raw)
    print(sys.argv[1:], "free choices", f.free, "refused (past)", f.past, "pushes", sorted(f.pushes), "gap", f.gap)
    for q in rows[:: max(1, rounds // 6)] + [rows[-1]]:
        print([round(z, 4) if abs(z) > 1e-4 or z == 0 else float("%.1e" % z) for z in q])
    json.dump(dict(args=sys.argv[1:], free=f.free, pushes=sorted(f.pushes), gap=float(f.gap), rows=rows), open(f"../data/toe_pass13152_tents_{N}_{seed}_{dt}_{rounds}_{births}_{flips}_{choice}.json", "w"), indent=1)
