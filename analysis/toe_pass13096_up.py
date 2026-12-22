"""Pass 13096: up-quark masses without an up-type partner.  W = tr(Q lambda Q^c) + det(lambda), family indices suppressed (all from the 27^3 form).
<S> = lambda^3_3, <H_L> = lambda^2_3 = v, <H_R> = lambda^3_2 = v'.  Solve for the bidoublet and read off all masses exactly."""
import json, os
import numpy as np, sympy as sp
v, w, S, y, k = sp.symbols("v w S y k", positive=True)
L = sp.Matrix(3, 3, sp.symbols("l1:4(1:4)")); f = sp.symbols("f11 f12 f21 f22")
def result():
    vev = {L[2, 2]: S, L[1, 2]: v, L[2, 1]: w, L[0, 2]: 0, L[2, 0]: 0, L[0, 0]: f[0], L[0, 1]: f[1], L[1, 0]: f[2], L[1, 1]: f[3]}
    # soft/supersymmetric bidoublet potential |dW/dphi|^2 vanishes at the induced value (W = k det lambda)
    W = k * L.det(); F = [sp.diff(W, L[i, j]).subs(vev) for i in (0, 1) for j in (0, 1)]; sol = sp.solve(F, f, dict=True)[0]
    ph = sp.Matrix(2, 2, [sol[x] for x in f])
    up = y * ph[0, 0]; dn = y * sp.Matrix([[ph[1, 1], v], [w, S]])       # (d, D) x (d^c, D^c)
    return ph, up, dn
def broken():
    # heavy soft masses m^2 |phi|^2 plus the soft trilinear A k det(lambda) + h.c.: linear source for phi
    m, A = sp.symbols("m A", positive=True); src = A * k * L.subs({L[2, 2]: S, L[1, 2]: v, L[2, 1]: w, L[0, 2]: 0, L[2, 0]: 0}).det()
    V = m**2 * sum(L[i, j]**2 for i in (0, 1) for j in (0, 1)) - 2 * src.subs(S, 0)      # leading order in 1/m^2, S-dependent mixing dropped
    s = sp.solve([sp.diff(V, L[i, j]) for i in (0, 1) for j in (0, 1)], [L[i, j] for i in (0, 1) for j in (0, 1)], dict=True)[0]; return sp.simplify(s[L[0, 0]]), sp.simplify(s[L[1, 1]])
def running(vp=1e12, nb=1, Ds=(), Dels=(), mu=3e16, A=(0, 0, 0)):
    """one loop above v' without any 45: left-right with nb scalar bidoublets, partners D (10 components) and Delta"""
    l = np.log(mu / vp) / (2 * np.pi); Y, a2, a3 = A; Y += (19 / 6 - 3) * l - nb * (2 / 3) * l; a2 += 19 / 6 * l - nb * l / 3; a3 += 7 * l
    for m in Ds: x = max(0, np.log(mu / m)) / (2 * np.pi); Y -= 4 / 9 * x; a3 -= 2 / 3 * x
    for m in Dels: x = max(0, np.log(mu / m)) / (2 * np.pi); Y -= 2 / 3 * x; a2 -= 2 / 3 * x
    return np.array([Y, a2, a3])
if __name__ == "__main__":
    ph, up, dn = result(); print("bidoublet", ph, "| up", up, "| det down", sp.factor(dn.det()), "-> m_d m_D"); print("with a soft trilinear: phi_11, phi_22 =", broken())
    R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); J = json.load(open(os.path.join(R, "research/flavour_check/join_couplings.json")))
    gp2 = (.534498 * .6**.5)**2; A0 = (4 * np.pi / gp2, 4 * np.pi / .55157**2, 4 * np.pi / .6052**2); O = []
    X, LQ, g = np.array([26 / 3, 6, 4]), np.array([8 / 3, 0, 1]), np.array([5 / 3, 1, 1])
    for nb in (0, 1, 2, 3):
        for mu in (1e15, 1e16, 3e16):
            A = running(nb=nb, Ds=J["MD"], Dels=J["MDelta"], mu=mu, A=A0); c = 12 * np.pi
            s = np.linalg.solve(np.c_[g, -21 * X / c, -21 * LQ / c], A + (X + LQ) / c); O.append(dict(nb=nb, mu=mu, inv=[float(.6 * A[0]), float(A[1]), float(A[2])], alpha_inv=float(s[0]), M_X=float(mu * np.exp(-s[1])), M_LQ=float(mu * np.exp(-s[2]))))
            print({q: (np.round(z, 1).tolist() if q == "inv" else float("%.2g" % z)) for q, z in O[-1].items()})
    json.dump(O, open(os.path.join(R, "data", "toe_pass13096_up.json"), "w"), indent=1)
