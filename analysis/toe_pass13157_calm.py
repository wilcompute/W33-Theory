"""Pass 13157a: reversible quiet births, quiet heirs, births that ask only neighbours.
State of the world: waves xi (k numbers) and their pushes eta; lengths x = real xi + pushes of texts, momenta P = -Q0 x + n^T (eta + H xi).
Birth ('calm'): lengths of old pairs stay.  New pair  a = l b + s y,  its push  alpha = pi / s + W a.. ,  old pushes  beta = beta_old - l^T pi / s + W ..     (y, pi) = one free wave: vacuum, or the memory of an ended pair.
 This is a reversible (canonical) step whatever l, s, W are, so nothing can be lost.  l, s, W are read off the quiet state of the finished world.  A memory is first squeezed until it is round (same trembling in y and pi).
Ending: the same step backwards.  Memory = (u.x, p_e - k.x) with u, k chosen so that it is as little tied to the remaining lengths as possible.
Neighbours only (PATCH = R): the newborn knows the texts closer than R.  It imagines some other tidy world around them, asks THAT world, and keeps only what concerns pairs inside the ball.
usage: calm.py SEED TICK ROUNDS BIRTHS calm|fresh N0 [spy]       fresh: memories are kept but never inherited"""
import json
import os
import sys

import numpy as np
import toe_pass13155_whole as W
import toe_pass13156_grow as O
from scipy.spatial import ConvexHull
from toe_pass13151_rule import sphere
from toe_pass13152_tents import key

import toe_pass13151_curved as CU


def dang(G, dG, i, j):
    """same as curved.dang; every dG has a single pair of ones, so no sums are needed"""
    C = np.linalg.inv(G)
    k, a, b = np.nonzero(np.triu(dG))
    d = lambda p, q: -(C[:, p][:, a] * C[:, b][:, :, q] + C[:, p][:, b] * C[:, a][:, :, q])
    out = np.zeros((len(G), len(dG)))
    out[:, k] = d(i, j) - (C[:, i, j] / 2)[:, None] * (d(i, i) / C[:, i, i][:, None] + d(j, j) / C[:, j, j][:, None])
    return out


CU.dang = dang
PATCH = float(os.environ.get("PATCH", 9))
BB = os.environ.get("BB", "rank")
SQ = int(os.environ.get("SQ", 0))


class Calm(O.World):
    base, mended = None, ()
    def bends(f, G):
        """not needed here: the first guess of a new length is always overwritten"""
        return np.ones((10, 10))

    def columns(f, B):
        n, m = B.shape
        if m == n + 1 and (n == 0 or B[-1, -1] == 0):  # one empty column more
            for q in (f.x, f.p):
                for k in q:
                    q[k] = np.r_[q[k], 0]
            f.mem = [(np.r_[a, 0], np.r_[b, 0]) for a, b in f.mem]
            if len(f.ref):
                f.ref = np.c_[f.ref, np.zeros(len(f.ref))]
        f.b = {k: np.zeros(m) for k in f.b}
        f.nw = m

    def begin(f, tr, rng):
        two = [q for q in f.T if set(tr) <= set(q)]
        e = key(*(set(two[0]) ^ set(two[1])))
        if not f.flip(tr, "straight", rng):
            return False
        heir = f.mode == "calm" and len(f.mem) > 0
        if not heir:
            f.columns(np.eye(f.nw, f.nw + 1))
        every = list(f.x)
        g = f.width * f.unit
        if heir:
            a, b = f.round(*f.mem[0], g)
            f.mem = f.mem[1:]
            f.inherited += 1
        else:
            a = np.eye(f.nw)[-1].astype(complex)
            b = f.sign * 1j * g * a
        u = f.flat(every, every.index(e), np.eye(len(every)))[0]
        f.shift(tr, e, -(u @ np.array([f.x[q] for q in every])) + a)
        for c, z in zip(every, u):
            f.p[c] = f.p[c] + z * b
        f.slots.append((e, a, b, bool(heir)))
        return True

    def cov(f, a, b, inv=None):
        return (a @ (f.inv() if inv is None else inv) @ b.conj().T).real

    def round(f, a, b, g):
        """same wave, turned and squeezed so that var a = nu / g, var b = nu g, no tie"""
        r = np.array([a, b / g])
        c = f.cov(r, r)
        nu = np.sqrt(np.linalg.det(c))
        e, v = np.linalg.eigh(c)
        m = v @ np.diag(np.sqrt(nu / e)) @ v.T
        a, b = m @ r  # det m = 1, m symmetric: canonical
        f.loud.append(float(nu * 2 * g) if False else float(nu * 2))
        return a, b * g

    def flat(f, every, at, C):
        """u, u[at] = 1, u.push = 0, least u C u ; also a basis of all that no push touches"""
        U, s, _ = np.linalg.svd(f.push_table(every), full_matrices=True)
        N = U[:, int((s > 1e-9 * s[0]).sum()) :]
        a = np.linalg.solve(N.T @ C @ N + 1e-14 * np.trace(C) * np.eye(N.shape[1]), N[at])
        u = N @ (a / (N[at] @ a))
        u[at] = 1.0
        return u, N

    def end(f, e):
        keep, got = f.columns, {}

        def hold(B):
            every = list(f.x)
            at = every.index(key(*e))
            X = np.array([f.x[q] for q in every])
            i = f.inv()
            Cx = f.cov(X, X, i)
            u, N = f.flat(every, at, Cx)
            pe = f.p[key(*e)]
            xm = u @ X
            # k: no push, k[at] = 0, p_e - k.x least
            o = N @ np.linalg.svd(N[at][None])[2][1:].T
            k = o @ np.linalg.lstsq(o.T @ Cx @ o, o.T @ f.cov(X, pe[None], i)[:, 0], rcond=1e-10)[0]
            got["m"] = (xm, pe - k @ X)
            for c, z, y in zip(every, u, k):
                if c != key(*e):
                    f.p[c] = f.p[c] - z * pe - y * xm

        f.columns = hold
        try:
            ok = super(O.World, f).end(e)
        finally:
            f.columns = keep
            f.__dict__.pop("columns", None)
        if ok:
            f.mem = list(f.mem) + [got["m"]]
            r = np.array([got["m"][0], got["m"][1]])
            f.nus.append(float(2 * np.sqrt(np.linalg.det(f.cov(r, r)))))
        return ok

    def finish(f, rng):
        f.slots = []
        ok = W.Whole.finish(f, rng) if False else super(O.World, f).finish(rng)
        if f.slots and f.quieten:
            f.settle()
        return ok

    def frame(f, Y, T, t):
        """waves of a list, dictionary between lengths and waves, and its quiet state V = d eta / d xi (complex)"""
        E, l, M, w, bad = W.spectrum(Y, T)
        a, b = E.T
        g, tick = -np.sin(l), 1e-3

        def quiet(d):
            mean = (t[a] + t[b]) / 2 + d
            ts, back = np.unique(np.round(mean, 12), return_inverse=True)
            return (np.cosh(t[a] + d) * np.cosh(t[b] + d) * g)[:, None] * M * O.tracks(w, ts)[back]

        X0, X1 = quiet(0.0), quiet(tick)
        Q0, Q1 = O.faces(Y, T, t, tick)
        real = (np.cosh(t[a]) * np.cosh(t[b]) * g)[:, None] * M
        Z = np.concatenate([np.c_[np.sinh(t)], np.cosh(t)[:, None] * Y], 1)
        D = np.zeros((len(E), 4 * len(Y)))
        eta = np.array([-1.0, 1, 1, 1, 1])
        B = [np.linalg.svd((z * eta)[None])[2][1:] for z in Z]
        for k, (i, j) in enumerate(E):
            D[k, 4 * i : 4 * i + 4], D[k, 4 * j : 4 * j + 4] = B[i] @ (eta * Z[j]), B[j] @ (eta * Z[i])
        U, s, _ = np.linalg.svd(D, full_matrices=False)
        G = U[:, s > 1e-9 * s[0]]
        R = np.linalg.inv(np.c_[real, G])
        k = len(w)
        c = R @ X0
        P0 = -(Q0 @ X0 + Q1 @ X1)
        V = (real.T @ (P0 + Q0 @ G @ c[k:])) @ np.linalg.inv(c[:k])
        V = V.real + 1j * V.imag * f.scale
        if np.linalg.eigvalsh((V.imag + V.imag.T) * f.sign)[0] <= 0:  # uneven front on a nearly degenerate list: spreads as if all texts had one time
            V = V.real + 1j * f.sign * np.diag(w / W.width2(w, float(t.mean())))
            f.safe += 1
        return dict(names=[key(int(i), int(j)) for i, j in E], w=w, real=real, G=G, n=R[:k], rest=R[k:], Q0=(Q0 + Q0.T) / 2, V=(V + V.T) / 2, k=k, bad=bad)

    def waves(f, F):
        x, p = np.array([f.x[q] for q in F["names"]]), np.array([f.p[q] for q in F["names"]])
        return F["n"] @ x, F["real"].T @ (p + F["Q0"] @ F["G"] @ (F["rest"] @ x))

    def put(f, F, xi, eta, x):
        P = -F["Q0"] @ x + F["n"].T @ (eta + F["real"].T @ F["Q0"] @ F["real"] @ xi)
        for z, q in enumerate(F["names"]):
            f.x[q], f.p[q] = x[z], P[z]

    def advice(f, F, new):
        """rows of the quiet state for the new pairs, as bends on pairs: Gamma (new x pairs), complex"""
        return F["V"]

    def mend(f, F):
        """rounding errors grow about tenfold with every birth: put waves and memories back on the nearest exactly canonical set; the size of the repair is kept"""
        if f.base is None:
            return
        i = np.diag(1 / np.r_[f.base, np.full(f.nw - len(f.base), 2 * f.width * f.unit)])
        xi, eta = f.waves(F)
        m = np.array([q for a in f.mem for q in a]).reshape(-1, 2, f.nw)
        s = np.sqrt(np.linalg.norm(xi) / np.linalg.norm(eta))
        Z = np.concatenate([xi / s, m[:, 0], eta * s, m[:, 1]])
        n = len(Z) // 2
        J = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
        for it in range(6):
            E = -2 * f.sign * (Z @ i @ Z.conj().T).imag - J
            if it == 0:
                f.mended.append(float(abs(E).max()))
            Z = Z + E @ J @ Z / 2
        k = F["k"]
        old = f.waves(F)[0]
        x = np.array([f.x[q] for q in F["names"]]) + F["real"] @ (Z[:k] * s - old)
        f.put(F, Z[:k] * s, Z[n : n + k] / s, x)
        f.mem = [(Z[k + a], Z[n + k + a]) for a in range(n - k)]

    def settle(f):
        Y, T, t = np.array(f.Y), np.array(sorted(f.T)), np.array(f.t)
        F = f.frame(Y, T, t)
        f.mend(F)
        k, n, names = F["k"], F["n"], F["names"]
        f.bad += F["bad"] > 0
        slots = [s for s in f.slots if s[0] in names]
        new = [names.index(s[0]) for s in slots]
        xi, eta = f.waves(F)
        sg = -f.sign  # V.imag * f.sign > 0
        V = f.advice(F, new)
        q = np.linalg.qr(n[:, new])[0]
        full = np.linalg.svd(q, full_matrices=True)[0]
        qo = full[:, len(new) :]
        i = f.inv()
        com = lambda a, b: -2 * f.sign * (a @ i @ b.conj().T).imag  # [x, p] = 1
        com = lambda a, b: -2 * f.sign * (a @ i @ b.conj().T).imag  # [x, p] = 1
        a, b, al, beta = q.T @ xi, qo.T @ xi, q.T @ eta, qo.T @ eta
        # undo the raw birth: y = a - l0 b, pi = alpha - (what a and b say about it), old pushes follow (canonical whatever l0 and the speeds are)
        Cb = f.cov(b, b, i)
        l0 = np.linalg.solve(Cb, f.cov(b, a, i)).T
        y, pi = a - l0 @ b, al
        beta = beta + l0.T @ al
        Bab0 = np.linalg.solve(Cb, f.cov(b, pi, i)).T
        pi, beta = pi - Bab0 @ b, beta - Bab0.T @ y
        # its own trembling: turned and squeezed until it is round; nu = 1 for a quiet one
        Cy, Cyp = f.cov(y, y, i), f.cov(y, pi, i)
        B0 = np.linalg.solve(Cy, Cyp)
        pi = pi - (B0 + B0.T) / 2 @ y
        e, v = np.linalg.eigh(Cy)
        r, ri = v @ np.diag(e**0.5) @ v.T, v @ np.diag(e**-0.5) @ v.T
        e, v = np.linalg.eigh(r @ f.cov(pi, pi, i) @ r)
        nu = np.sqrt(e)
        y, pi = (np.sqrt(nu)[:, None] * v.T) @ ri @ y, (v.T / np.sqrt(nu)[:, None]) @ r @ pi
        f.loud.append((2 * nu).tolist())
        every = np.concatenate([y, b])
        f.check = [float(abs(com(every, np.concatenate([pi, beta])) - np.eye(k)).max()), float(abs(com(np.concatenate([pi, beta]), np.concatenate([pi, beta]))).max())]
        A, Br = V.imag * f.sign, V.real
        Aaa, Aab = q.T @ A @ q, q.T @ A @ qo
        l = -np.linalg.solve(Aaa, Aab)
        e, v = np.linalg.eigh(Aaa)
        g = 1.0
        s, si = v @ np.diag(np.sqrt(g / e)) @ v.T, v @ np.diag(np.sqrt(e / g)) @ v.T
        ev = lambda S: np.linalg.eigvalsh(S)
        # squeeze: spreads of the old lengths as the finished world wants them when nothing is asked about the newborn; only the strongest 2 x (number of new pairs) directions
        Ab = A_b = qo.T @ A @ qo - Aab.T @ np.linalg.solve(Aaa, Aab)
        h = np.linalg.cholesky((Ab + Ab.T) / 2)
        Cb = f.cov(b, b, i)
        z, U = np.linalg.eigh(2 * h.T @ Cb @ h)
        top = np.argsort(-abs(np.log(z)))[: SQ * len(new)]
        f.zs.append([float(z[top[0]]) if SQ else 1.0, float(np.exp(abs(np.log(np.delete(z, top))).max(initial=0)))])
        S = np.eye(len(z)) + (U[:, top] * (z[top] ** -0.5 - 1)) @ U[:, top].T
        S = np.linalg.solve(h.T, S @ h.T)
        b, beta = S @ b, np.linalg.solve(S.T, beta)
        a = l @ b + s @ y
        Baa, Bab, Bbb = q.T @ Br @ q, q.T @ Br @ qo, qo.T @ Br @ qo
        # speeds of the old waves: what the old world has now (regression of beta on b) against what the finished world wants
        Cb = f.cov(b, b, i)
        Bo = np.linalg.solve(Cb, f.cov(b, beta, i)).T
        want = Bbb + (Bab.T @ l + l.T @ Bab) / 1.0 + l.T @ Baa @ l  # speeds of b when a follows b
        want = Bbb
        D = want - (Bo + Bo.T) / 2
        if BB == "rank":  # as many kicks as new pairs, strongest first
            z, h = np.linalg.eigh(D)
            top = np.argsort(-abs(z))[: 2 * len(new)]
            Wbb = (h[:, top] * z[top]) @ h[:, top].T
        elif BB == "all":
            Wbb = D
        else:
            Wbb = 0 * D
        f.sizes.append([float(np.linalg.norm(D)), float(np.linalg.norm(D - Wbb)), float(np.linalg.norm(Bbb)), len(new)])
        alpha = si @ pi + Baa @ a + Bab @ b
        beta = beta - l.T @ si @ pi + Bab.T @ a + Wbb @ b
        xi2, eta2 = q @ a + qo @ b, q @ alpha + qo @ beta
        x = np.array([f.x[c] for c in names])
        old = n @ x
        x = x + F["real"] @ (xi2 - old) if SQ else x
        x[new] = x[new] + (0 if SQ else np.linalg.solve(q.T @ n[:, new], a - q.T @ xi))
        f.put(F, xi2, eta2, x)
        x1, e1 = f.waves(F)
        f.back = float(max(abs(x1 - xi2).max(), abs(e1 - eta2).max() / abs(eta2).max()))
        f.last = f.loudness(F)

    def loudness(f, F):
        """spreads of the world against the quiet state: (<x A x> + <(p - B x) A^-1 (p - B x)>) / k, 1 = quiet; and its largest direction"""
        xi, eta = f.waves(F)
        h = np.linalg.cholesky(F["V"].imag * f.sign)
        r = np.concatenate([h.T @ xi, np.linalg.solve(h, eta - F["V"].real @ xi)])
        z = np.linalg.eigvalsh(f.cov(r, r))
        return float(z.sum() / F["k"]), float(2 * z[-1]), float(2 * z[0])


def make(seed, dt, mode, N0):
    W.Whole = Calm
    f = W.fresh(*((W.simplex(seed) if N0 == 5 else sphere(N0, seed)) if N0 else (None, None)), seed, dt, mode, N0 == 5)
    f.mem, f.inherited, f.free_pairs, f.log, f.scale, f.pos = [], 0, [], [], W.UNIT, []
    f.how, f.safe, f.illegal, f.loud, f.nus, f.sizes, f.bad, f.slots, f.quieten, f.cs, f.zs = [], 0, 0, [], [], [], 0, [], True, [], []
    return f


def one_birth(seed, t0, N0, births=2):
    """quiet world, births, looked at once"""
    f = make(seed, 0.01, "calm", N0)
    rng = np.random.default_rng(seed)
    for r in range(int(round(t0 / 0.01))):
        for u in rng.permutation(len(f.Y)):
            f.tent(int(u), (r + 1) * 0.01 - f.t[u])
    F = f.frame(np.array(f.Y), np.array(sorted(f.T)), np.array(f.t))
    print("before", np.round(f.loudness(F), 4))
    for c in range(births):
        ok = W.grow_step(f, rng, N0)
        print("after birth", c + 1, ok, np.round(f.last, 4) if ok else "", "begun", len(f.slots), "ended", f.ended, "nu mem", np.round(f.nus, 3), "nu new", np.round(f.loud[-1], 3), "checks", ["%.0e" % z for z in f.check], "%.0e" % f.back, "speeds", np.round(f.sizes[-1], 2), "squeeze", np.round(f.zs[-1], 3))
    return f


def run(seed, dt, rounds, births, mode, spy, tail=6):
    f = make(seed, dt, mode, 0)
    rng = np.random.default_rng(seed)
    if spy:
        f.tie(np.r_[0:8, np.linspace(12, f.nw - 1, 16).astype(int)])
        s0 = f.shares()
    rows, made, stuck, jumps = [], 0, 0, []
    for r in range(rounds):
        t = (r + 1) * dt
        for u in rng.permutation(len(f.Y)):
            f.tent(int(u), t - f.t[u])
        level = np.ptp(f.t) < 1e-9
        if level and (r % max(1, rounds // 8) == 0 or r == rounds - 1):
            w, p = f.read()
            rows.append(dict(t=t, texts=len(f.Y), waves=len(w), pitch=w.tolist(), power=p.tolist(), least_norm=f.least, error=float(f.worst)))
            print("t %.2f texts %d ten %.3f next24 %.3f middle %.3f loudest %.2f top pitch x tick %.2f norm %.6f" % (t, len(f.Y), p[:10].mean(), p[10:34].mean(), np.median(p), p.max(), w[-1] * dt, f.least), flush=True)
        if level and made < births and r < rounds - tail:
            stuck += not W.grow_step(f, rng, 0)
            made += 1
            jumps.append(f.last)
    out = dict(args=sys.argv[1:], births=made, safe=f.safe, begun=f.free, ended=f.ended, inherited=f.inherited, waiting=len(f.mem), unfinished=int(stuck), wrong_lists=int(f.bad), nu_memories=f.nus, nu_newborns=f.loud, after_births=jumps, speeds=f.sizes, squeezes=f.zs, rows=rows)
    if spy:
        s1 = f.shares()
        out.update(at_start=s0[1], at_end=s1[1], left=[b / a for a, b in zip(s0[0], s1[0])])
        print("witnesses", round(s0[1], 8), "->", round(s1[1], 8), "least kept", min(out["left"]))
    print({k: v for k, v in out.items() if k in ("births", "safe", "begun", "ended", "inherited", "waiting", "unfinished", "wrong_lists")}, "nu", np.round(f.nus, 3), "after births (mean, loudest, least)", np.round(jumps, 2).tolist())
    json.dump(out, open(f"../data/toe_pass13157_calm_{seed}_{dt}_{rounds}_{births}_{mode}{'_spy' if spy else ''}.json", "w"), indent=1)


if __name__ == "__main__":
    if sys.argv[1] == "one":
        one_birth(int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]))
    else:
        a = sys.argv
        run(int(a[1]), float(a[2]), int(a[3]), int(a[4]), a[5], "spy" in a)
