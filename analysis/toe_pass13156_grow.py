"""Pass 13156b-d: worlds grown from few texts, births deaf to all smooth waves, endings that hand on their message.
1. Why small worlds broke (13155): a family of a small world is a big flat piece and bulges far into the future.  The newborn sits on it, later than its partners, and the old code then moved it BACK.  Now it waits.
2. 'smooth': the wandering part u of a new pair (u.push = 0, u_e = 1) is as short as possible and pays a price for every overlap with smooth patterns:
   the ten exact longest waves times 1, times the place (4), times products of two places (10).
3. 'heir': an ending no longer fixes an answer.  The push p_e that is left over is given to the neighbours (p += r p_e, r smooth-deaf, so all rules of the front hold), and the pair
   (x_e - r.x, p_e) is a complete wave that takes part in nothing: a memory.  The next new pair takes it over as its own wandering part (squeezed to the quiet width).  Nothing is thrown away.
   With no memory waiting, a new pair starts quiet as in 'smooth'.
4. 'best': all partner changes are made first with the new lengths left free; then the directions that are still free get exactly the row that the quiet state of the finished world has for them, spread AND speed,
   with the true time of the newborn (it is a little ahead).  V = V_:s V_ss^-1 V_s: with V = quiet state - state so far, s = free directions (an ending in the same step moves them away from the new pairs).  A guard softens the match where a spread would become negative.
usage: grow.py SEED TICK ROUNDS BIRTHS own|deaf10|smooth|heir N0      N0 = 0: tidy 120 texts with BIRTHS; else LAG = 0: N0 cosh^3 t texts; LAG > 0: births when a family gets too flat.  Births only where all texts around are level      add 'spy' for witnesses"""
import json
import os
import sys

import numpy as np
import toe_pass13155_whole as W
from scipy.integrate import solve_ivp
from toe_pass13151_curved import ETA
from toe_pass13151_rule import sphere
from toe_pass13152_tents import key
from toe_pass13155_lost import bits

TAIL = int(os.environ.get('TAIL', 6))
LAG = float(os.environ.get("LAG", 0.1))
PRICE = float(os.environ.get("PRICE", 1e3))
Base = W.Whole


def faces(Y, T, t, tick):
    """one thin layer above a front whose texts have their own times t: Q00, Q01 of its action"""
    from itertools import combinations

    from toe_pass13151_curved import P4, second

    N = len(Y)
    E = np.unique(np.concatenate([T[:, list(p)] for p in combinations(range(4), 2)]), axis=0)
    m, num = len(E), {tuple(e): k for k, e in enumerate(E.tolist())}
    Z = np.concatenate([np.c_[np.sinh(q), np.cosh(q)[:, None] * Y] for q in (t, t + tick)])
    VV, ids = [], []
    for q in T.tolist():
        for c in range(4):
            v = [(q[i], 0) for i in range(c + 1)] + [(q[i], 1) for i in range(c, 4)]
            VV.append([a + N * b for a, b in v])
            r = []
            for a, b in P4:
                (i, x), (j, y) = v[a], v[b]
                r.append(2 * m + i if i == j else num[i, j] + (0 if (x, y) == (0, 0) else m if x == 1 else 2 * m + N))
            ids.append(r)
    VV, ids = np.array(VV), np.array(ids)
    h = second(np.einsum("bic,c,bjc->bij", Z[VV], ETA, Z[VV]))
    H = np.zeros((3 * m + N,) * 2)
    np.add.at(H, (ids[:, :, None].repeat(10, 2), ids[:, None].repeat(10, 1)), h)
    s = slice(2 * m, None)
    I = (H[s, s] + H[s, s].T) / 2
    Q = H[:m, : 2 * m] - H[:m, s] @ np.linalg.pinv(I, rcond=1e-11, hermitian=True) @ H[s, : 2 * m]
    return Q[:, :m], Q[:, m:]


def tracks(w, ts):
    """quiet solution s(t) of every wave at the times ts (sorted unique)"""
    n = len(w)
    q = solve_ivp(lambda u, y: np.r_[y[n:], -3 * np.tanh(u) * y[n:] - w**2 / np.cosh(u) ** 2 * y[:n]], (0, max(ts) + 1e-9), np.r_[np.ones(n) + 0j, -1j * w], rtol=1e-9, atol=1e-11, t_eval=ts)
    assert q.success
    return q.y[:n].T


class World(Base):
    mem, ref, F = (), np.zeros((0, 0)), None

    def tent(f, v, dt):
        if dt < 0.2 * f.dt:
            return None  # ahead of the others (or as good as there): wait
        if not f.nw:
            t2 = f.t[v] + dt
            f.Z[v], f.t[v] = np.r_[np.sinh(t2), np.cosh(t2) * f.Y[v]], t2
            return None
        return super(Base, f).tent(v, dt)

    def columns(f, B):
        if f.mode == "best":  # which mixtures of columns are still free (new, no spread chosen yet)?  An ending fixes one mixture, not one pair
            F = f.F if f.F is not None else np.zeros((f.nw, 0), complex)
            if B.shape[1] > B.shape[0]:
                f.F = np.block([[F, np.zeros((len(F), 1))], [np.zeros((1, F.shape[1])), np.ones((1, 1))]])
            else:
                if F.shape[1]:
                    out = F - B @ (B.conj().T @ F)
                    _, q, v = np.linalg.svd(out, full_matrices=True)
                    q = np.r_[q, np.zeros(F.shape[1] - len(q))]
                    keep = q < 1e-9 * max(1, q[0])
                    F = F @ v.conj().T[:, keep]
                f.F = B.conj().T @ F
        super().columns(B)
        f.mem = [(a @ B, b @ B) for a, b in f.mem]
        if len(f.ref):
            f.ref = f.ref @ B

    def norm(f):
        n = super().norm()
        r = [(a[None], b[None]) for a, b in f.mem]
        if len(f.ref):
            k = len(f.ref) // 2
            r.append((f.ref[:k], f.ref[k:]))
        for x, p in r:
            n = n + 1j * (x.conj().T @ p - p.conj().T @ x)
        return n

    def inv(f):
        n = f.norm() * -f.sign
        return np.linalg.inv((n + n.conj().T) / 2)

    def deafest(f, every, at):
        """u with u[at] = 1, u.push = 0, least |u|^2 + PRICE x (overlap with smooth patterns)^2"""
        D = f.push_table(every)
        Y = np.array(f.Y)
        L = W.longest(Y, every)
        if f.mode != "deaf10":
            a, b = np.array(every).T
            m = (Y[a] + Y[b]) / np.linalg.norm(Y[a] + Y[b], axis=1)[:, None]
            L = np.concatenate([L] + [L * m[:, [i]] for i in range(4)] + [L * (m[:, i] * m[:, j])[:, None] for i in range(4) for j in range(i, 4)], 1)
        L = L / np.linalg.norm(L, axis=0)
        U, s, _ = np.linalg.svd(D, full_matrices=True)
        k = int((s > 1e-9 * s[0]).sum())
        N = U[:, k:]  # everything that no push can touch
        Q = np.eye(N.shape[1]) + PRICE * (N.T @ L) @ (L.T @ N)
        a = np.linalg.solve(Q, N[at])
        u = N @ (a / (N[at] @ a))
        u[at] = 1.0
        return u

    def begin(f, tr, rng):
        if f.mode == "own":
            return super(Base, f).begin(tr, rng)
        two = [q for q in f.T if set(tr) <= set(q)]
        e = key(*(set(two[0]) ^ set(two[1])))
        if not f.flip(tr, "straight", rng):
            return False
        if f.mode == "best":
            f.columns(np.eye(f.nw, f.nw + 1))
            f.shift(tr, e, np.eye(f.nw)[-1].astype(complex))
            f.free_pairs.append(e)
            return True
        heir = f.mode == "heir" and len(f.mem) > 0
        if not heir:
            f.columns(np.eye(f.nw, f.nw + 1))
        every = list(f.x)
        u = f.deafest(every, every.index(e))
        X = np.array([f.x[q] for q in every])
        g = f.width * f.unit
        if heir:
            a, b = f.mem[0]
            s = np.sqrt(0.5 / g / (a @ f.inv() @ a.conj()).real)
            f.mem = f.mem[1:]
            new, push = s * a, b / s
            f.inherited += 1
        else:
            new = np.eye(f.nw)[-1]
            push = f.sign * 1j * g * new
        f.shift(tr, e, -(u @ X) + new)
        for c, z in zip(every, u):
            f.p[c] = f.p[c] + z * push
        return True

    def end(f, e):
        if f.mode != "heir":
            return super().end(e)
        keep = f.columns
        got = {}

        def hold(B):
            got["x"], got["p"] = f.x[key(*e)], f.p[key(*e)]
            every = list(f.x)
            at = every.index(key(*e))
            u = f.deafest(every, at)
            got["m"] = (u @ np.array([f.x[q] for q in every]), got["p"])
            for c, z in zip(every, u):
                if c != key(*e):
                    f.p[c] = f.p[c] - z * got["p"]

        f.columns = hold
        try:
            ok = super().end(e)
        finally:
            f.columns = keep
            f.__dict__.pop("columns", None)
        if ok:
            f.mem = list(f.mem) + [got["m"]]
        return ok

    def finish(f, rng):
        ok = super().finish(rng)
        if f.mode == "best" and ok and f.free_pairs:
            f.settle()
        f.free_pairs, f.F = [], None
        return ok

    def settle(f):
        Y, T, t = np.array(f.Y), np.array(sorted(f.T)), np.array(f.t)
        E, l, M, w, bad = W.spectrum(Y, T)
        a, b = E.T
        names = [key(int(i), int(j)) for i, j in E]
        g = -np.sin(l)
        tick = 1e-3

        def quiet(d):
            mean = (t[a] + t[b]) / 2 + d
            ts, back = np.unique(np.round(mean, 12), return_inverse=True)
            return (np.cosh(t[a] + d) * np.cosh(t[b] + d) * g)[:, None] * M * tracks(w, ts)[back]

        X0, X1 = quiet(0.0), quiet(tick)
        Q0, Q1 = faces(Y, T, t, tick)
        real = (np.cosh(t[a]) * np.cosh(t[b]) * g)[:, None] * M
        U, s, _ = np.linalg.svd(f.push_table(names), full_matrices=False)
        G = U[:, s > 1e-9 * s[0]]
        R = np.linalg.inv(np.c_[real, G])
        k = len(w)

        def table(X, P):
            c = R @ X
            return (real.T @ (P + Q0 @ G @ c[k:])) @ np.linalg.inv(c[:k])

        now = table(np.array([f.x[q] for q in names]), np.array([f.p[q] for q in names]))
        goal = table(X0, -(Q0 @ X0 + Q1 @ X1) * 1.0)
        goal = goal.real + 1j * goal.imag * f.scale
        safe = np.diag(w / W.width2(w, float(t.mean()))) * f.sign  # same spread, all texts at one time: always positive
        try:
            np.linalg.cholesky((goal.imag + goal.imag.T) / 2 * f.sign)
        except np.linalg.LinAlgError:
            goal = goal.real + 1j * safe
            f.safe += 1
        n = R[:k]
        D = goal - now
        D = (D + D.T) / 2
        q = n @ np.array([f.x[q] for q in names]) @ f.F
        q = np.linalg.svd(np.c_[q.real, q.imag] / np.linalg.norm(q, axis=0).max(), full_matrices=False)[0][:, : f.F.shape[1]]  # free directions, in waves
        z = range(q.shape[1])
        row = q.T @ D @ n
        # guard: stiffen the new pairs (V_ss + i t A_ss) as little as needed; best = spreads of all waves nearest to quiet, all positive
        h = np.linalg.inv(np.linalg.cholesky(goal.imag * f.sign))
        ev = lambda A: np.linalg.eigvalsh(h @ (A.imag + A.imag.T) / 2 @ h.T * f.sign)
        Ass = q.T @ (1j * goal.imag) @ q
        best, best_least = (np.inf, None, None), (-np.inf, None, None)
        for c in (0, 0.03, 0.1, 0.3, 1, 3, 10, 30, 100, 1000):
            for d in (1.0, 0.7, 0.4, 0.0):  # how far the row of the old waves is matched
                ff = q.T @ D @ q
                r2 = (d * q.T @ D + (1 - d) * ff @ q.T) @ n
                V = r2.T @ np.linalg.solve(ff + c * Ass, r2)
                V = (V + V.T) / 2
                A = now + np.linalg.multi_dot([real.T, V, real])
                lam = ev(A)
                if lam[0] > best_least[0]:
                    best_least = (lam[0], (c, d), V)
                if lam[0] > 0:
                    cost = float((lam + 1 / lam - 2).sum() + np.linalg.norm(h @ (A - goal).real @ h.T) ** 2)
                    if cost < best[0]:
                        best = (cost, (c, d), V)
        cost, how, V = best
        if V is None:
            cost, how, V = best_least
            f.illegal += 1
        f.how.append([cost, *how])
        dp = V @ np.array([f.x[q] for q in names])
        for q, v in zip(names, dp):
            f.p[q] = f.p[q] + v
        old = [i for i in range(len(names)) if i not in z]
        # is it a state?  spread table must be positive: eigenvalues of (new table) against (quiet table), 1 = quiet; all of them must be > 0
        after = table(np.array([f.x[q] for q in names]), np.array([f.p[q] for q in names]))
        f.pos.append([float(q) for q in (*ev(now)[[0, min(len(z), k - 1), -1]], *ev(after)[[0, min(1, k - 1), -1]])] + [int((ev(after) <= 0).sum())])
        f.log.append([float(np.linalg.norm(D)), float(np.linalg.norm(D - np.linalg.multi_dot([real.T, V, real]))), float(np.linalg.norm(goal))])

    def tie(f, pick, r=1.0):
        """tie waves to witnesses outside"""
        k = len(pick)
        x, p = np.array(list(f.x.values())), np.array([f.p[q] for q in f.x])
        X, Q = [np.c_[q, np.zeros((len(q), k))].astype(complex) for q in (x, p)]
        ref = np.zeros((2 * k, f.nw + k), complex)
        for a, c in enumerate(pick):
            X[:, c], Q[:, c] = np.cosh(r) * x[:, c], np.cosh(r) * p[:, c]
            X[:, f.nw + a], Q[:, f.nw + a] = np.sinh(r) * x[:, c].conj(), np.sinh(r) * p[:, c].conj()
            g = np.array([1, f.sign * 1j]) / np.sqrt(2)
            ref[[a, a + k], c], ref[[a, a + k], f.nw + a] = np.sinh(r) * g.conj(), np.cosh(r) * g
        names = list(f.x)
        f.x, f.p = {q: X[z] for z, q in enumerate(names)}, {q: Q[z] for z, q in enumerate(names)}
        f.nw += k
        f.ref = ref
        f.b = {q: np.zeros(f.nw) for q in f.b}

    def shares(f):
        k = len(f.ref) // 2
        s = (f.ref @ f.inv() @ f.ref.conj().T).real
        J = np.block([[np.zeros((k, k)), np.eye(k)], [-np.eye(k), np.zeros((k, k))]])
        one = [bits(np.sqrt(np.linalg.det(s[np.ix_([a, a + k], [a, a + k])]))) for a in range(k)]
        return one, float(sum(bits(z) for z in np.sort(abs(np.linalg.eigvals(1j * J @ s)))[::2]))


if __name__ == "__main__":
    seed, dt, rounds, births, mode, N0 = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], int(sys.argv[6])
    spy = "spy" in sys.argv
    W.Whole = World
    f = W.fresh(*((W.simplex(seed) if N0 == 5 else sphere(N0, seed)) if N0 else (None, None)), seed, dt, mode, N0 == 5)
    f.mem, f.inherited, f.free_pairs, f.log, f.scale, f.pos = [], 0, [], [], W.UNIT, []
    f.how, f.safe, f.illegal = [], 0, 0
    rng = np.random.default_rng(seed)
    if spy:
        pick = np.r_[0:8, np.linspace(12, f.nw - 1, 16).astype(int)]
        f.tie(pick)
        s0 = f.shares()
    rows, made, stuck = [], 0, 0
    for r in range(rounds):
        t = (r + 1) * dt
        for u in rng.permutation(len(f.Y)):
            f.tent(int(u), t - f.t[u])
        level = np.ptp(f.t) < 1e-9
        if level and (r % max(1, rounds // 20) == 0 or r == rounds - 1):
            w, p = f.read()
            if len(w):
                print("t %.2f texts %d waves %d ten %.3f middle %.3f loudest %.1f at pitch x tick %.2f norm %.1e" % (t, len(f.Y), len(w), p[:10].mean(), np.median(p), p.max(), w[int(np.argmax(p))] * dt, f.least), flush=True)
                rows.append(dict(t=t, texts=len(f.Y), waves=len(w), pitch=w.tolist(), power=p.tolist(), least_norm=f.least, error=float(f.worst)))
        todo = 20 if N0 else min(1, births - made)
        if (level or N0) and r < rounds - (TAIL if N0 else 1):
            for _ in range(todo):
                if N0:  # births are forced: a family that has become too flat (its middle would be later than its corners by more than LAG) gets a newborn
                    late = {q: np.arctanh(min(0.999999, sum(f.Z[u][0] for u in q) / np.linalg.norm(sum(f.Z[u][1:] for u in q)))) - max(f.t[u] for u in q) for q in f.T}
                    near = {}
                    for q in f.T:
                        for u in q:
                            near.setdefault(u, set()).update(q)
                    late = {q: v for q, v in late.items() if all(abs(f.t[a] - t) < 1e-9 for u in q for a in near[u])}
                    if not late:
                        break
                    q = max(late, key=late.get)
                    if (late[q] < LAG) if LAG > 0 else (len(f.Y) + 1 > N0 * np.cosh(t) ** 3):
                        break
                    f.birth(q, W.Still(rng))
                    stuck += not f.finish(rng)
                else:
                    stuck += not W.grow_step(f, rng, N0)
                made += 1
    for q in rows[:: max(1, len(rows) // 5)] + rows[-1:]:
        z = np.array(q["power"])
        print("%.2f texts %d waves %d ten longest %.2f +- %.2f next24 %.2f middle %.2f norm %.3f error %.0e" % (q["t"], q["texts"], q["waves"], z[:10].mean(), z[:10].std(), z[10:34].mean() if len(z) > 10 else 0, np.median(z), q["least_norm"], q["error"]))
    out = dict(args=sys.argv[1:], births=made, begun=f.free, ended=f.ended, inherited=f.inherited, waiting=len(f.mem), unfinished=int(stuck), safe=f.safe, illegal=f.illegal, rows=rows)
    if spy:
        s1 = f.shares()
        out.update(at_start=s0[1], at_end=s1[1], left=[b / a for a, b in zip(s0[0], s1[0])])
        print("witnesses", round(s0[1], 6), "->", round(s1[1], 6), "least kept", round(min(out["left"]), 6))
    print({k: v for k, v in out.items() if k not in ("rows", "left")}, "times of texts %.2f..%.2f" % (min(f.t), max(f.t)))
    out["spread_table"] = f.pos
    for q in f.pos:
        print("spread table before: least, first old, largest", np.round(q[:3], 3), "after:", np.round(q[3:6], 3), "negative", q[6])
    out["guard"] = f.how
    print("guard (cost, stiffening, matching)", np.round(f.how, 2).tolist())
    print("misfit before, after, size of quiet state", np.round(f.log[-3:], 2).tolist())
    json.dump(out, open(f"../data/toe_pass13156_grow_{N0}_{seed}_{dt}_{rounds}_{births}_{mode}{'_spy' if spy else ''}_{PRICE:g}.json", "w"), indent=1)
