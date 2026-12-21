"""Pass 13027.  (1) three-plane partners, (2) K as the tetrahedron adjacency, (3) the Z2 Wilson line as the centre of SU(2)_L,
(4) the 3:-1 structure against the existing fits.
(1) G162 = <P,Q,R,D> (Pass 13023) acts on C^3 = tangent space of T^2 x T^2 x T^2 with three identical hexagonal tori by lattice
    automorphisms (permutations and cube-root rotations of each plane), so the three adjoint fermions lambda_i of ten-dimensional
    super-Yang-Mills form a G162 triplet without any flux.  Check lattice preservation, and that the coupling psi(3) lambda(3bar) phi has
    the identity as unique invariant (as for flux partners, Pass 13023).
(2) K = u + v + uv is the adjacency of the Cayley graph of E[2] = F4 with all nonzero elements: the tetrahedron K4.  Spectra of K4,
    K7 (Csaszar skeleton), the Heawood graph (Szilassi skeleton) and K_{3,3,3} (nine-hexagon analogue, Pass 13026).
(3) h = diag(1^6, -1^4) on the 10 lifts to gamma7 gamma8 gamma9 gamma10 on the 16 = SO(4) chirality = centre element of SU(2)_L.
    Signs on every left-right component of 16, 10, 45.
(4) K acting on S gives D : Delta = -1 : 3.  Absorbing the sign of D into mu and a maps it to the fitted form with the lepton arrow sign
    s = -1 (Pass 13022 clebsch_three: chi2 2.69 vs 2.65), and the freed factor c = 3.007 +- 0.023 gives the self term
    eps = (c-3)/(c+1)."""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
from toe_pass13023_clifford import P, Q, R, D, w, invariants
O = {}
# (1)
def preserves_lattice(M):   # entries must be 0 or units of Z[omega] and the matrix monomial
    nz = np.abs(M) > 1e-9; units = [w ** k * s for k in range(3) for s in (1, -1)]
    return bool((nz.sum(0) == 1).all() and (nz.sum(1) == 1).all() and all(any(abs(x - u) < 1e-9 for u in units) for x in M[nz]))
O["planes_lattice_automorphisms"] = {nm: preserves_lattice(M) for nm, M in (("P", P), ("Q", Q), ("R", R), ("D", D))}
O["det"] = {nm: complex(np.round(np.linalg.det(M), 9)) for nm, M in (("P", P), ("Q", Q), ("R", R), ("D", D))}
inv = invariants([("t",), ("b",), ("u",)]); O["psi_lambda_phi_invariants"] = len(inv); O["identity"] = bool(np.allclose(inv[0] / inv[0][0, 0], np.eye(3)))
print("(1)", O["planes_lattice_automorphisms"], O["det"], "invariants", len(inv), "identity", O["identity"])
# (2)
def spec(A): return sorted(np.round(np.linalg.eigvalsh(A), 6).tolist())
K4 = np.ones((4, 4)) - np.eye(4); K7 = np.ones((7, 7)) - np.eye(7)
fano = [frozenset(((z) % 7, (z + 1) % 7, (z + 5) % 7)) for z in range(7)]
H = np.zeros((14, 14))
for j, L in enumerate(fano):
    for p in L: H[p, 7 + j] = H[7 + j, p] = 1
K333 = np.ones((9, 9)); [K333.__setitem__((slice(3 * i, 3 * i + 3), slice(3 * i, 3 * i + 3)), 0) for i in range(3)]
O["spectra"] = {"K4 (tetrahedron, = K on E[2])": spec(K4), "K7 (Csaszar)": spec(K7), "Heawood (Szilassi)": spec(H), "K333 (nine hexagons)": spec(K333)}
for k, v in O["spectra"].items(): print("(2)", k, sorted(set(v)), {x: v.count(x) for x in set(v)})
# (3) explicit Clifford algebra of SO(10): gammas on 2^5, chirality, 16 = +1 eigenspace of gamma11
s = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
def kron(*a):
    out = np.eye(1)
    for x in a: out = np.kron(out, x)
    return out
I2 = np.eye(2); G = []
for k in range(5):
    for m in (0, 1): G.append(kron(*([s[2]] * k + [s[m]] + [I2] * (4 - k))))
G11 = np.eye(32, dtype=complex)
for g in G: G11 = G11 @ g
G11 = G11 * (-1j) ** 5
v16 = np.linalg.eigh((G11 + G11.conj().T) / 2)[1][:, 16:]       # one chirality
h = G[6] @ G[7] @ G[8] @ G[9]                                    # SO(4) part = directions 7..10 (indices 6..9)
c4 = G[6] @ G[7] @ G[8] @ G[9]; hs = v16.conj().T @ h @ v16
O["wilson_on_16"] = sorted(np.round(np.linalg.eigvals(hs).real, 6).tolist())
# SU(2)_L generators inside SO(4): (S78 +- S9,10)/2 style; identify which eigenspace is SU(2)_L doublet by the Casimir of one SU(2)
S = lambda a, b: (G[a] @ G[b] - G[b] @ G[a]) / 4
JL = [(S(6, 7) + S(8, 9)) / 1j, (S(6, 8) - S(7, 9)) / 1j, (S(6, 9) + S(7, 8)) / 1j]
JL = [v16.conj().T @ J @ v16 / 2 for J in JL]; Cas = sum(J @ J for J in JL)
wl, U = np.linalg.eigh((hs + hs.conj().T) / 2)
O["wilson_vs_SU2_casimir"] = {f"{x:+.0f}": sorted(set(np.round(np.diag(U[:, wl > 0 if x > 0 else wl < 0].conj().T @ Cas @ U[:, wl > 0 if x > 0 else wl < 0]).real, 4).tolist())) for x in (1, -1)}
print("(3) Wilson line on 16 eigenvalues", sorted(set(O["wilson_on_16"])), " SU(2) Casimir on each eigenspace", O["wilson_vs_SU2_casimir"])
LR = {"16": {"q (3,2,1)": -1, "l (1,2,1)": -1, "u^c,d^c (3b,1,2)": +1, "e^c,nu^c (1,1,2)": +1},
      "10": {"D (3,1,1)+(3b,1,1)": +1, "Delta (1,2,2)": -1},
      "45": {"(15,1,1) incl. U-type leptoquark, gluons": +1, "(1,3,1)": +1, "(1,1,3)": +1, "(6,2,2) incl. Q partner": -1}}
O["wilson_signs_exp(2 pi i T3L)"] = LR
# (4)
c, sc = 3.007, 0.023; eps = (c - 3) / (c + 1); seps = sc * 4 / (c + 1) ** 2
import json as _j
cl = _j.load(open(os.path.join(ROOT, "research", "flavour_check", "clebsch_three.json")))
O["refit"] = dict(chi2_s_plus=cl["c=3.0,s=1.0"], chi2_s_minus_equiv_K=cl["c=3.0,s=-1.0"], self_term_eps=eps, self_term_sigma=seps)
print("(4)", O["refit"])
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13027_structure.json"), "w"), indent=1, default=str)
