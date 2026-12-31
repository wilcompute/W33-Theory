"""Pass 13159a,c: births that also squeeze the old lengths by an amount fixed by the list (never by the state), and endings judged from the place of the ending pair.
usage: squeeze.py world SEED R|all TICK ROUNDS BIRTHS        squeeze.py small N0 SEED TMAX SECONDS        (SQUEEZE=0: endings only)
the stored worlds of 120 texts (level fronts) were made with RAISE=0"""
import copy
import os
import sys

import numpy as np
import toe_pass13158_local as L

L.PASS = "13159" if int(os.environ.get("SQUEEZE", 1)) else "13159b"
L.Local.squeeze = bool(int(os.environ.get("SQUEEZE", 1)))
L.Local.centre = "pair"

old_frame, kept = L.Local.frame, {}
DEBUG = int(os.environ.get("DEBUG", 0))
EARLY = 0.01
RAISE = int(os.environ.get("RAISE", 1))


def frame(f, Y, T, t):
    """quiet state of an uneven front.  The formula for equal times is only roughly right there, and can fail (not positive); 13157 then took a stand-in.
    Now: the same list near the first moment (time .01, level), quiet, is carried up text by text to the true front by the law of the world itself.
    So the quiet state is what this list would show if it had existed, quiet, from the start.  Between births the loudness is then exactly constant, and the squeeze makes births silent"""
    n = f.safe
    F = old_frame(f, Y, T, t)
    if np.min(t) <= EARLY or not RAISE or getattr(f, "no_table", False) or getattr(f, "lifting", False) or not F["k"]:
        return F
    name = (np.asarray(T).tobytes(), np.asarray(t).tobytes())
    if name not in kept:
        if len(kept) > 60:
            kept.clear()
        g = copy.copy(f)
        g.lifting, g.R, g.repairs, g.mem, g.ref = True, None, [], [], np.zeros((0, 0))
        g.pushes, g.gap, g.worst = set(), 0, 0
        t0 = EARLY  # not 0: at the narrowest moment a push in time changes no length
        g.Y, g.T = [np.array(y) for y in Y], {tuple(int(v) for v in q) for q in T}
        g.t = [t0] * len(Y)
        g.Z = [np.r_[np.sinh(t0), np.cosh(t0) * y] for y in g.Y]
        k = F["k"]
        g.x, g.p = {q: np.zeros(k, complex) for q in F["names"]}, {q: np.zeros(k, complex) for q in F["names"]}
        g.b = {tuple(sorted(v for v in q if v != w)): np.zeros(k) for q in g.T for w in q}
        F0 = old_frame(g, np.array(g.Y), T, np.array(g.t))
        level = g.twin(F0)
        steps = int(np.ceil(np.max(t) * max(F["w"][-1], 14.0) / 0.6))
        for more in (1, 1.7, 2.9, 5.3):  # a tick can hit a step size where one tent has no answer: other steps then
            g, m = copy.deepcopy(level), int(steps * more)
            try:
                for s in range(m):
                    for u in range(len(Y)):
                        d = t0 + (s + 1) / m * (t[u] - t0) - g.t[u]
                        if d > 1e-9:
                            g.dt = d
                            g.tent(u, d)
                    g.tidy()
                xi, eta = g.waves(F)
                N = g.norm() * -f.sign
                err = abs(N - np.diag(np.diag(N))).max()
                if err < 1e-6:
                    break
            except (ValueError, np.linalg.LinAlgError):
                err = np.inf
        if not err < 1e-6:
            f.failed_lifts = getattr(f, "failed_lifts", 0) + 1
            return F
        if err > 1e-6 or DEBUG:
            print('lift', len(Y), 'steps', steps, 'err %.0e' % err, 'spread of times %.3f' % np.ptp(t), 'top %.1f' % F['w'][-1], 'stand-in' if f.safe > n else '', flush=True)
        f.lift_error = max(getattr(f, 'lift_error', 0.0), float(err))
        i = g.inv()
        Cx = g.cov(xi, xi, i)
        B = np.linalg.solve(Cx, g.cov(xi, eta, i))
        A = np.linalg.inv(2 * Cx)
        kept[name] = (B + B.T) / 2 + 1j * f.sign * (A + A.T) / 2
    F["V"] = kept[name]
    f.lifted = getattr(f, "lifted", 0) + 1
    return F


L.Local.frame = frame
old_comb = L.Local.comb


def comb(f):
    f.no_table = True  # names of places only: no quiet state needed
    old_comb(f)
    f.no_table = False


L.Local.comb = comb

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "world":
        L.world(int(a[2]), None if a[3] == "all" else float(a[3]), float(a[4]), int(a[5]), int(a[6]))
    else:
        L.small(int(a[2]), int(a[3]), float(a[4]), float(a[5]), float(os.environ.get("LAG", 0.1)))
