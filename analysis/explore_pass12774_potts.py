r"""Pass 12774 (3): the origin of g* = 2.34 J.  For h << K the Z3 gauge-Higgs model with matter reduces, inside the flat (zero-flux) manifold,
to H_eff = -2J sum_e cos(a_e) - g sum_v (G_v + G_v^dag).  In each holonomy sector (q1, q2) a flat configuration is a_e = theta_w - theta_u + t_e
(t_e = q1 on links crossing seam 1, q2 on seam 2), and G_v shifts theta_v: H_eff is the Z3 quantum clock (3-state Potts) model on the VERTEX
lattice with twisted bonds.  Topological (9 sectors degenerate) = disordered phase; Higgs (twisted sectors cost) = ordered phase.
Order parameter r(g) = [min_{q != 0} E0(q) - E0(0)] / [same at g = 0]; g* where r = 1/2.  Checks: the 2x2 torus must reproduce the full
gauge-model value 2.34 (Pass 12773).  Finite-size scaling on triangular tori 2x2, 2x3, 3x3, 3x4 (3^V states, V <= 12).
usage: py -3 analysis/explore_pass12774_potts.py"""
import json, math, os, time
import numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)


def lattice(Lx, Ly):
    vid = lambda i, j: (i % Lx) * Ly + (j % Ly)
    E = []
    for i in range(Lx):
        for j in range(Ly):
            for d, (di, dj) in (("x", (1, 0)), ("y", (0, 1)), ("d", (1, 1))):
                s1 = 1 if (i + di) >= Lx else 0          # crosses the x seam
                s2 = 1 if (j + dj) >= Ly else 0          # crosses the y seam
                E.append((vid(i, j), vid(i + di, j + dj), s1, s2))
    return Lx * Ly, E


def make(Lx, Ly):
    V, E = lattice(Lx, Ly)
    th = np.indices([3] * V).reshape(V, -1)
    diags = {}
    for q in ((0, 0), (1, 0), (0, 1), (1, 1), (1, 2), (2, 0), (0, 2), (2, 2), (2, 1)):
        d = np.zeros(3 ** V)
        for (u, w, s1, s2) in E:
            d += np.cos(2 * math.pi * ((th[w] - th[u] + q[0] * s1 + q[1] * s2) % 3) / 3)
        diags[q] = d
    return V, diags


def e0(V, diag, J, g, v0=None):
    dg = -2 * J * diag; dim = len(dg)
    def mv(x):
        X = x.reshape([3] * V); acc = np.zeros_like(X)
        for a in range(V):
            acc += np.roll(X, 1, axis=a) + np.roll(X, -1, axis=a)
        return dg * x - g * acc.reshape(-1)
    w, v = eigsh(LinearOperator((dim, dim), matvec=mv, dtype=float), k=1, which="SA", v0=v0, tol=1e-10, ncv=20, maxiter=20000)
    return float(w[0]), v[:, 0]


out = {}
for (Lx, Ly) in ((2, 2), (2, 3), (3, 3), (3, 4)):
    t0 = time.time(); V, diags = make(Lx, Ly); J = 1.0
    # classical twist cost
    base = {q: float(-2 * J * d.max()) for q, d in diags.items()}
    cl = min(base[q] - base[(0, 0)] for q in diags if q != (0, 0))
    cache = {}
    def r_of(gJ):
        if gJ in cache:
            return cache[gJ]
        E00, _ = e0(V, diags[(0, 0)], J, gJ)
        Et = min(e0(V, diags[q], J, gJ)[0] for q in ((1, 0), (0, 1), (1, 1), (1, 2)))
        cache[gJ] = (Et - E00) / cl
        return cache[gJ]
    grid = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0]
    rs = [r_of(x) for x in grid]
    gstar = None
    for a, b, ra, rb in zip(grid, grid[1:], rs, rs[1:]):
        if (ra - 0.5) * (rb - 0.5) <= 0:
            gstar = brentq(lambda x: r_of(x) - 0.5, a, b, xtol=1e-4); break
    out[f"{Lx}x{Ly}"] = dict(V=V, classical_twist_cost_over_J=cl, grid=grid, r=rs, gstar_over_J=gstar)
    print(f"{Lx}x{Ly} (V={V}): classical twist cost {cl:.3f} J; r(g/J) {dict(zip(grid, np.round(rs, 4)))}; g*/J = {gstar}  ({time.time()-t0:.0f}s)", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12774_potts.json"), "w"), indent=1)
