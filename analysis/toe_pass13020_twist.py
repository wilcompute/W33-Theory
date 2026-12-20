"""Pass 13020, part 1.  Which field can twist the light?
 (a) A scalar s couples to G G~ and B B~ with d/ds arg det M over all charged fermions.  For the fields of the flavour model (S, mu, arrow size, arrow direction) the partner matrices stay Hermitian, so the derivative is zero: checked with the fitted partner matrix; non-Hermitian controls do not vanish.
 (b) A parity-odd singlet phi: couplings allowed by SO(10) and parity; shift of theta if it sees gluons;  (c) operator phi Tr(Sigma F) Tr(Sigma F~): which gauge fields does it see.
 (d) growth needed from the vacuum before reheating: h/s = 4.6e-7 ; (e) visibility of the relic field in blazar halos."""
import json, math, os
import numpy as np
from toe_pass13017_theta import fitted, ROOT
from toe_pass13013_so10 import dirs, AB
import sys; sys.path.insert(0, os.path.join(ROOT, "research", "flavour_check")); import independent as I
def full(M, x, v, vp): Z = np.zeros((3, 3)); return np.block([[Z, x * v * np.eye(3)], [x * vp * np.eye(3), M]])
def darg():
    S, MD, xu, xd, v = fitted("1e12"); n = np.abs(MD).max(); rng = np.random.default_rng(0); out = {}; inv = np.linalg.inv(MD / n); a = np.array([MD[1, 2], MD[2, 0], MD[0, 1]]).imag / n
    d = lambda Z: abs(np.trace(inv @ Z).imag) / np.abs(inv @ Z).max()     # heavy partners only: at T = 3e5 GeV they are integrated out and the light quarks are massless.  (The full 6x6 determinant is -x^2 v v' for ANY partner matrix.)
    out["arrow size"] = d(1j * I.cross(a)); out["arrow direction"] = d(1j * I.cross(rng.normal(size=3))); out["S"] = d(np.diag(rng.normal(size=3)).astype(complex)); out["symmetric arrow"] = d(I.circ(a).astype(complex)); out["control: i times identity (not Hermitian)"] = d(1j * np.eye(3)); out["control: i S"] = d(1j * np.diag(rng.normal(size=3))); return {k: float(v) for k, v in out.items()}
def sees():
    S45, S54 = dirs(); G = []
    for i, j in AB: g = np.zeros((10, 10), complex); g[i, j], g[j, i] = -1j, 1j; G.append(g)
    c = np.array([np.trace(S45 @ g).real for g in G]); colour = [k for k, (i, j) in enumerate(AB) if j < 6]; weak = [k for k, (i, j) in enumerate(AB) if i >= 6]; bl = [k for k, (i, j) in enumerate(AB) if j < 6 and j == i + 1 and i % 2 == 0]; w = c[bl]; return dict(weak=float(np.abs(c[weak]).max()), along_BL=float(abs(w.sum()) / (np.linalg.norm(w) * math.sqrt(3))), other=float(np.abs(np.delete(c, bl)).max()))
def growth(m, TR, hs=4.62e-7): Mp = 2.435e18; hv = m**3 * 1e-3; need = hs * (4 / 3) * 3 * m * m * Mp * Mp / TR; return dict(m=m, T_R=TR, log_gain=math.log(need / hv), xi=math.log(need / hv) / (2 * math.pi), dphi_over_f=math.log(need / hv) / (2 * math.pi) * 2 * math.pi * 90 * 2)
if __name__ == "__main__":
    O = dict(darg=darg(), sees=sees(), growth=[growth(m, 3e5) for m in (1e5, 1e7, 1e9, 1e13)]); b, l = 9.5e-18, 1.9e-3; O["blazar"] = dict(B=b, lam_pc=l, effective=b * math.sqrt(l / 1e6), limit=1e-16); O["theta"] = dict(note="phi/f < 1e-10 if it sees gluons"); print(json.dumps(O, indent=1)); json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13020_twist.json"), "w"), indent=1)
