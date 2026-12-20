"""Pass 13007, part 10.  Why the vector sees down quarks and charged leptons but not up quarks: E8 -> E6 x SU(3)_family.
 248 = (78,1)+(1,8)+(27,3)+(27bar,3bar); the bracket of two (27,3) is d_ABC eps_ijk (parallel track, graded_248.py): matter couplings from the E8 cubic are ANTISYMMETRIC in family.
 If the SO(10)-singlet component (27 = 16+10+1) of a family triplet has vacuum value a_k, the mass matrix is d_{1AB} x eps_ijk a_k = (10.10 block) x [a]x.
 Checks with the committed Albert cubic: d_{1AB} vanishes on the 16, is nondegenerate on the 10, and has equal strength for the colour triplet (6Y = +-2) and the lepton doublet (+-3) parts."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); RD = os.path.join(os.path.dirname(HERE), "research", "coherent_pencil_20261218"); sys.path.insert(0, RD); os.chdir(RD)
import itertools, numpy as np
from gauge_intersection import product
from charge_channels import model, spectral
_, N = product(); d = np.zeros((27,) * 3)
for m, v in N.items():
    for p in itertools.permutations(m): d[p] += v
w = np.r_[1, 1, 1, np.full(24, 2.)]; sm, Q = model(); out = {}
# SO(10) singlet = the component annihilated by the SM whose d-block has rank 10
for s in range(3):
    B = d[s]; r = np.linalg.matrix_rank(B); print("diagonal slot", s, "rank of d_1AB", r, "on spinor indices 11..26:", np.linalg.matrix_rank(B[11:, 11:]), "SM invariant:", not np.abs(sm[:, s]).any())
    out[f"rank_{s}"] = int(r)
s = 2; B = d[s] / np.sqrt(np.outer(w, w)); assert not np.abs(d[s][11:]).any(); sv = np.linalg.svd(B, compute_uv=False); print("singular values in normalized basis", np.round(np.unique(np.round(sv, 9)), 6)); out["singular_values"] = sorted(set(np.round(sv, 9).tolist()))
q = np.round(np.linalg.eigvalsh(Q[:11, :11] if np.allclose(Q, Q.conj().T) else (Q[:11, :11] + Q[:11, :11].conj().T) / 2), 6); print("6Y on the first 11:", q)
P = spectral(Q[:11, :11], {0: 1, 2: 3, -2: 3, 3: 2, -3: 2}); D = B[:11, :11]
for a, b in ((2, -2), (3, -3), (2, 3), (2, -3), (2, 2), (3, 3)):
    X = P[a].T @ D @ P[b]; t = np.linalg.svd(X, compute_uv=False); print("charges", a, b, "strengths", np.round(t[t > 1e-9], 6)); out[f"{a},{b}"] = np.round(t[t > 1e-9], 9).tolist()
a = np.array([.3, -.5, .8]); e = np.zeros((3, 3, 3)); e[0, 1, 2] = e[1, 2, 0] = e[2, 0, 1] = 1; e -= e.transpose(0, 2, 1); M = np.kron(D, np.einsum("ijk,k->ij", e, a)); assert np.allclose(M, -M.T) ; out["rank_mass_33x33"] = int(np.linalg.matrix_rank(M)); print("rank of d x [a]x on 11 x 3 states:", out["rank_mass_33x33"], "(20 = 10 x 2: one family stays massless in this term alone)")
json.dump(out, open(os.path.join(os.path.dirname(HERE), "data", "toe_pass13007_e8.json"), "w"), indent=1)
