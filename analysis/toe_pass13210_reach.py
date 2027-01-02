"""Pass 13210 F: how fast does the field of a body build up?   (found after the other exams; not in the reserved rules)
 copies and exchanges both spread as a random walk: after time t a body has the field (a/r) erfc(r/sqrt(4 D t)).
 1 Planck cells, one step per light step: D = l c/6.
 2 best case for ANY carriers that go straight for a length L, then turn at random, at light speed: D = L c/3.   but at distances below L their number falls as 1/r^2, not 1/r: n 4 pi r^2 tends to 1 nearby and to 3 r/L far away (checked by throwing walkers; between the two no formula is claimed).  1/r is tested down to 52 micrometres (arXiv:2002.11761), so L cannot be larger.
 3 amplitudes: a wave with a steady source settles to exactly a/r behind the front r = c t (checked in one line of steps)."""
import json
import numpy as np
from scipy.special import erfc, erfcinv
l, c, AGE, YR = 1.616e-35, 2.998e8, 4.35e17, 3.156e7
def reach(D, t, part=.5): return erfcinv(part) * np.sqrt(4 * D * t)
def wait(D, r, part=.5): return r * r / (4 * D * erfcinv(part) ** 2)
def walkers(n=100000, T=300., dt=.05, seed=0):
    """steady emission, speed 1, L = 1: time spent in shells = density times volume"""
    g = np.random.default_rng(seed); v = g.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; x = v * dt * g.random((n, 1)); e = np.array([.1, .2, .4, 2, 4, 8]); S = np.zeros((6,)); w = np.array([.02, .04, .08, .4, .8, 1.6])
    for _ in range(int(T / dt)):
        x += v * dt * .5; r = np.linalg.norm(x, axis=1); S += [(abs(r - a) < b / 2).sum() for a, b in zip(e, w)]; x += v * dt * .5; k = np.flatnonzero(g.random(len(x)) < dt); q = g.normal(size=(len(k), 3)); v[k] = q / np.linalg.norm(q, axis=1)[:, None]; z = r < 20; x, v = x[z], v[z]
    return e, S * dt / n / w, np.where(e < 1, 1, 3 * e * (1 - e / 20.7))          # measured n 4 pi r^2; limits near (1) and far (3 r)
def wave(a=1., L=400, T=300):
    """u = f/r, f_tt = f_rr, f(0) = a switched on at t = 0; magic step dt = dr"""
    o, f = np.zeros(L), np.zeros(L); f[0] = a
    for _ in range(T): nw = np.r_[a, f[2:] + f[:-2] - o[1:-1], 0]; o, f = f, nw
    return f
if __name__ == "__main__":
    D1, L = l * c / 6, 52e-6; D2 = L * c / 3; o = dict(planck_reach=float(reach(D1, AGE)), rows=[]); print("Planck steps: half strength reaches %.1e m in the age of the world" % o["planck_reach"])
    for n, r in (("moon", 3.84e8), ("sun", 1.496e11), ("neptune", 4.5e12)): o["rows"].append([n, r, float(wait(D1, r)), float(wait(D2, r)), r / c]); print("%-8s wait for half strength: Planck steps %.1e yr, longest steps allowed %.1e yr, light %.1e s" % (n, wait(D1, r) / YR, wait(D2, r) / YR, r / c))
    e, m, w = walkers(); o["walk"] = [e.tolist(), m.tolist(), w.tolist()]; print("walkers: number times 4 pi r^2, measured", m.round(2), "limits", w.round(2)); f = wave(); o["wave"] = [float(abs(f[:300] - 1).max()), float(abs(f[302:]).max())]; print("wave: error of 1/r behind the front, signal ahead of it", o["wave"]); json.dump(o, open("../data/toe_pass13210_reach.json", "w"), indent=1)
