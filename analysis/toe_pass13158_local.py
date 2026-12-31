"""Pass 13158c,d: (c) a whole growing world in which EVERY newborn asks only its neighbours;  (d) state repaired after every single move, so that rounding cannot grow.
Local advice: texts within R of the newborn are known; the others are drawn anew at random, the quiet state of that imagined world gives a table of advice for pairs (spreads and speeds);
only the part that lives on pairs inside the ball and pushes no text is used.  Also the kicks on old pairs are cut to the ball: outside the ball nothing at all is touched.
Repair (tidy): the columns Z = (x, p) must obey Z^+ J Z = 1, Z^T J Z = 0;  Z -> Z (1 - e/2) + Z* k/2 , with e, k the errors.  Real mixtures of columns keep all rules of the front.
usage: local.py world SEED R|all TICK ROUNDS BIRTHS        local.py small N0 SEED TMAX SECONDS   (environment as in 13157 small)"""
import copy
import json
import os
import sys

import numpy as np
import toe_pass13155_whole as W
import toe_pass13157_calm as C
import toe_pass13158_exact as EX
import toe_pass13157_near as NE
import toe_pass13156_grow as O
from toe_pass13158_rules import Put, top

CHOOSE = os.environ.get("CHOOSE", "calm")  # calm: the birth that disturbs least; slow: the one whose fastest wave is slowest
TRIES = int(os.environ.get("TRIES", 5))
ORDER = os.environ.get("ORDER", "late")  # late: most overdue family first; ages: most even ages first
THICK = float(os.environ.get("THICK", 0.02))
PASS = 13158
STEPS = int(os.environ.get("STEPS", 40))
os.environ["STEPS"] = str(STEPS)
if int(os.environ.get("EXACT", 1)):
    EX.switch()


class Local(C.Calm):
    R, repairs, on, follow, told, geo = None, None, True, (), (), ()
    block = EX.block
    squeeze, centre = False, "newborn"  # both used only by pass 13159

    def tidy(f):
        if not f.on or not f.nw or f.base is None:
            return
        g = np.sqrt(np.r_[f.base, np.full(f.nw - len(f.base), 2 * f.width * f.unit)])
        ks = list(f.x)
        m = np.array([q for a in f.mem for q in a]).reshape(-1, 2, f.nw)
        r = getattr(f, "ref", np.zeros((0, f.nw)))
        h = len(r) // 2
        x = np.concatenate([np.array([f.x[k] for k in ks]), m[:, 0], r[:h].reshape(h, f.nw)]) / g
        p = np.concatenate([np.array([f.p[k] for k in ks]), m[:, 1], r[h:].reshape(h, f.nw)]) / g
        for it in range(2):
            N = -f.sign * 1j * (x.conj().T @ p - p.conj().T @ x) - np.eye(f.nw)
            K = -f.sign * 1j * (x.T @ p - p.T @ x)
            if it == 0:
                f.repairs.append(float(max(abs(N).max(), abs(K).max())))
            a, b = np.eye(f.nw) - (N + N.conj().T) / 4, (K - K.T) / 4
            x, p = x @ a + x.conj() @ b, p @ a + p.conj() @ b
        x, p = x * g, p * g
        n = len(ks)
        for z, k in enumerate(ks):
            f.x[k], f.p[k] = x[z], p[z]
        f.mem = [(x[n + z], p[n + z]) for z in range(len(f.mem))]
        if h:
            f.ref = np.concatenate([x[n + len(f.mem) :], p[n + len(f.mem) :]])

    def begin(f, tr, rng):
        ok = super().begin(tr, rng)
        if ok:
            f.tidy()
        return ok

    def frame(f, Y, T, t):
        """as in 13157, but the table Q0 that belongs to the front comes from a layer of .02: in a layer of .001 the big numbers cancel and six digits are lost"""
        F = super().frame(Y, T, t)
        Q = O.faces(Y, T, t, THICK)[0]
        F["Q0"] = (Q + Q.T) / 2
        return F

    def end(f, e):
        """as calm.end; the two mixtures (u, k) are found on the quiet twin and only followed here"""
        keep = f.columns

        def hold(B):
            every = list(f.x)
            at = every.index(C.key(*e))
            X = np.array([f.x[q] for q in every])
            pe = f.p[C.key(*e)]
            if f.follow:
                e0, u, k = f.follow.pop(0)
                assert e0 == C.key(*e)
                u, k = np.array([u[q] for q in every]), np.array([k[q] for q in every])
            else:
                i = f.inv()
                Cx = f.cov(X, X, i)
                if f.R is None:
                    ins = np.arange(len(every))
                else:  # an ending, too, looks only at pairs inside the ball around the newborn
                    Y = np.array(f.Y)
                    o = Y[-1] if f.centre == "newborn" else Y[list(e)].sum(0) / np.linalg.norm(Y[list(e)].sum(0))
                    d = np.arccos(np.clip(Y @ o, -1, 1))
                    ins = np.array([z for z, (a, b) in enumerate(every) if d[a] < f.R and d[b] < f.R])
                Cx, X1, at1 = Cx[np.ix_(ins, ins)], X[ins], list(ins).index(at)
                u1, N = f.flat([every[z] for z in ins], at1, Cx)
                u, k = np.zeros(len(every)), np.zeros(len(every))
                o = N @ np.linalg.svd(N[at1][None])[2][1:].T
                k1 = o @ np.linalg.lstsq(o.T @ Cx @ o, o.T @ f.cov(X1, pe[None], i)[:, 0], rcond=1e-10)[0]
                u[ins], k[ins] = u1, k1
                f.told.append((C.key(*e), dict(zip(every, u)), dict(zip(every, k))))
            xm = u @ X
            f.new_memory = (xm, pe - k @ X)
            for c, z, y in zip(every, u, k):
                if c != C.key(*e):
                    f.p[c] = f.p[c] - z * pe - y * xm

        f.columns = hold
        try:
            ok = super(O.World, f).end(e)
        finally:
            f.columns = keep
            f.__dict__.pop("columns", None)
        if ok:
            f.mem = list(f.mem) + [f.new_memory]
            r = np.array(f.new_memory)
            f.nus.append(float(2 * np.sqrt(np.linalg.det(f.cov(r, r)))))
            f.tidy()
        return ok

    def twin(f, Fo):
        """the same front in its quiet state"""
        g = copy.deepcopy(f)
        w, k = Fo["w"], Fo["k"]
        A, B = Fo["V"].imag * f.sign, Fo["V"].real
        h = np.linalg.cholesky(np.linalg.inv((A + A.T) / 2)) / np.sqrt(2)  # spreads 1/2A
        xi = h.astype(complex)
        x = Fo["real"] @ xi
        g.nw, g.mem, g.ref, g.base = k, [], np.zeros((0, 0)), np.ones(k)
        g.b = {q: np.zeros(k) for q in g.b}
        g.put(Fo, xi, (B + 1j * f.sign * A) @ xi, x)
        g.mode, g.quieten, g.follow, g.told, g.repairs = "fresh", False, [], [], []
        return g

    def grow(f, q, c):
        """one birth: first the twin, then the world itself with exactly the same numbers"""
        old = (np.array(f.Y), np.array(sorted(f.T)), np.array(f.t))
        Fo = f.frame(*old) if f.nw else None
        put = Put(c)
        g = f.twin(Fo) if Fo is not None and Fo["k"] else None
        if g is not None:
            for h in (f, g):  # speeds counted from what the front itself asks for
                x = np.array([h.x[c] for c in Fo["names"]])
                for c, z in zip(Fo["names"], Fo["Q0"] @ x):
                    h.p[c] = h.p[c] + z
            EX.quiet_moves[0] = True
            g.birth(q, put)
            ok = g.finish(None)
            f.follow = list(g.told)
        f.birth(q, put)
        f.quieten = g is None
        ok = f.finish(None)
        f.quieten = True
        EX.quiet_moves[0] = False
        if g is not None:
            if f.slots:
                f.step(Fo, g)
            else:  # nothing new began: only the list changed
                f.step(Fo, g)
        return ok

    def comb(f):
        """take the pushes of the texts out of all lengths; nothing real changes"""
        if f.nw:
            F = f.frame(np.array(f.Y), np.array(sorted(f.T)), np.array(f.t))
            if F["k"]:
                x = np.array([f.x[q] for q in F["names"]])
                xi, eta = f.waves(F)
                f.pushed.append(float(abs(x).max() / abs(F["real"] @ xi).max()))
                f.put(F, xi, eta, F["real"] @ xi)

    def quiet_table(f, F):
        return F["n"].T @ F["V"] @ F["n"]

    def step(f, Fo, g):
        """linear canonical step: all numbers from the twin, the lists, and the advice; none from the state of the world"""
        f.tidy()
        F = f.frame(np.array(f.Y), np.array(sorted(f.T)), np.array(f.t))
        n, names, real = F["n"], F["names"], F["real"]
        f.bad += F["bad"] > 0
        at = {q: z for z, q in enumerate(names)}
        new = [at[s[0]] for s in f.slots if s[0] in at]
        q = np.linalg.qr(n[:, new])[0]
        qo = np.linalg.svd(q, full_matrices=True)[0][:, len(new) :]
        # what the raw moves did, read from the twin
        i = g.inv()
        clean = lambda h: (n @ np.array([h.x[c] for c in names]), real.T @ np.array([h.p[c] for c in names]))
        xi, eta = clean(g)
        a, b, al, beta = q.T @ xi, qo.T @ xi, q.T @ eta, qo.T @ eta
        Cb = g.cov(b, b, i)
        l0 = np.linalg.solve(Cb, g.cov(b, a, i)).T
        y, beta = a - l0 @ b, beta + l0.T @ al
        B1 = np.linalg.solve(Cb, g.cov(b, al, i)).T
        pi, beta = al - B1 @ b, beta - B1.T @ y
        Cy = g.cov(y, y, i)
        B0 = np.linalg.solve(Cy, g.cov(y, pi, i))
        B0 = (B0 + B0.T) / 2
        pi = pi - B0 @ y
        e, v = np.linalg.eigh(Cy)
        r, ri = v @ np.diag(e**0.5) @ v.T, v @ np.diag(e**-0.5) @ v.T
        e, v = np.linalg.eigh(r @ g.cov(pi, pi, i) @ r)
        nu = np.sqrt(e)
        Ty, Tp = (np.sqrt(nu)[:, None] * v.T) @ ri, (v.T / np.sqrt(nu)[:, None]) @ r
        Bo = np.linalg.solve(Cb, g.cov(b, beta, i)).T
        Bo = (Bo + Bo.T) / 2
        # geometric part of the kick: old quiet speeds (true, before) against what the moves made of them
        here = [z for z, q1 in enumerate(Fo["names"]) if q1 in at]
        To = np.zeros((len(names), Fo["k"]))
        To[[at[Fo["names"][z]] for z in here]] = Fo["n"][:, here].T
        gone = [z for z in range(len(Fo["names"])) if Fo["names"][z] not in at]
        full = f.quiet_table(F)
        if f.R is None:
            V = F["V"]
            W = qo.T @ V.real @ qo - Bo
        else:
            Y, t = np.array(f.Y), np.array(f.t)
            v0 = len(Y) - 1
            d = np.arccos(np.clip(Y @ Y[v0], -1, 1))
            for tries in range(20):
                f.asked += 1
                Z = NE.guess(Y, v0, f.R, 1000 * f.asked + v0)
                tz = np.where(d < f.R, t, np.median(t))
                Tn, Tb = NE.hull(Z), NE.hull(Z[:-1])
                G, Gb = f.frame(Z, Tn, tz), f.frame(Z[:-1], Tb, tz[:-1])
                pair, before = {q1: z for z, q1 in enumerate(G["names"])}, {q1: z for z, q1 in enumerate(Gb["names"])}
                if all(names[z] in pair for z in new) and all(Fo["names"][z] in before for z in gone):
                    break
            else:
                raise RuntimeError("no imagined world has these partners")
            inside = [z for z, (a1, b1) in enumerate(names) if d[a1] < f.R and d[b1] < f.R and (a1, b1) in pair]
            U, s, _ = np.linalg.svd(F["G"][inside], full_matrices=True)
            K = U[:, int((s > 1e-9 * s[0]).sum()) :]
            P = K.T @ real[inside]
            nn = G["n"][:, [pair[names[z]] for z in inside]]
            V = P.T @ (K.T @ (nn.T @ G["V"] @ nn) @ K) @ P
            # change of the quiet speeds of old pairs, imagined after minus imagined before, on moves in which the newborn's own directions stay still
            f.known.append([int((d < f.R).sum()), len(inside), len(f.x)])
            W, Sq = f.old_kick(F, Fo, G, Gb, q, qo, inside, K, P, V, Bo, pair, before, at)
        A, B = V.imag * f.sign, V.real
        Aaa, Baa, Bab = q.T @ A @ q, q.T @ B @ q, q.T @ B @ qo
        l = -np.linalg.solve(Aaa, q.T @ A @ qo)
        e, v = np.linalg.eigh((Aaa + Aaa.T) / 2)
        s, si = v @ np.diag(e**-0.5) @ v.T, v @ np.diag(e**0.5) @ v.T
        S = np.eye(len(Cb))
        if f.squeeze:  # pass 13159: the old lengths too are squeezed to the spreads which the new list wants; fixed by list and twin alone
            after = qo.T @ A @ qo - (qo.T @ A @ q) @ np.linalg.solve(Aaa, q.T @ A @ qo)
            now = np.linalg.inv(2 * Cb)
            goal = after if f.R is None else now + after - Sq
            goal, part = (goal + goal.T) / 2, 0
            for part in range(12 if f.R is not None else 0):  # local advice only: keep it positive
                if np.linalg.eigvalsh(goal)[0] > 0.05 * np.linalg.eigvalsh(now)[0]:
                    break
                goal = (goal + now) / 2
            h = np.linalg.cholesky(goal)
            z, U = np.linalg.eigh(2 * h.T @ Cb @ h)
            S = np.linalg.solve(h.T, (U * z**-0.5) @ U.T @ h.T)
            Si = np.linalg.inv(S)
            W = W + Bo - Si.T @ Bo @ Si
            f.squeezed.append([float(z.min(initial=1.0)), float(z.max(initial=1.0)), float(np.linalg.norm(S - np.eye(len(S)))), part])
            f.S = (S, qo, names, real)
        # now the world itself
        xi, eta = clean(f)
        a0, b, al, beta = q.T @ xi, qo.T @ xi, q.T @ eta, qo.T @ eta
        y, beta = a0 - l0 @ b, beta + l0.T @ al
        pi, beta = al - B1 @ b, beta - B1.T @ y
        pi = pi - B0 @ y
        y, pi = Ty @ y, Tp @ pi
        if f.squeeze:
            b, beta = S @ b, np.linalg.solve(S.T, beta)
        a = l @ b + s @ y
        alpha = si @ pi + Baa @ a + Bab @ b
        beta = beta - l.T @ si @ pi + Bab.T @ a + W @ b
        xi2, eta2 = q @ a + qo @ b, q @ alpha + qo @ beta
        f.put(F, xi2, eta2, real @ xi2)  # pushes of the texts (mere names of places) are left out: they had piled up to numbers of a billion and more
        f.tidy()
        f.last = f.loudness(F)

    def old_kick(f, F, Fo, G, Gb, q, qo, inside, K, P, V, Bo, pair, before, at):
        """kick on old waves = true geometric part + small quiet part from the imagined world.
        Quiet part: [imagined quiet speeds after] - [imagined speeds before, carried through the same geometry].  The geometry is the difference X = Bo - (quiet speeds before) and is known exactly."""
        names = F["names"]
        old = [z for z in range(len(names)) if names[z] in {q1: 0 for q1 in Fo["names"]}]
        where = {q1: z for z, q1 in enumerate(Fo["names"])}
        gone = [z for z in range(len(where)) if Fo["names"][z] not in at]
        # quiet speeds before, on lengths that are still there; ended pairs follow the others (their mean in the quiet state)
        def table(Fr, idx):
            g = Fr["n"].T @ Fr["V"] @ Fr["n"]
            return g

        def reduced(g, keep, lost):
            if not lost:
                return g[np.ix_(keep, keep)]
            A, B = g.imag * f.sign, g.real
            m = -np.linalg.solve(A[np.ix_(lost, lost)], A[np.ix_(lost, keep)])
            B2 = B[np.ix_(keep, keep)] + B[np.ix_(keep, lost)] @ m + m.T @ B[np.ix_(lost, keep)] + m.T @ B[np.ix_(lost, lost)] @ m
            return B2 + 1j * f.sign * (A[np.ix_(keep, keep)] + A[np.ix_(keep, lost)] @ m)

        gt = reduced(table(Fo, 0), [where[names[z]] for z in old], gone).real
        Xo = F["real"][old] @ qo
        geo = Bo - Xo.T @ gt @ Xo
        f.geo.append([float(np.linalg.norm(geo)), float(np.linalg.norm(Xo.T @ gt @ Xo))])
        ins = [z for z in inside if names[z] in before]
        gb = reduced(table(Gb, 0), [before[names[z]] for z in ins], [before[Fo["names"][z]] for z in gone])
        M = np.zeros((len(inside), len(inside)), complex)
        pos = [inside.index(z) for z in ins]
        M[np.ix_(pos, pos)] = gb
        S = P.T @ (K.T @ M @ K) @ P
        return qo.T @ (V.real - S.real) @ qo - geo, qo.T @ (S.imag * f.sign) @ qo

    def settle(f):
        """first wave of the world only: no twin yet"""
        f.tidy()
        super().settle()
        f.tidy()


def make(seed, dt, N0, R):
    W.Whole = Local
    keep = C.Calm
    C.Calm = Local
    try:
        f = C.make(seed, dt, "calm", N0)
    finally:
        C.Calm = keep
    f.R, f.repairs, f.asked, f.known, f.mended = R, [], 0, [], []
    f.follow, f.told, f.geo, f.pushed, f.squeezed, f.last = [], [], [], [], [], (1.0, 1.0, 1.0)
    f.base = np.diag(f.norm() * -f.sign).real.copy() if f.nw else np.zeros(0)
    return f


def world(seed, R, dt, rounds, births, tail=6):
    f = make(seed, dt, 0, R)
    f.mend = lambda F: None
    rng = np.random.default_rng(seed)
    rows, made, stuck, jumps = [], 0, 0, []
    for r in range(rounds):
        t = (r + 1) * dt
        for u in rng.permutation(len(f.Y)):
            f.tent(int(u), t - f.t[u])
        f.tidy()
        level = np.ptp(f.t) < 1e-9
        if level and (r % max(1, rounds // 8) == 0 or r == rounds - 1):
            w, p = f.read()
            rows.append(dict(t=t, texts=len(f.Y), waves=len(w), pitch=w.tolist(), power=p.tolist()))
            print("t %.2f texts %d ten %.3f next24 %.3f middle %.3f loudest %.2f top %.1f" % (t, len(f.Y), p[:10].mean(), p[10:34].mean(), np.median(p), p.max(), w[-1]), flush=True)
        if level and made < births and r < rounds - tail:
            q = sorted(f.T)[rng.integers(len(f.T))]
            stuck += not f.grow(q, rng.dirichlet(np.full(4, 6.0)))
            made += 1
            jumps.append(f.last)
    out = dict(seed=seed, R=R, tick=dt, births=made, ended=f.ended, inherited=f.inherited, unfinished=int(stuck), known=f.known, geometric_kick=f.geo, after_births=jumps, largest_repair=max(f.repairs), squeezed=f.squeezed, nu_memories=f.nus, rows=rows)
    print({k: v for k, v in out.items() if k not in ("rows", "after_births")}, "after births", np.round(jumps, 2).tolist())
    json.dump(out, open(f"../data/toe_pass{PASS}_world_{seed}_{R}_{dt}_{rounds}_{births}.json", "w"), indent=1)


if __name__ == "__main__" and sys.argv[1] == "world":
    a = sys.argv
    world(int(a[2]), None if a[3] == "all" else float(a[3]), float(a[4]), int(a[5]), int(a[6]))


def small(N0, seed, tmax, limit, lag=0.1, pick=8, hold=0.7, big=0.02):
    """as 13157 small: a family that bulges into the future by more than lag gets a newborn, also where the front is uneven; tick follows the fastest wave"""
    import time

    f = make(seed, 0.005, N0, None)
    if N0 == 5:
        f.unit = 40.0
    rng = np.random.default_rng(seed)
    t, fast, rows, births, refused, start, why = 0.0, top(f)[0], [], 0, 0, time.time(), "time over"
    while t < tmax:
        if time.time() - start > limit:
            break
        dt = min(big, hold / max(fast, 1e-9))
        f.dt = dt
        t += dt
        if not f.squeeze:
            for u in rng.permutation(len(f.Y)):
                f.tent(int(u), t - f.t[u])
                f.tidy()
        else:  # pass 13159: a tick that spoils the rules is taken back and done again in smaller steps, in another order
            safe, start_t = copy.deepcopy(f), t - dt
            for parts in (1, 3, 7, 15):
                n = len(f.repairs)
                try:
                    for z in range(parts):
                        f.dt = dt / parts
                        for u in rng.permutation(len(f.Y)):
                            f.tent(int(u), start_t + dt * (z + 1) / parts - f.t[u])
                            f.tidy()
                    good = all(v < 1e-7 for v in f.repairs[n:])
                except (ValueError, np.linalg.LinAlgError):
                    good = False
                if good:
                    break
                f, safe = safe, copy.deepcopy(safe)
                f.again = getattr(f, "again", 0) + 1
                safe.again = f.again
            else:
                why = "no good tick"
                break
        f.comb()
        for _ in range(3):
            late = {}
            for q in f.T:
                s = sum(f.Z[u] for u in q)
                late[q] = np.arctanh(min(0.999999, s[0] / np.linalg.norm(s[1:]))) - max(f.t[u] for u in q)
            flat = [q for q in sorted(late, key=late.get, reverse=True) if late[q] > lag]
            if not flat:
                break
            if ORDER == "ages":  # families of like age first (13164)
                flat.sort(key=lambda q: np.ptp([f.t[u] for u in q]))
            best = None
            for k in range(TRIES * pick):
                if k >= pick and best is not None:
                    break
                how = flat[(k // 4) % len(flat) if TRIES > 1 else min(k // 4, len(flat) - 1)], np.full(4, 0.25) if k % 4 == 0 else rng.dirichlet(np.full(4, 12.0))
                g = copy.deepcopy(f)
                w, bad = 0.0, 1
                try:
                    if g.grow(*how):
                        w, bad = top(g)
                        loud = w if CHOOSE == "slow" else g.last[1] if g.nw else 1.0
                except (AssertionError, np.linalg.LinAlgError):
                    pass
                EX.quiet_moves[0] = False
                if bad:
                    refused += 1
                elif best is None or loud < best[0]:  # the birth that disturbs the world least
                    best = (loud, g, w)
            if best is None:
                break
            f, fast = best[1], best[2]
            births += 1
        if f.repairs and max(f.repairs) > 1e-3:
            why = "single repair above .001"
            break
        if f.nw and t - (rows[-1]["t"] if rows else 0) > 0.0199:
            F = f.frame(np.array(f.Y), np.array(sorted(f.T)), np.array(f.t))
            if F["k"]:
                xi = f.waves(F)[0]
                r = np.diag(f.cov(xi, xi)) * 2 / np.diag(np.linalg.inv(F["V"].imag * f.sign))
                m = f.loudness(F)
                rows.append(dict(t=t, texts=len(f.Y), waves=F["k"], top=float(F["w"][-1]), ten=float(r[:10].mean()), middle=float(np.median(r)), loudest=float(r.max()), mean_all=m[0], bulge=float(max(late.values())), repair=max(f.repairs, default=0), rules=float(abs(F["G"].T @ (np.array([f.p[q] for q in F["names"]]) + F["Q0"] @ np.array([f.x[q] for q in F["names"]]))).max() / abs(np.array(list(f.p.values()))).max()), waiting=len(f.mem), begun=f.free, ended=f.ended, births=births))
                print({a: (float("%.3g" % b) if isinstance(b, float) else b) for a, b in rows[-1].items()}, flush=True)
                if m[0] > 1e3 or m[2] < 0:
                    why = "loud"
                    break
    print("N0", N0, "seed", seed, "reached", round(t, 3), "texts", len(f.Y), "births", births, "refused", refused, "ended", f.ended, "inherited", f.inherited, why, "largest repair %.0e" % max(f.repairs, default=0), "seconds", round(time.time() - start))
    json.dump(dict(N0=N0, seed=seed, lag=lag, reached=t, texts=len(f.Y), births=births, refused=refused, ended=f.ended, inherited=f.inherited, why=why, largest_repair=max(f.repairs, default=0), largest_push=max(f.pushed, default=0), ticks_again=getattr(f, "again", 0), lifted=getattr(f, "lifted", 0), lift_error=getattr(f, "lift_error", 0.0), sum_of_repairs=float(sum(f.repairs)), rows=rows), open(f"../data/toe_pass{PASS}_small_{N0}_{seed}_{lag:g}{"_slow" if CHOOSE == "slow" else ""}.json", "w"), indent=1)


if __name__ == "__main__" and sys.argv[1] == "small":
    a = sys.argv
    small(int(a[2]), int(a[3]), float(a[4]), float(a[5]), float(os.environ.get("LAG", 0.1)))
