r"""Pass 12835 -- the W(3,3) vacuum stabiliser as the single-qutrit Clifford group, and its lepton-mixing prediction.
P/{+-1} = 3^{1+2} x| SL(2,3) (pass 12834) is the Heisenberg (Weyl) group extended by symplectic maps: the qutrit Clifford
group.  Faithful 3-dim representation: shift X, clock Z = diag(1, w, w^2), Fourier F, phase gate S_ph = diag(w^(2 j^2)),
each normalised to det 1 (SU(3)).  Check order 648, centre Z3, Klein subgroups.
Residual-symmetry method: charged leptons keep Z3 = <T> (flag), diagonal in T's eigenbasis; Majorana neutrinos keep
Z2 = <S> (no Klein four-group available); the S-eigenvector with non-degenerate eigenvalue is a fixed PMNS column.
Enumerate all (T, S) with T of order 3 and non-degenerate spectrum; collect |column|^2 patterns; compare with NuFIT 6.0.
"""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
w = np.exp(2j * np.pi / 3)
X = np.roll(np.eye(3), 1, axis=0)
Zc = np.diag([1, w, w ** 2])
F = np.array([[w ** (j * k) for k in range(3)] for j in range(3)]) / np.sqrt(3)
Sph = np.diag([w ** (2 * j * j % 3) for j in range(3)])
def su3(M):
    d = np.linalg.det(M); return M / d ** (1 / 3)
gens = [su3(g) for g in (X, Zc, F, Sph)]
def key(M): return tuple(np.round(M, 6).flatten().tolist())
group = {key(np.eye(3)): np.eye(3)}; frontier = [np.eye(3)]
while frontier and len(group) < 5000:
    nxt = []
    for A in frontier:
        for g in gens:
            B = g @ A; k = key(B)
            if k not in group: group[k] = B; nxt.append(B)
    frontier = nxt
G = list(group.values())
def order(M):
    A = np.eye(3, dtype=complex)
    for n in range(1, 200):
        A = M @ A
        if np.allclose(A, np.eye(3), atol=1e-8): return n
    return None
orders = [order(M) for M in G]
centre = [M for M in G if np.allclose(M, M[0, 0] * np.eye(3), atol=1e-8)]
inv = [M for M, o in zip(G, orders) if o == 2]
klein = sum(1 for A, B in itertools.combinations(inv, 2) if np.allclose(A @ B, B @ A, atol=1e-8))
res = dict(group_order=len(G), centre_order=len(centre), involutions=len(inv), commuting_involution_pairs=klein)
# residual-symmetry columns
T3 = [M for M, o in zip(G, orders) if o == 3 and len(set(np.round(np.linalg.eigvals(M), 6))) == 3]
patterns = {}
for T in T3:
    ev, U = np.linalg.eig(T)
    for S in inv:
        es, V = np.linalg.eig(S)
        r = np.round(es.real, 6)
        vals, counts = np.unique(r, return_counts=True)
        v = V[:, np.argmin([counts[list(vals).index(x)] for x in r])]
        col = np.abs(np.linalg.solve(U, v)) ** 2
        col = col / col.sum()
        pat = tuple(sorted(np.round(col, 4)))
        patterns[pat] = patterns.get(pat, 0) + 1
res["fixed_column_patterns"] = {str(k): v for k, v in patterns.items()}
# compare with data: PMNS columns in standard parametrisation
def pmns(s12, s13, s23, d):
    c12, c13, c23 = np.sqrt(1 - s12), np.sqrt(1 - s13), np.sqrt(1 - s23)
    s12, s13, s23 = np.sqrt(s12), np.sqrt(s13), np.sqrt(s23); e = np.exp(1j * d)
    return np.array([[c12 * c13, s12 * c13, s13 / e],
                     [-s12 * c23 - c12 * s23 * s13 * e, c12 * c23 - s12 * s23 * s13 * e, s23 * c13],
                     [s12 * s23 - c12 * c23 * s13 * e, -c12 * s23 - s12 * c23 * s13 * e, c23 * c13]])
data = {}
for lab, (a, b, c, d) in {"NuFIT6_noSK": (0.307, 0.02195, 0.561, np.radians(177)), "NuFIT6_SK": (0.308, 0.02215, 0.470, np.radians(212))}.items():
    U = np.abs(pmns(a, b, c, d)) ** 2
    data[lab] = dict(col1=np.round(U[:, 0], 4).tolist(), col2=np.round(U[:, 1], 4).tolist(), col3=np.round(U[:, 2], 4).tolist())
res["data_columns"] = data
s13 = 0.02195
res["TM1_prediction_s12sq"] = 1 - 2 / (3 * (1 - s13)); res["TM2_prediction_s12sq"] = 1 / (3 * (1 - s13))
res["data_s12sq"] = [0.307, 0.0115]
res["TM1_pull_sigma"] = (res["TM1_prediction_s12sq"] - 0.307) / 0.0115
res["TM2_pull_sigma"] = (res["TM2_prediction_s12sq"] - 0.307) / 0.0115
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12835_qutrit_clifford_mixing.json"), "w"), indent=1)

# ---- JUNO and the Majorana Z3 x Z2 prediction
juno = (0.3092, 0.0087); nufit = (0.307, 0.0115)
e_entry = max(float(x) for k in patterns for x in k if max(k) < 0.9)
s12_pred = 1 - e_entry / (1 - s13)
wm = (nufit[0] / nufit[1] ** 2 + juno[0] / juno[1] ** 2) / (1 / nufit[1] ** 2 + 1 / juno[1] ** 2)
we = (1 / nufit[1] ** 2 + 1 / juno[1] ** 2) ** -0.5
res["majorana_Z3xZ2"] = dict(e_entry=e_entry, s12sq_pred=s12_pred, pull_nufit=(s12_pred - nufit[0]) / nufit[1],
                            pull_juno=(s12_pred - juno[0]) / juno[1], combined=(wm, we), pull_combined=(s12_pred - wm) / we)
# ---- Dirac case: residual Z3 x Z3' (two order-3 elements, non-degenerate spectra): full |U|^2 up to permutations
Udata = np.abs(pmns(0.307, 0.02195, 0.561, np.radians(177))) ** 2
sig = np.array([[0.012, 0.012, 0.0006], [0.03, 0.03, 0.015], [0.03, 0.03, 0.015]])
mats = {}
for T in T3:
    _, Ue = np.linalg.eig(T)
    for T2 in T3:
        _, Un = np.linalg.eig(T2)
        M = np.abs(np.linalg.inv(Ue) @ Un) ** 2
        M = M / M.sum(axis=0, keepdims=True)
        k = tuple(sorted(np.round(np.sort(M.flatten()), 4)))
        if k not in mats: mats[k] = M
best = []
for k, M in mats.items():
    chi = min(np.sum(((M[np.ix_(r, c)] - Udata) / sig) ** 2) for r in itertools.permutations(range(3)) for c in itertools.permutations(range(3)))
    best.append((chi, k))
best.sort()
res["dirac_Z3xZ3_patterns"] = len(mats)
res["dirac_best"] = [dict(chi2=float(c), sorted_entries=list(k)) for c, k in best[:4]]
print(json.dumps({k: res[k] for k in ("majorana_Z3xZ2", "dirac_Z3xZ3_patterns", "dirac_best")}, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12835_qutrit_clifford_mixing.json"), "w"), indent=1, default=float)
