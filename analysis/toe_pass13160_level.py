"""Pass 13160b: growth from five texts, with one new rule that reads only the list and the times: a birth is refused if afterwards some family of the front is tilted steeper than SLOPE x light.
(13160a: beyond about .7 one wave near the steepest family gets a mass of the wrong sign and runs away.)
That was not enough (world 1 still ran away, at 26 texts).  MASS=1: ask for the masses themselves.  After the birth, and at each stage while the other texts catch up with the newborn, every wave must have a mass of the right sign, not nearly zero.
This too reads only the list and the times, never the state.
usage: SLOPE=.7 MASS=0|1 level.py N0 SEED TMAX SECONDS"""
import os
import sys

os.environ.setdefault("CHOOSE", "slow")
os.environ.setdefault("TRIES", "3")
import numpy as np
import toe_pass13158_local as L
import toe_pass13159_squeeze as Q

SLOPE = float(os.environ.get("SLOPE", 0.7))
MASS = int(os.environ.get("MASS", 0))
L.PASS = "13160_%g%s" % (SLOPE, "m" if MASS else "")


def steepest(f):
    r = 0.0
    for q in f.T:
        n = np.linalg.svd(np.array([f.Z[u] for u in q]))[2][-1]
        r = max(r, float(np.linalg.norm(n[1:]) / abs(n[0])))
    return r


def masses(Y, T, t, f, dt=2e-4):
    """1 / masses of all waves of a list with these times, from one tiny tick of the bare law"""
    import copy

    g = copy.copy(f)
    g.lifting, g.on, g.R, g.repairs, g.mem, g.ref = True, False, None, [], [], np.zeros((0, 0))
    g.pushes, g.gap, g.worst, g.safe = set(), 0, 0, 0
    g.Y, g.T, g.t = [np.array(y) for y in Y], set(T), [float(v) for v in t]
    g.Z = [np.r_[np.sinh(s), np.cosh(s) * y] for s, y in zip(g.t, g.Y)]
    F = Q.old_frame(g, np.array(g.Y), np.array(sorted(g.T)), np.array(g.t))
    k = F["k"]
    if not k:
        return np.ones(1)
    # speeds only (lengths at rest): after a tiny tick the lengths are dt x (1/mass) x speeds
    g.nw = k
    g.x, g.p = {}, {}
    P = F["n"].T
    for z, q in enumerate(F["names"]):
        g.x[q], g.p[q] = np.zeros(k), P[z].copy()
    g.b = {tuple(sorted(v for v in q if v != w)): np.zeros(k) for q in g.T for w in q}
    g.dt = dt
    for u in range(len(g.Y)):
        g.tent(u, dt)
    F1 = Q.old_frame(g, np.array(g.Y), np.array(sorted(g.T)), np.array(g.t))
    xi = F1["n"] @ np.array([g.x[q] for q in F1["names"]])
    m = np.linalg.solve(F1["n"] @ F["real"], xi) / dt * -f.sign
    return np.linalg.eigvalsh((m + m.T) / 2)


def healthy(f, most=6.0):
    t = np.array(f.t)
    for level in np.linspace(t.min(), t.max(), 6)[:-1]:
        s = masses(f.Y, f.T, np.maximum(t, level), f)
        if s[0] <= 0 or s[-1] > most:
            return False
    return True


old_top = L.top


def top(f):
    w, bad = old_top(f)
    if f.nw and not bad and steepest(f) > max(SLOPE, getattr(f, "steep0", 0)):
        bad = 1
    if MASS and f.nw and not bad:
        try:
            bad = int(not healthy(f))
        except (AssertionError, ValueError, np.linalg.LinAlgError):
            bad = 1
    return w, bad


if __name__ == "__main__":
    L.top = top
    L.small(int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(os.environ.get("LAG", 0.1)))
