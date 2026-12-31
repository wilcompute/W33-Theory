"""Pass 13160a: why does a small uneven world run away between births?  Take the list and the times of its front (saved just before), throw away its history, and ask for the bare law:
one tick of every text is a linear map M of (lengths, speeds) of the real waves.  A quiet law has |eigenvalues| near 1.  Compare: true front / levelled front / smaller ticks / other orders of moving.
usage: runaway.py FILE"""
import json
import sys

import numpy as np
import toe_pass13159_squeeze as Q
import toe_pass13158_local as L


def load(name, flat=None, seed=2):
    d = json.load(open(name))
    f = L.make(seed, 0.005, 5, None)
    f.unit = 40.0
    t = np.array(d["t"])
    if flat is not None:
        t = t.mean() + (t - t.mean()) * flat
    f.Y, f.T = [np.array(y) for y in d["Y"]], {tuple(int(v) for v in q) for q in d["T"]}
    f.t = [float(v) for v in t]
    f.Z = [np.r_[np.sinh(s), np.cosh(s) * y] for s, y in zip(f.t, f.Y)]
    f.lifting, f.R, f.repairs, f.mem, f.ref = True, None, [], [], np.zeros((0, 0))
    f.pushes, f.gap, f.worst, f.on = set(), 0, 0, False
    F = Q.old_frame(f, np.array(f.Y), np.array(sorted(f.T)), np.array(f.t))
    k = F["k"]
    f.nw = k
    f.x, f.p = {q: np.zeros(k, complex) for q in F["names"]}, {q: np.zeros(k, complex) for q in F["names"]}
    f.b = {tuple(sorted(v for v in q if v != w)): np.zeros(k) for q in f.T for w in q}
    g = f.twin(F)
    g.on, g.lifting = False, True
    return g, F, d


def frame(g):
    return Q.old_frame(g, np.array(g.Y), np.array(sorted(g.T)), np.array(g.t))


def state(g, F):
    xi, eta = g.waves(F)
    return np.block([[xi.real, xi.imag], [eta.real, eta.imag]])


def tick(g, F, dt, order, parts=1):
    """map of one tick, written so that a frozen world gives 1"""
    S0 = state(g, F)
    g.dt = dt / parts
    for _ in range(parts):
        for u in order:
            g.tent(int(u), dt / parts)
    F1 = frame(g)
    k = F["k"]
    T = F1["n"] @ F["real"]
    S1 = state(g, F1)
    S1 = np.r_[np.linalg.solve(T, S1[:k]), T.T @ S1[k:]]
    return S1 @ np.linalg.inv(S0), F1


def steep(g):
    """tilt of every family of the front, 1 = light"""
    r = {}
    for q in g.T:
        n = np.linalg.svd(np.array([g.Z[u] for u in q]))[2][-1]
        r[q] = float(np.linalg.norm(n[1:]) / abs(n[0]))
    return r


def law(name, flat, dt=2e-4):
    """the bare law as d/dt (lengths, speeds) = H (lengths, speeds): 1/mass matrix, all eigenvalues"""
    g, F, d = load(name, flat)
    M, F1 = tick(g, F, dt, range(len(g.Y)))
    k, H = F["k"], (M - np.eye(2 * F["k"])) / dt
    m = (H[:k, k:] + H[:k, k:].T) / 2 * -g.sign
    s, v = np.linalg.eigh(m)
    where = None
    if s[0] < 0:  # the wave with wrong mass: where does it live?
        p = F["n"].T @ v[:, 0]
        w = np.zeros(len(g.Y))
        for (a, b), z in zip(F["names"], p / np.linalg.norm(p)):
            w[a] += z * z / 2
            w[b] += z * z / 2
        where = [int(z) for z in np.argsort(-w)[:4]]
    return s, np.linalg.eigvals(H), steep(load(name, flat)[0]), where


if __name__ == "__main__":
    name, rows = "../data/toe_pass13160_list.json", []
    for flat in (0, 0.1, 0.2, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.8, 0.9, 1.0):
        s, e, st, where = law(name, flat)
        rows.append(dict(flat=flat, steepest=max(st.values()), steepest_family=list(max(st, key=st.get)), beyond_light=sum(v > 1 for v in st.values()), wrong_mass=int((s < 0).sum()), inverse_mass=[float(s[0]), float(np.median(s)), float(s[-1])], growth=float(e.real.max()), where=where))
        print(rows[-1], flush=True)
    json.dump(rows, open("../data/toe_pass13160_runaway.json", "w"), indent=1)
