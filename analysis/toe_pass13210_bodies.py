"""Pass 13210 A, B: gravity of a world that only copies.   known start (parallel track, return_gravity_20270101, clock_covariance_20270102): agreement chance q = (1+u)/2, clock N = p/q, ruler (2q)^2, u harmonic -> one Schwarzschild mass.
 here u is the field of a copying world: a perfect memory (a ball that never changes its bit) gives q = (1+h)/2, h = chance that the line of ancestors of a site ends on the ball (rest of the world: half and half).  h = 1 on the ball: N = 0 there.
 A two still bodies.  a body broadcasts until its bit is confirmed.  attempts per confirmation = 1/q.  strength alpha_i = m_i/(2 q_i) = m_i/(1+u_i).  total mass = alpha_1 + alpha_2 (what is seen from far away).
 control: rigid balls with the bit fixed on a fixed coordinate radius (capacity of two balls).
 B a moving body.  it carries the nearby sites with it (shift beta = v on the ball, 0 far away) and the sites in between are distorted as little as possible, measured with local clocks and rulers:
   minimise  int psi^6/N |L beta|^2 ,  L = traceless shear.   nothing else put in.   far field expected by relativity: beta = (m/2r) (7 v + n (n.v))  <->  alpha1 = alpha2 = 0."""
import json
import numpy as np
import sympy as sp
def still():
    m, M, r, a, b = sp.symbols("m M r a b", positive=True); e = sp.symbols("e"); A, B = m, M
    for _ in range(4): A, B = [sp.series(x, e, 0, 4).removeO() for x in (m / (1 + e * B / 2), M / (1 + e * A / 2))]          # e = 1/r
    E = sp.expand(sp.series(A + B, e, 0, 3).removeO()); q1 = a * (1 - b * e) / (1 - a * b * e ** 2); q2 = b * (1 - a * e) / (1 - a * b * e ** 2); R = sp.expand(sp.series((2 * q1 + 2 * q2).subs({a: m / 2, b: M / 2}), e, 0, 3).removeO()); return [sp.factor(E.coeff(e, i)) for i in range(3)], [sp.factor(R.coeff(e, i)) for i in range(3)]
def exact():
    """the moving Schwarzschild mass to first order in v on a slice of constant volume count: does it solve the least distortion equation, and does it conserve the number of sites?"""
    x, y, z = X = sp.symbols("x y z", positive=True); r = sp.sqrt(x * x + y * y + z * z); u = 1 / r; N = (1 - u) / (1 + u); P = 1 + u; f = (r + 1 + 1 / r) * x / r; be = [(1 if i == 0 else 0) - N ** 2 / P ** 4 * sp.diff(f, c) for i, c in enumerate(X)]; d = sum(sp.diff(be[i], X[i]) for i in range(3)); L = [[sp.diff(be[i], X[j]) + sp.diff(be[j], X[i]) - (sp.Rational(2, 3) * d if i == j else 0) for j in range(3)] for i in range(3)]; W = P ** 6 / N; pt = {x: sp.Rational(7, 5), y: sp.Rational(3, 2), z: sp.Rational(2, 3)}; mom = [abs(sp.N(sum(sp.diff(W * L[i][j], X[j]) for j in range(3)).subs(pt), 30)) for i in range(3)]; cells = abs(sp.N((sum(sp.diff(P ** 6 * (be[i] - (1 if i == 0 else 0)), X[i]) for i in range(3))).subs(pt), 30)); return float(max(mom)), float(cells)
def drag(n, power=(6, 1), two=2):
    """least distortion: beta = A(s) v + B(s) n (n.v), s = a/r in (0,1), A(1) = 1, B(1) = 0, both 0 at s = 0.   weight (1+s)^(power[0]) / N^(power[1]).   returns far coefficients of a/r (relativity: 7 and 1), and the mass of motion"""
    g, w = np.polynomial.legendre.leggauss(200); s = (g + 1) / 2; w = w / 2; r = 1 / s; c, wc = np.polynomial.legendre.leggauss(8); k = np.arange(1, n + 1); W = (1 + s) ** power[0] / ((1 - s) / (1 + s)) ** power[1]; N = len(k)
    V = np.polynomial.legendre.legvander(g, n - 1); dV = np.stack([np.polynomial.legendre.legval(g, np.polynomial.legendre.legder(np.eye(n)[i])) * 2 if i else 0 * g for i in range(n)], 1); f = s[:, None] * V; df = -s[:, None] ** 2 * (V + s[:, None] * dV); k0 = (-1.) ** np.arange(n)          # s times Legendre; d/dr = - s^2 d/ds
    Q = np.zeros((2 * N, 2 * N))
    for ct, wt in zip(c, wc):
        nn = np.array([np.sqrt(1 - ct * ct), 0, ct]); v = np.array([0, 0, 1.]); I = np.eye(3); S = lambda T: T + T.T - 2 / 3 * np.trace(T) * I; T1 = S(np.outer(v, nn)); T2 = S(np.outer(nn, nn) * ct); T3 = S((I - np.outer(nn, nn)) * ct + np.outer(nn, v - nn * ct)); D = np.concatenate([df[:, None, :] * T1.reshape(1, 9, 1), df[:, None, :] * T2.reshape(1, 9, 1) + (f * s[:, None])[:, None, :] * T3.reshape(1, 9, 1)], 2); Q += wt * np.einsum("nia,nib,n->ab", D, D, W * w * r ** 4)
    C = np.zeros((2, 2 * N)); C[0, :N] = 1; C[1, N:] = 1; K = np.block([[Q, C.T], [C, np.zeros((2, 2))]]); y = np.linalg.lstsq(K, np.r_[np.zeros(2 * N), 1, 0], rcond=1e-15)[0]; return float(k0 @ y[:N]), float(k0 @ y[N:2 * N]), float(y[:2 * N] @ Q @ y[:2 * N])
def alpha(A, B):
    """far shift beta = (m/2r)(A v + B n n.v) -> g_0i = -( A/2 V + B/2 W ) ;  V + W part fixed by the frame, PPN with gamma = 1: coefficients (7 + a1 - a2)/2 and (1 + a2)/2;  a change of time slice trades V - W, so only the sum counts:  alpha1 = A + B - 8"""
    return A + B - 8
if __name__ == "__main__":
    E, R = still(); print("verified copies:  energy", E); print("rigid balls:      energy", R); print("relativity:       [m1+m2, -m1 m2, m1 m2 (m1+m2)/2]"); mo, ce = exact(); print("moving mass: least distortion equation %.0e, number of sites conserved %.0e" % (mo, ce)); o = []
    for n in (6, 10, 14, 18, 24): d = drag(n); o.append([n, *d]); print("functions", n, "far field %.5f v + %.5f n(n.v)" % d[:2], "alpha1 %.5f" % alpha(*d[:2]), "distortion %.6f" % d[2])
    T = o[-1][3] * 2 * np.pi / 4 / (16 * np.pi) / 2; print("energy of motion (1/16 pi) int N sqrt(h) K_ij K^ij = %.6f m v^2  (relativity: one half)" % T)          # a = m/2, K = L beta/(2N)
    c = {k: drag(24, p) for k, p in {"no clock in the weight": (6, 0), "no ruler in the weight": (0, 1), "plain": (0, 0), "single match ruler": (3, 1)}.items()}; [print("control:", k, "%.3f %.3f alpha1 %.3f" % (v[0], v[1], alpha(*v[:2]))) for k, v in c.items()]; print("no dragging at all: alpha1 -8")
    json.dump(dict(still=[str(x) for x in E], rigid=[str(x) for x in R], exact=[mo, ce], drag=o, motion=T, controls=c), open("../data/toe_pass13210_bodies.json", "w"), indent=1)
