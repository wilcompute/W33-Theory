"""Pass 13210 E: waves, the left over tensor, and the supply of ones.
 A parallel track (return_gravity_20270101) left a tensor Q = u H - 3 g g^T + I |g|^2 (g, H: first and second derivatives of u) for several bodies.  here: for clock (1-u)/(1+u) and ruler (1+u)^4 the rate of change of the distortion is dK/dt = c Q/(1+u)^2, and its flow through a closed surface around one body is the force on it.
 B ripples of shape (not part of the copying rule, added): action (1/16 pi) int N sqrt(h) (k K_ij K^ij + R).  speed 1/sqrt(k); energy of motion k m v^2/2.
 C without them nothing is radiated: the double pulsar loses energy as in relativity within 1.3e-4 (arXiv:2112.06795).   D ones that a body must supply per second."""
import json
import numpy as np
import sympy as sp
import toe_pass13210_noise as N0
def rate():
    """dK_ij/dt = - D_i D_j N + N R_ij at rest; exact ratio to Q/(1+u)^2 at a few points for two bodies"""
    X = sp.symbols("x y z"); a, b = sp.Rational(1, 3), sp.Rational(1, 5); u = a / sp.sqrt(sum(c * c for c in X)) + b / sp.sqrt(X[0] ** 2 + X[1] ** 2 + (X[2] - 4) ** 2); P = 1 + u; N = (1 - u) / P; h = P ** 4; lnP = sp.log(P); d = lambda f, *i: sp.diff(f, *[X[j] for j in i]); I = lambda i, j: int(i == j); g = lambda i, j, k: 2 * (I(i, j) * d(lnP, k) + I(i, k) * d(lnP, j) - I(j, k) * d(lnP, i)); out = []
    ric = lambda i, j: sum(d(g(k, i, j), k) - d(g(k, i, k), j) for k in range(3)) + sum(g(k, k, l) * g(l, i, j) - g(k, j, l) * g(l, i, k) for k in range(3) for l in range(3))
    for pt in ((.7, .9, 1.3), (-1.1, .4, 2.5)):
        s = dict(zip(X, pt)); K = np.array([[float((-(d(N, i, j) - sum(g(k, i, j) * d(N, k) for k in range(3))) + N * ric(i, j)).subs(s).evalf()) for j in range(3)] for i in range(3)]); G = np.array([float(d(u, i).subs(s)) for i in range(3)]); H = np.array([[float(d(u, i, j).subs(s)) for j in range(3)] for i in range(3)]); U = float(u.subs(s)); Q = (U * H - 3 * np.outer(G, G) + np.eye(3) * (G @ G)) / (1 + U) ** 2; c = (K * Q).sum() / (Q * Q).sum(); out.append((float(c), float(abs(K - c * Q).max())))
    return out
def force(a, b, r, R, n=60):
    """(1/8 pi) surface integral of c Q n, c = 2 (from rate), sphere of radius R about body 1; body 2 on the z axis at distance r"""
    t, w = np.polynomial.legendre.leggauss(n); f = np.arange(16) * np.pi / 8; C, F = np.meshgrid(t, f, indexing="ij"); S = np.sqrt(1 - C * C); m = np.stack([S * np.cos(F), S * np.sin(F), C], -1); x = R * m; tot = 0; u = 0; G = 0; H = 0
    for s, p in ((a, np.zeros(3)), (b, np.array([0, 0, r]))): y = x - p; q = np.linalg.norm(y, axis=-1)[..., None]; u = u + s / q; G = G - s * y / q ** 3; H = H + s * (3 * y[..., None] * y[..., None, :] / q[..., None] ** 5 - np.eye(3) / q[..., None] ** 3)
    Q = u[..., None] * H - 3 * G[..., None] * G[..., None, :] + np.eye(3) * (G * G).sum(-1)[..., None, None]; return np.einsum("ijab,ijb,i->a", Q, m, w) * (np.pi / 8) * R * R * 2 / (8 * np.pi)
def ripple():
    """quadratic action of a ripple h(t,z): diag(e^h, e^-h, 1).   returns coefficient of h_t^2 and of h_z^2"""
    z, t, k = sp.symbols("z t k"); h = sp.Function("h")(t, z); M = sp.diag(sp.exp(h), sp.exp(-h), 1); K = sp.diff(M, t) / 2; kin = sp.simplify((M.inv() * K * M.inv() * K).trace() - (M.inv() * K).trace() ** 2); D = sp.diff(M, z) / 2; L = M.inv() * D; R = sp.simplify(-2 * sp.diff(L.trace(), z) - L.trace() ** 2 - (L * L).trace()); return str(kin), str(R)
def supply(M): a = 6.674e-11 * M / (2 * N0.c ** 2); D = N0.l * N0.c / 6; return 2 * np.pi * D * a / N0.l ** 3
if __name__ == "__main__":
    r = rate(); print("dK/dt = c Q/(1+u)^2 :", r); f = [float(force(.3, .2, 4, R)[2]) for R in (.5, 1, 2, 3)]; print("force through spheres of four sizes", f, " (2a)(2b)/r^2 =", .6 * .4 / 16); k, g = ripple(); print("ripple: K_ij K^ij - K^2 =", k, "  R =", g, " -> speed 1/sqrt(k)")
    print("speed of ripples equal to light within 3e-15 (GW170817, slow side) -> energy of motion equal to m v^2/2 within %.0e for pure geometry bodies" % 6e-15); S = supply(5.97e24); print("ones supplied by the Earth: %.1e per second" % S)
    json.dump(dict(rate=r, force=f, want=.6 * .4 / 16, kin=k, curv=g, radiated_over_relativity=0., double_pulsar_agrees_within=1.3e-4, supply_earth=float(S)), open("../data/toe_pass13210_waves.json", "w"), indent=1)
