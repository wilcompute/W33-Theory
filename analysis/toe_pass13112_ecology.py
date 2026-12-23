"""Pass 13112, separate idea: one-loop running of Yukawa couplings as an ecology.  x_i = y_i^2, tau = -ln mu/(16 pi^2) (towards low energy): dx_i/dtau = x_i (R(tau) - sum_j a_ij x_j), a Lotka-Volterra competition whose resource R comes from the gauge couplings.
Family-blind gauge charges give the same R, a_ii = own + shared, a_ij = shared.  Competitive exclusion (one family survives) needs own < 0.  d ln(y_i/y_k)/d ln mu = own (y_i^2 - y_k^2)/(32 pi^2).
Dirac fermion in representation R coupled to a real scalar in the adjoint: own/2 = legs C_R + vertex 2 (C_R - C_A/2) = 3 C_R - C_A."""
import json, os
from fractions import Fraction as F
import numpy as np
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__))
def casimirs(n=12):
    """(group, smallest nontrivial C_R, C_A), long roots of length^2 2"""
    A = [("SU(%d)" % k, F(k * k - 1, 2 * k), F(k)) for k in range(2, n)]; C = [("Sp(%d)" % (2 * k), F(2 * k + 1, 4), F(k + 1)) for k in range(2, n)]
    # SO(N): vector (N-1)/2, spinor N(N-1)/16, adjoint N-2
    B = [("SO(%d)" % k, min(F(k - 1, 2), F(k * (k - 1), 16)), F(k - 2)) for k in range(7, 2 * n)]
    return A + B + C + [("G2", F(2), F(4)), ("F4", F(6), F(9)), ("E6", F(26, 3), F(12)), ("E7", F(57, 4), F(18)), ("E8", F(30), F(30))]
def flow(x0, own, shared, t1=.25, r=16.):
    f = lambda t, x: x * (r - own * x - shared * x.sum()); s = solve_ivp(f, (0, t1), x0, rtol=1e-10, atol=1e-14, method="LSODA"); assert s.success; return s.y[:, -1]
if __name__ == "__main__":
    T = [(g, a, b, 3 * a - b) for g, a, b in casimirs()]; m = min(T, key=lambda z: z[3]); q = min(T, key=lambda z: z[1] / z[2]); print("smallest own/2:", m[0], m[3], "| smallest C_R/C_A:", q[0], q[1] / q[2], "| all positive", all(z[3] > 0 for z in T))
    # standard model up quarks: beta(y_i) = y_i (3/2 y_i^2 + 3 sum y^2 - 8 g3^2): own 3, shared 6
    x0 = np.array([1.2, 1e-2, 1e-4]); sm = flow(x0, 3, 6, 2.); lng = flow(x0, 3, 6, 40.); ex = flow(x0, -3, 6 + 6, 2.); print("SM signs, short", sm, "long", lng, "reversed sign", ex)
    # size of the effect over the real desert: ln mu from 1e16 to 1e12 and to 1e3 GeV with y_t = 0.45..1
    g = [(y, 3 * y * y / (32 * np.pi**2) * np.log(1e16 / 1e3)) for y in (.45, .7, 1.)]; print("change of ln(y_t/y_c) for constant y_t", g)
    json.dump(dict(min_own=[m[0], str(m[3])], min_ratio=[q[0], str(q[1] / q[2])], all_positive=all(z[3] > 0 for z in T), sm_long=lng.tolist(), reversed=ex.tolist(), change=g), open(os.path.join(HERE, "..", "data", "toe_pass13112_ecology.json"), "w"), indent=1)
