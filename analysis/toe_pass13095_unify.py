"""Pass 13095: ordinary unification of the flavour model (no link targets).  Vector thresholds of Spin(10) -> left-right, MS-bar matching
A_low = A_high - T (1 + 21 ln(mu/M)) / (12 pi); indices from matter.md of 4b23c11ef."""
import json, os, sys
import numpy as np
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); C = os.path.join(R, "research", "flavour_check"); sys.path.insert(0, C); cwd = os.getcwd(); os.chdir(C)
import join_couplings as J; os.chdir(cwd)
X, LQ, g = np.array([26 / 3, 6, 4]), np.array([8 / 3, 0, 1]), np.array([5 / 3, 1, 1])
def solve(mu, dA=(0, 0, 0)):
    A = np.array(J.inv(mu)) + dA; k = 12 * np.pi; s = np.linalg.solve(np.c_[g, -21 * X / k, -21 * LQ / k], A + (X + LQ) / k)
    return s[0], mu * np.exp(-s[1]), mu * np.exp(-s[2])
tau = lambda M, a: 2e35 * (M / 6.7e15)**4 * (a / 45)**2     # years, scaled from the couplings paper
if __name__ == "__main__":
    O = []
    for mu in (1e16, 3e16, 1e17):
        a, mx, ml = solve(mu); O.append(dict(mu=mu, inv=list(J.inv(mu)), alpha_inv=a, M_X=mx, M_LQ=ml, tau=tau(mx, a))); print({k: (np.round(v, 2).tolist() if k == "inv" else float("%.3g" % v)) for k, v in O[-1].items()})
    e = [solve(3e16, d) for d in 1.0 * np.eye(3)]; print("shift each inverse coupling by 1:", [["%.3g" % x for x in q] for q in e])
    json.dump(O, open(os.path.join(R, "data", "toe_pass13095_unify.json"), "w"), indent=1)
