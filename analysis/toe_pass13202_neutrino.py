"""Pass 13202 G: neutrino masses from a tiny step along the one direction that part A found.  class N: the step gives a fixed 3 x 3 matrix y (L x N) times its size.
 the value of one right handed partner, direction n in the space of the three N, pairs N.n with the B-L force partner; that N becomes heavy and one combination of the neutrinos stays (almost) massless.
 left: two Dirac masses, singular values of y restricted to the two other N.   compared: m2/m3 and the three mixing angles against the charged leptons (trial metric, orthonormal families).  control: random complex matrices."""
import json
import numpy as np
import scipy.linalg as sl
import toe_pass13200_class as C
import toe_pass13200_slope as Z
import toe_pass13202_tangent as A
DATA = dict(ratio=(7.49e-5 / 2.513e-3) ** .5, s12=.308, s23=.47, s13=.0222)
def matrices(seed, eps=.03, K=None):
    c, q = A.setup(seed, C.FIVE, {C.SMALL: eps}); ok, par, o = A.tangent(c, q); n = o["neutrino"]; v = n.reshape(len(n), -1); w = np.linalg.svd(v)[2][0].conj().reshape(3, 3).conj()
    # A.tangent returns p . T . q with p a basis of massless L (all three): go back to the fixed orthonormal basis of L
    ix, R = Z.rel(c, q, Z.HH + 2 * Z.SH); lam = np.linalg.svd(R)[2][-1].conj(); T = lambda x, y, l, i: np.array([[l[i[Z.add(a, b)]] for b in Z.BAS[y]] for a in Z.BAS[x]]); Q = Z.quotient(c); u = np.linalg.svd(Q["L"].T @ T("L", "N", lam, ix) @ Q["N"])[0]; y = u @ w
    i2, R2 = Z.rel(c, q, -Z.HH + 2 * Z.SH); l2 = np.linalg.svd(R2)[2][-1].conj(); e = np.linalg.svd(Q["L"].T @ T("L", "e", l2, i2) @ Q["e"]); u_up = np.linalg.svd(o["up"].reshape(len(ok.T), -1), compute_uv=False)[0]; return y, e[0], float(u_up / np.linalg.svd(v, compute_uv=False)[0])
def observables(y, Ue, n):
    N = sl.null_space(n.conj()[None, :]); U, s, _ = np.linalg.svd(y @ N.conj()); V = Ue[:, ::-1].conj().T @ U[:, [2, 1, 0]]; p = abs(V) ** 2; s13 = p[0, 2]; return [s[1] / s[0], p[0, 1] / (1 - s13), p[1, 2] / (1 - s13), s13]
if __name__ == "__main__":
    g = np.random.default_rng(5); rn = lambda *s: g.normal(size=s) + 1j * g.normal(size=s); O, S, X = [], [], []
    for s in range(40, 100):
        y, U, r = matrices(s); S.append(np.linalg.svd(y, compute_uv=False)); X.append(r)
        for _ in range(20): n = rn(3); O.append(observables(y, U, n / np.linalg.norm(n)))
    O = np.array(O); S = np.array(S); k = np.array([observables(rn(3, 3), np.linalg.qr(rn(3, 3))[0], (lambda n: n / np.linalg.norm(n))(rn(3))) for _ in range(4000)]); q = lambda v: np.percentile(v, [10, 50, 90], axis=0).round(4).tolist(); near = lambda v: float((abs(np.log(v[:, 0] / DATA["ratio"])) < np.log(2)).mean())
    o = dict(data=DATA, names=["m2/m3", "sin2 12", "sin2 23", "sin2 13"], singular=q(S / S[:, :1]), charm_over_neutrino=q(np.array(X)), result=q(O), control=q(k), ratio_within_2=[near(O), near(k)], size_for_05_eV=float(.05e-9 / 174)); print(json.dumps(o, indent=0).replace("\n", " ")); json.dump(o, open("../data/toe_pass13202_neutrino.json", "w"), indent=1)
