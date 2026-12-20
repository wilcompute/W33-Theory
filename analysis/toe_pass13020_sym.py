"""Pass 13020, part 2.  The arrow as the cubic coupling of ten-dimensional super Yang-Mills.
 On three complex extra dimensions the gauge multiplet of E8 gives chiral fields Phi_i (i = 1,2,3) and W = g/(3!) eps_ijk Tr Phi_i [Phi_j, Phi_k].  With <Phi_k> = a_k Sigma (Sigma = B-L generator in SO(10)) the mass matrix of every multiplet R in Phi is
      M_ij = g eps_ijk a_k  R(Sigma) :   antisymmetric in family, B-L charge in gauge space.
 Checks with explicit matrices: (a) weights on 10: D 1, lepton doublet 0; on 45: U 1, Q 1/2, T, S0, gluon partners 0 = table of arXiv:2506.20708 for a 45 vacuum;  (b) the same coupling g for 10 and 45 (the fit of Pass 13014 allows equal strength);
 (c) the mass term is symmetric under exchange of identical fields (statistics);  (d) what the cubic coupling does NOT give: symmetric S, blind mass, family-diagonal coupling x."""
import json, math, os
import numpy as np
from toe_pass13013_so10 import dirs, AB, AX, ROOT
def main():
    S45, S54 = dirs(); w10 = np.abs(np.linalg.eigvalsh(S45)); G = []
    for i, j in AB: g = np.zeros((10, 10), complex); g[i, j], g[j, i] = -1j, 1j; G.append(g / math.sqrt(2))
    F = np.array([g.conj().ravel() for g in G]); ad = np.array([F @ (S45 @ g - g @ S45).ravel() for g in G]).T; w45 = np.round(np.abs(np.linalg.eigvalsh(ad)), 6); a = np.array([.3, -.7, .2]); M10 = np.kron(AX(a), S45); M45 = np.kron(AX(a), ad); sym = lambda M: float(np.abs(M - M.T).max()); from collections import Counter
    r = dict(on10=dict(Counter(np.round(w10, 6).tolist())), on45=dict(Counter(w45.tolist())), sym10=sym(M10), sym45=sym(M45)); eps_x = np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 0.]]); r["x from the cubic, Higgs in plane 3: singular values"] = np.linalg.svd(eps_x)[1].tolist(); s = np.random.default_rng(0).normal(size=(3, 3)); r["overlap of eps_ijk a_k with symmetric matrices"] = float(abs(np.trace(AX(a) @ (s + s.T)))); return r
if __name__ == "__main__": r = main(); print(json.dumps(r, indent=1)); json.dump(r, open(os.path.join(ROOT, "data", "toe_pass13020_sym.json"), "w"), indent=1)
