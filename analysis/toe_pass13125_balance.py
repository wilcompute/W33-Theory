"""Pass 13125a: a rule for every traveller.
Rule (Jacobson, arXiv:1505.04753, in our words): a small ball that holds a given number of events has as much record capacity (boundary area) as it can, for EVERY traveller u.
 (1) geometry: at fixed volume the missing area of a small ball is (4 pi l^4/15) G_uu.  Checked on curved balls (sphere of any radius).
 (2) moving mass: the static rule of Pass 13124 (h00=hii=2U, h0i=0) satisfies the balance for travellers at rest but not for moving ones; demanding it for all fixes h0i=-4Uv.
 (3) static, second order: balance for all travellers fixes gamma=1, beta=1 (Mercury).
 (4) exact point mass: events per volume times light speed = (1-U^2/4)^2: the traffic rule is Einstein's only to first order.
 (5) small ripples: only two transverse traceless ones, at speed 1.  Numbers: Gravity Probe B, binary pulsar.
(2)-(5) are known general relativity; what is tested is our rule against it."""
import json, sympy as sp, numpy as np

t, x, y, z = X = sp.symbols("t x y z"); e = sp.symbols("e")


def einstein(g, order, coords=X):
    """Einstein tensor to given order in e"""
    cut = lambda q: sp.series(sp.expand(q), e, 0, order + 1).removeO() if q != 0 else sp.S(0)
    eta = g.subs(e, 0); h = (g - eta).applyfunc(sp.expand); ei = eta.inv(); gi = ei; term = ei
    for _ in range(order): term = (-term * h * ei).applyfunc(sp.expand); gi = gi + term
    trunc = lambda q: sum(sp.expand(q).coeff(e, k) * e**k for k in range(order + 1)); gi = gi.applyfunc(trunc); n = 4
    d = [[[sp.diff(g[a, b], c) for c in coords] for b in range(n)] for a in range(n)]
    G = [[[trunc(sum(gi[a, m] * (d[m][b][c] + d[m][c][b] - d[b][c][m]) for m in range(n)) / 2) for c in range(n)] for b in range(n)] for a in range(n)]
    R = sp.zeros(n)
    for b in range(n):
        for c in range(b, n): R[b, c] = R[c, b] = trunc(sum(sp.diff(G[a][b][c], coords[a]) - sp.diff(G[a][b][a], coords[c]) for a in range(n)) + sum(G[a][a][m] * G[m][b][c] - G[a][c][m] * G[m][b][a] for a in range(n) for m in range(n)))
    S = trunc(sum(gi[a, b] * R[a, b] for a in range(n) for b in range(n))); return R, (R - g * S / 2).applyfunc(trunc)


out = {}
# (1) ball in a space of constant curvature 1/a^2 (G_00 = 3/a^2 for a time-symmetric slice)
k, l = sp.symbols("k l", positive=True); q = sp.symbols("q")                                      # k=1/a^2; radius r=l(1+q k l^2)
r = l * (1 + q * k * l**2); V = 4 * sp.pi * (r**3 / 3 - k * r**5 / 15); A = 4 * sp.pi * (r**2 - k * r**4 / 3); f = lambda w: sp.expand(w).coeff(k, 1)
q0 = sp.solve(f(V), q)[0]; out["missing_area_over_l4_G"] = str(sp.simplify(-f(A).subs(q, q0) / (3 * l**4)))
# (2) moving mass, first order in v
v, lam = sp.symbols("v lam"); rho = sp.sqrt((x - v * t)**2 + y**2 + z**2); U = 1 / rho
g = sp.Matrix([[-1 + 2 * e * U, -lam * e * U * v, 0, 0], [-lam * e * U * v, 1 + 2 * e * U, 0, 0], [0, 0, 1 + 2 * e * U, 0], [0, 0, 0, 1 + 2 * e * U]])
_, G = einstein(g, 1); first = lambda w: sp.simplify(sp.series(w.coeff(e, 1), v, 0, 2).removeO().subs(t, 0)); G1 = G.applyfunc(first)
out["moving_G00"] = str(G1[0, 0]); out["moving_G0i"] = [str(sp.factor(G1[0, i])) for i in (1, 2, 3)]; out["moving_Gij_first_order_in_v"] = [str(G1[i, j]) for i in (1, 2, 3) for j in (1, 2, 3) if G1[i, j] != 0]
s = {tuple(sp.solve(G1[0, i], lam)) for i in (1, 2, 3)}; out["shift_coefficient"] = [[str(w) for w in a] for a in s]
# (3) static second order
b, c, dl = sp.symbols("beta gamma delta"); W = 1 / sp.sqrt(x**2 + y**2 + z**2); g = sp.diag(-(1 - 2 * e * W + 2 * b * e**2 * W**2), *[1 + 2 * c * e * W + sp.Rational(3, 2) * dl * e**2 * W**2] * 3)
R, _ = einstein(g, 2); eq = []
for i in range(4):
    for j in range(i, 4):
        for o in (1, 2):
            w = R[i, j].coeff(e, o)
            for P in ((1, 2, 3), (2, -1, 5), (1, 0, 0)): eq.append(sp.simplify(w.subs(dict(zip((x, y, z), P)))))
out["static_solution"] = [{str(a): str(n) for a, n in s.items()} for s in sp.solve([w for w in eq if w != 0], [b, c, dl], dict=True)]
# (4) exact point mass in isotropic coordinates
u = sp.symbols("u"); N, psi = (1 - u / 2) / (1 + u / 2), 1 + u / 2; out["events_times_c"] = str(sp.factor(N * psi**6 * N / psi**2)); out["light_speed_series"] = str(sp.series(N / psi**2, u, 0, 4)); out["light_speed_log_series"] = str(sp.series(sp.log(N / psi**2), u, 0, 4))
# (5) ripples exp(i(kz-wt)): null space of the balance for all travellers, minus the four changes of coordinates
rank = {}
for w0 in (1., .7, 1.3, 0.):
    K = np.array([-w0, 0, 0, 1.]); eta = np.diag([-1., 1, 1, 1]); I = [(a, b) for a in range(4) for b in range(a, 4)]; M = []
    for a, b_ in I:
        h = np.zeros((4, 4)); h[a, b_] = h[b_, a] = 1; Ku = eta @ K; hu = h @ Ku; tr = np.trace(eta @ h); k2 = K @ Ku; Ric = -.5 * (np.outer(K, hu) + np.outer(hu, K) - k2 * h - np.outer(K, K) * tr) * -1; Ric = .5 * (np.outer(K, hu) + np.outer(hu, K) - k2 * h - np.outer(K, K) * tr) * -1; S = np.trace(eta @ Ric); M.append((Ric - eta * S / 2).ravel())
    rank[str(w0)] = 10 - int(np.linalg.matrix_rank(np.array(M).T, tol=1e-9)) - 4
out["free_ripples_at_frequency_over_k"] = rank
Gn, C = 6.6743e-11, 299792458.; J, ro = 5.86e33, 6371e3 + 642e3; out["probe_B_mas_per_year"] = dict(static_model=0., rule=float(Gn * J / (2 * C**2 * ro**3) * 3.15576e7 * 180 / np.pi * 3.6e6), measured=37.2, error=7.2)
Pb, ec, m1, m2, Ts = .322997448918 * 86400, .6171340, 1.438, 1.390, 4.925490947e-6; fe = (1 + 73 / 24 * ec**2 + 37 / 96 * ec**4) / (1 - ec**2)**3.5
out["pulsar_Pdot"] = dict(static_model=0., rule=float(-192 * np.pi / 5 * Ts**(5 / 3) * (Pb / 2 / np.pi)**(-5 / 3) * fe * m1 * m2 / (m1 + m2)**(1 / 3)), measured=-2.398e-12, error=.004e-12)
out["mercury_arcsec_per_century"] = {n: float(6 * np.pi * Gn * 1.98847e30 / (C**2 * 5.790905e10 * (1 - .205630**2)) * w * 100 * 365.25 / 87.9691 * 206264.806) for n, w in (("amount_rule", 4 / 3), ("rule", 1.))}
json.dump(out, open("data/toe_pass13125_balance.json", "w"), indent=1)
for a, n in out.items(): print(a, n)
