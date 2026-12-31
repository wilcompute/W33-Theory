"""Pass 13161a: the leftover of the law as an error message.  In the living world of 13160 a grain is kicked by hand (its speed changes at one text, one moment).
Every move of a text has four checks: the four pushes of that text must cost nothing.  For each move the four numbers are read BEFORE any answer is sought.
Claim: message = 8 pi G x (momentum out - momentum in), at the right text and moment, and nothing anywhere else.
usage: kick.py N SEED"""
import json
import sys
from itertools import combinations

import numpy as np
import toe_pass13152_tents as M
from toe_pass13151_curved import ETA
from toe_pass13151_rule import sphere
from toe_pass13160_live import Grain, pushes


class Checked(Grain):
    def tent(f, v, dt):
        real = np.linalg.svd

        def spy(a, *k, **kw):
            z = sys._getframe(1).f_locals
            if "rhs" in z and "link" in z and a is z["A"]:
                Bv = real((f.Z[v] * ETA)[None])[2][1:]
                w = np.array([Bv @ (ETA * f.Z[u]) for u in z["link"]] + [Bv @ (ETA * z["Z2"])])  # change of old pairs and strut when text v is pushed
                f.message[v] = (w.T @ z["rhs"][:, 0], Bv)
            return real(a, *k, **kw)

        np.linalg.svd = spy
        try:
            super().tent(v, dt)
        finally:
            np.linalg.svd = real


if __name__ == "__main__":
    N, seed = int(sys.argv[1]), int(sys.argv[2])
    Y, T = sphere(N, seed)
    T = np.sort(T, 1)
    rng = np.random.default_rng(seed)
    pairs = np.array(sorted({p for k in T.tolist() for p in combinations(k, 2)}))
    t0, rows = 0.05, []
    import toe_pass13158_local as L

    w0 = L.make(seed, 0.01, 5, None)
    w0.lifting = True

    def fresh():
        """a world full of loud waves (all its free waves at random), so that the checks are not trivially silent"""
        f = Checked(Y, T, t0, np.zeros((len(pairs), 1)), pairs, 1)
        f.message, f.pull = {}, 8 * np.pi
        for q, a, b in zip(FR["names"], xw, pw):
            f.x[q], f.p[q] = np.array([a]), np.array([b])
        return f

    g0 = Checked(Y, T, t0, np.zeros((len(pairs), 1)), pairs, 1)
    FR = w0.frame(np.array(g0.Y), np.array(sorted(g0.T)), np.array(g0.t))
    xi, eta = rng.normal(size=FR["k"]) * 3, rng.normal(size=FR["k"]) * 3
    xw = FR["real"] @ xi
    pw = -FR["Q0"] @ xw + FR["n"].T @ (eta + FR["real"].T @ FR["Q0"] @ xw)
    Z = np.c_[np.full(N, np.sinh(t0)), np.cosh(t0) * Y]
    n = np.c_[np.full(N, np.cosh(t0)), np.sinh(t0) * Y]
    for trial in range(6):
        f = fresh()
        # three grains with unknown kicks: their momentum before is zero (nothing), after is P: so grains appear from nothing; the worst error of all
        where = rng.choice(N, 3, replace=False)
        P = {}
        for v in where:
            side = rng.normal(size=4)
            side -= (side @ Y[v]) * Y[v]
            side *= rng.uniform(0, 0.8) / np.linalg.norm(side)
            P[int(v)] = rng.uniform(0.2, 2) * (n[v] / np.sqrt(1 - side @ side) + np.r_[0, side] / np.sqrt(1 - side @ side))
        got = {}
        for v in range(N):
            f.m = np.zeros(N)
            if v in P:
                m = np.sqrt(-(P[v] * ETA) @ P[v])
                U, s = P[v] / m, 0.02
                z2 = np.cosh(s) * Z[v] + np.sinh(s) * U
                t = np.arcsinh(z2[0])
                f.Y[v] = z2[1:] / np.linalg.norm(z2[1:])
                f.m[v] = m * np.sinh(t - t0) / np.sinh(s)
                # only the checks are wanted: each text from the same untouched front
                f.tent(v, t - t0)
            else:
                f.tent(v, 0.02)
            r, B = f.message[v]
            # solve B eta p = -r / 8 pi for the momentum
            got[v] = np.linalg.lstsq(np.r_[B * ETA, [Z[v] * ETA]], np.r_[-r / (8 * np.pi), 0], rcond=None)[0]
            f = fresh()
        big = sorted(got, key=lambda v: -np.linalg.norm(got[v]))
        rows.append(dict(kicked=sorted(P), read=sorted(big[:3]), error=float(max(np.linalg.norm(got[v] - P[v]) for v in P)), elsewhere=float(np.linalg.norm(got[big[3]])), size_of_waves=float(abs(pw).max())))
        print(rows[-1], flush=True)
    json.dump(rows, open(f"../data/toe_pass13161_kick_{N}_{seed}.json", "w"), indent=1)
