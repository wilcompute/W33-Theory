"""Pass 13138c: action and reaction.  Two unlike unit charges fly past each other on given bent paths (straight at both ends).
Rule R: my phase turns with the ticks I receive.   Rule S: every pair (tick of A, tick of B) joined by a light record turns ONE common phase,
half for the one that receives, half for the one that sent.  Total push on A plus total push on B?  (Lienard-Wiechert fields,
the advanced one by time reversal; unit c=1.)"""
import json

import numpy as np


def path(sgn, bend):
    """place, velocity, acceleration: flight along x, bent in y (straight at both ends), a kick in z"""
    q = 0.15 * bend * (1 if sgn > 0 else 0.3)

    def f(t):
        u = np.clip(t, -300, 300)
        th, sh = np.tanh(u), 1 / np.cosh(u) ** 2
        lc = np.logaddexp(t, -t) - np.log(2)
        w = t - 0.7
        g = q * np.exp(-np.minimum(w * w, 700))
        z = 0 * t
        return (
            sgn * np.stack([0.3 * t, 1 + 0.3 * bend * lc, g], -1),
            sgn * np.stack([0.3 + z, 0.3 * bend * th, -2 * w * g], -1),
            sgn * np.stack([z, 0.3 * bend * sh, (4 * w * w - 2) * g], -1),
        )

    return f


def field(f, t, x, sign):
    """E,B at (t,x) of unit charge on path f; sign=+1 retarded, -1 advanced (time reversed)"""
    def g(s):
        x_, v_, a_ = f(sign * s)
        return x_, sign * v_, a_

    T = sign * t
    lo, hi = T - 9000 * np.ones_like(T), T.copy()
    for _ in range(70):
        c = (lo + hi) / 2
        ok = T - c > np.linalg.norm(x - g(c)[0], axis=-1)
        lo, hi = np.where(ok, c, lo), np.where(ok, hi, c)
    p, v, a = g(lo)
    R = x - p
    r = np.linalg.norm(R, axis=-1)[:, None]
    n = R / r
    k = (1 - (n * v).sum(-1))[:, None]
    E = (n - v) * (1 - (v * v).sum(-1))[:, None] / (k**3 * r**2) + np.cross(n, np.cross(n - v, a)) / (k**3 * r)
    return E, sign * np.cross(n, E)


if __name__ == "__main__":
    out = []
    # map R -> finite, dense near encounter
    y = np.linspace(-1, 1, 40001)[1:-1]
    t = 3 * np.sinh(y * 6.2)
    w = np.gradient(t)
    for bend in (0.0, 0.3, 0.6, 1.0):
        A, B = path(1, bend), path(-1, bend)
        J = {}
        for nm, me, ot in (("A", A, B), ("B", B, A)):
            for s in (1, -1):
                E, H = field(ot, t, me(t)[0], s)
                F = -(E + np.cross(me(t)[1], H))
                J[nm, s] = (F * w[:, None]).sum(0)
        ret = J["A", 1] + J["B", 1]
        sym = (J["A", 1] + J["A", -1] + J["B", 1] + J["B", -1]) / 2
        adv = J["A", -1] + J["B", -1]
        out.append(dict(bend=bend, push_A=J["A", 1].tolist(), push_B=J["B", 1].tolist(), sum_received=ret.tolist(), sum_pairs=sym.tolist(), sum_sent=adv.tolist()))
        print("bend", bend, "push on A", np.round(J["A", 1], 4), "on B", np.round(J["B", 1], 4), "| sum, received only", np.round(ret, 5), "| sum, pairs", np.round(sym, 6), flush=True)
    json.dump(out, open("../data/toe_pass13138_reaction.json", "w"), indent=1)
