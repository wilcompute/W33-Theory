"""Pass 13186 F: one field for the families?  S^abc, symmetric: ten members = a plane cubic curve.  at rest under the family force (S S* proportional to 1) a cubic has the form x^3 + y^3 + z^3 + 6 m xyz (Hesse).
 (1) masses of the ten neutral particles n from the quartic invariant: n n S S part of the Aronhold invariant.  (2) family mass tables Y_fg = S_fgh H_h: fit of 6 quark masses and 4 mixing numbers near 1e16 GeV."""
import itertools, json, sys
import numpy as np
from scipy.optimize import least_squares
E = np.zeros((3, 3, 3)); [E.__setitem__(p, np.linalg.det(np.eye(3)[list(p)])) for p in itertools.permutations(range(3))]
B = []
for c in itertools.combinations_with_replacement(range(3), 3): v = np.zeros((3, 3, 3)); [v.__setitem__(p, 1.) for p in set(itertools.permutations(c))]; B.append(v / np.linalg.norm(v))
B = np.array(B); hesse = lambda m: sum(np.einsum("a,b,c->abc", *[np.eye(3)[i]] * 3) for i in range(3)) + m * abs(E)
I4 = lambda a, b, c, d: np.einsum("ijk,lmn,opq,rst,ilo,jmr,kps,nqt->", a, b, c, d, E, E, E, E, optimize=True)
def ten(m):
    S = hesse(m).astype(complex); M = np.array([[sum(I4(*p) for p in set_perm(x, y, S)) for y in B] for x in B]); return np.linalg.svd((M + M.T) / 2, compute_uv=False)
def set_perm(x, y, S): return [(x, y, S, S), (x, S, y, S), (x, S, S, y), (S, x, y, S), (S, x, S, y), (S, S, x, y)]
OBS = np.array([np.log(7e-6 / 1), np.log(3.6e-3), np.log(1.0e-3), np.log(1.9e-2), .2250, .0369, .0032, 1.14])   # m_u/m_t m_c/m_t m_d/m_b m_s/m_b V_us V_cb V_ub phase (rounded, high scale)
SIG = np.array([.3, .1, .15, .1, .003, .002, .0003, .1])
def obs(z):
    m = z[0] + 1j * z[1]; h = [(z[2 + 6 * k:5 + 6 * k] + 1j * z[5 + 6 * k:8 + 6 * k]) for k in (0, 1)]; Y = [np.einsum("abc,c->ab", hesse(m), x / np.linalg.norm(x)) for x in h]; U = [np.linalg.svd(y) for y in Y]; s = [u[1][::-1] / u[1][0] for u in U]; V = U[0][0][:, ::-1].conj().T @ U[1][0][:, ::-1]; g = np.angle(-V[0, 0] * np.conj(V[0, 2]) / (V[1, 0] * np.conj(V[1, 2]))); return np.array([np.log(s[0][0] + 1e-30), np.log(s[0][1] + 1e-30), np.log(s[1][0] + 1e-30), np.log(s[1][1] + 1e-30), abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2]), abs(g)])
if __name__ == "__main__":
    o = dict(ten={str(m): ten(m).tolist() for m in (0., .1, .3, 1.)}); best = []; import time; t = time.time(); k = 0
    while time.time() - t < 45:
        r = np.random.default_rng(k); k += 1; z = r.normal(size=14) * np.r_[10 ** r.uniform(-4, 0, 2), 10 ** r.uniform(-3, 0, 12)]; s = least_squares(lambda y: (obs(y) - OBS) / SIG, z, method="trf", x_scale="jac", max_nfev=300); best.append((float(2 * s.cost), s.x.tolist()))
    best.sort(key=lambda x: x[0]); o["fit"] = dict(starts=k, chi2=[b[0] for b in best[:5]], best=best[0][1], values=obs(np.array(best[0][1])).tolist(), wanted=OBS.tolist()); print({m: int((np.array(v) > 1e-9).sum()) for m, v in o["ten"].items()}, o["fit"]["starts"], o["fit"]["chi2"], np.round(o["fit"]["values"], 4), np.round(OBS, 4), abs(complex(*best[0][1][:2]))); json.dump(o, open("../data/toe_pass13186_cubic.json", "w"), indent=1)
