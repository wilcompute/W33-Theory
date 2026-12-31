"""Pass 13157c: shared light and STRONG gravity.  A star that is held still, density rho inside radius 1.  Judge: light of all windows of a pair added first, darkness = G.G.
Every grain holds the bend its own clock sees (G_uu = rho); this alone fixes space:  h = 1 - 2 m(r) / r exactly, at any strength.  Open: the clock rate u(r) = sqrt(-g_tt).
Darkness = integral h^-1/2 r^2 [ rho^2 u + (A u)^2 / u + 2 (B u)^2 / u ],  A u / u = bend G_rr, B u / u = bend G_across, both linear in u.  Convex, so one answer.
Einstein outside: G = 0, u = sqrt(h).   Measured: mass felt by clocks far away  r^2 sqrt(h) u'  against mass seen by rulers M; bends left outside; pull at the surface.
Rules: 'hold' = as above.  'hold, own share not dark' = the term rho^2 left out.  'match' = matter adds its own phase to the light, darkness |G - T|^2, T = rho uu + the push that holds the star (Tolman-Oppenheimer-Volkoff).
usage: strong.py"""
import json

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve


def star(c, own=1.0, n=1500, far=400.0):
    name = {1.0: 'hold', 0.0: 'hold, own share not dark', 2.0: 'match'}[own]
    """c = 2 M / R"""
    r = np.r_[np.linspace(0, 1, n // 3 + 1)[1:], np.geomspace(1, far, n - n // 3 + 1)[1:]]
    r = np.r_[1e-9, r]
    mid = (r[1:] + r[:-1]) / 2
    # curved finite elements would be overkill: unknown u on nodes, bends on nodes 1..n-1 (three points)
    M = c / 2
    m = lambda x: M * np.minimum(x, 1) ** 3
    h = lambda x: 1 - 2 * m(x) / x
    N = len(r)
    a, b = r[1:-1] - r[:-2], r[2:] - r[1:-1]
    I = np.arange(N - 2)
    d1 = sp.csr_matrix((np.r_[-b / a / (a + b), (b - a) / a / b, a / b / (a + b)], (np.r_[I, I, I], np.r_[I, I + 1, I + 2])), (N - 2, N))
    d2 = sp.csr_matrix((np.r_[2 / a / (a + b), -2 / a / b, 2 / b / (a + b)], (np.r_[I, I, I], np.r_[I, I + 1, I + 2])), (N - 2, N))
    one = sp.csr_matrix((np.ones(N - 2), (I, I + 1)), (N - 2, N))
    x = r[1:-1]
    H, D = h(x), sp.diags
    dh = np.where(x < 1, -4 * M * x, 2 * M / x**2)
    dh[np.isclose(x, 1)] = (-4 * M + 2 * M) / 2
    rho = np.where(x < 1, 6 * M, 0.0)
    rho[np.isclose(x, 1)] = 3 * M
    A = D(2 * H / x) @ d1 + D((H - 1) / x**2) @ one
    B = D(H) @ d2 + D(H / x + dh / 2) @ d1 + D(dh / 2 / x) @ one
    w = H**-0.5 * x**2 * (a + b) / 2
    u = np.sqrt(np.maximum(h(np.maximum(r, 1)), 0.02))
    push = np.zeros(N - 2)
    if own == 2:  # matter tells the light its whole table: density and the push that holds the star
        k0 = x < 1 - 1e-9
        z = np.sqrt(1 - c * x[k0] ** 2)
        push[k0] = 6 * M * (z - np.sqrt(1 - c)) / (3 * np.sqrt(1 - c) - z)
        A = A - D(push) @ one
        B = B - D(push) @ one
        own = 0.0
    # ends: smooth centre u0 = u1; far away u = sqrt(h) + (free 1/r tail): u(far) = 1 - q/far, q free:  1 - u + ... -> far u' = 1 - u
    P = sp.lil_matrix((N, N - 2))
    P[1:-1, :] = sp.eye(N - 2)
    P[0, 0] = 1
    k = r[-2] / r[-1]
    P[-1, -1] = k
    P = P.tocsr()
    base = np.zeros(N)
    base[-1] = 1 - k
    v = u[1:-1].copy()
    A0, B0, O0 = A @ base, B @ base, one @ base
    A, B, O = A @ P, B @ P, one @ P

    def F(v):
        s, p, q = O @ v + O0, A @ v + A0, B @ v + B0
        if s.min() <= 0:
            return np.inf, None, None
        val = (w * (own * rho**2 * s + (p * p + 2 * q * q) / s)).sum()
        gs = w * (own * rho**2 - (p * p + 2 * q * q) / s**2)
        g = O.T @ gs + A.T @ (2 * w * p / s) + B.T @ (4 * w * q / s)
        S = lambda L, z: (L - D(z / s) @ O).T @ D(2 * w / s) @ (L - D(z / s) @ O)
        return val, g, S(A, p) + 2 * S(B, q)

    f, g, hh = F(v)
    for it in range(200):
        step = spsolve((hh + 1e-15 * sp.eye(len(v))).tocsc(), -g)
        z = 1.0
        while z > 1e-9 and not F(v + z * step)[0] < f:
            z /= 2
        if z <= 1e-9:
            break
        gain = f
        v = v + z * step
        f, g, hh = F(v)
        if gain - f < 1e-13 * f:
            break
    U = P @ v + base
    s = O @ v + O0
    pr, pt = (A @ v + A0) / s + push, (B @ v + B0) / s + push
    felt = x**2 * np.sqrt(H) * (d1 @ U)
    out = x > 1.02
    at = lambda z: int(np.argmin(abs(x - z)))
    ein = M  # Einstein outside
    # Tolman-Oppenheimer-Volkoff pressure of the same star
    sq = np.sqrt(1 - c)
    tov = rho[0] * (np.sqrt(1 - c * x[x < 1] ** 2) - sq) / (3 * sq - np.sqrt(1 - c * x[x < 1] ** 2)) if c < 8 / 9 else x[x < 1] * np.nan
    return dict(strength=c, rule=name, steps=it, felt_over_seen=float(felt[at(50)] / M), felt_at_2=float(felt[at(2)] / M), surface_clock=float(U[1:-1][at(1)]), surface_clock_einstein=float(np.sqrt(1 - c)), centre_clock=float(U[1]), centre_clock_einstein=float((3 * sq - 1) / 2), bend_outside=float(np.abs(pr[out] * x[out] ** 3).max() / (2 * M)), push_centre=float(pr[1] / rho[0]), push_centre_einstein=float(tov[0] / rho[0]), darkness=float(f))


rows = []
for own in (1.0, 0.0, 2.0):
    for c in (0.001, 0.01, 0.03, 0.1, 0.2, 0.4, 0.6, 0.8):
        rows.append(star(c, own))
        print({k: (float("%.5g" % z) if not isinstance(z, str) else z) for k, z in rows[-1].items()}, flush=True)
fine = star(0.1, 2.0, n=3000)
print("finer grid", fine["felt_over_seen"], fine["surface_clock"])
law = []
for c in (1e-4, 1e-3):
    for far in (400.0, 1600.0):
        q = star(c, 1.0, 3000, far)
        law.append([c, far, (q["felt_over_seen"] - 1) / c / 2500])
print("hold: extra pull / (strength x (distance / radius)^2)", np.round(law, 5).tolist(), "Sun and Earth:", 0.77 * 4.24e-6 * 215**2)
json.dump(dict(rows=rows, finer=fine, law=law), open("../data/toe_pass13157_strong.json", "w"), indent=1)
