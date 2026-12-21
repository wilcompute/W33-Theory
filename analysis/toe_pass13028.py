"""Pass 13028.
(1) Three-plane partners (Pass 13027) versus flux families.  Family flux (n1,n2,n3) on three hexagonal tori with n1 n2 n3 = +-3.  A
    rotation of torus k by 120 degrees acts on the planes' adjoint fermions as diag with omega at slot k (up to an overall phase), and on
    the families as: the order-3 Clifford element U120 (eigenphases {1,1,omega}, Pass 13024) if |n_k| = 3, a scalar if |n_k| = 1.  Count
    invariant couplings C (psi_a lambda_i phi, phi with any character) and their maximal rank, for every pattern and every character.
(2) Hopping-only masses from windings.  A one-loop (Scherk-Schwarz type) mass on the cover is a sum over windings w in L/2, w != 0, with
    weight f(|w|) and the character chi(w) of the field's twist.  Classes: w in L (character 1 for every field: the self term) and
    w in p + L for the three nonzero half periods p (characters (+,+,+) for Delta, (+,-,-) for D).  So M = F0 * 1 + F1 * K with
    F0 = sum_{l in L, l != 0} f(|l|), F1 = sum_{l in L} f(|p+l|) (equal for the three p on the hexagonal lattice).  Self term eps = F0/F1
    for f = exp(-m|w|)/|w|^d; the data allow |eps| < 0.013 (2 sigma, Pass 13027).
(4) Combined Wilson lines Z2 = exp(2 pi i T3L) and Z3 = exp(2 pi i (B-L)): untwisted subalgebra and the four twist classes of 10, 16, 45."""
import itertools, json, math, os
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); O = {}
w = np.exp(2j * np.pi / 3)
# (1) U120 on flux-3 families: conjugate of D = diag(1,w,w) up to phase (Pass 13024); use D itself as representative
U3 = np.diag([1, w, w])
res1 = {}
for n in itertools.product((3, 1, -1, -3), repeat=3):
    if abs(n[0] * n[1] * n[2]) != 3: continue
    best = 0
    for U3 in (np.diag([1, w, w]), w * np.diag([1, w * w, w * w]), np.diag([1, w * w, w * w]), w * np.diag([1, w, w])):
        for conj in (False, True):
            for chis in itertools.product((1, w, w * w), repeat=3):   # independent overall phase per torus rotation
                A = []
                for k in range(3):
                    fam = U3 if abs(n[k]) == 3 else np.eye(3)
                    lam = np.eye(3, dtype=complex); lam[k, k] = w
                    if conj: lam = lam.conj()
                    A.append(np.kron(fam, lam) * chis[k] - np.eye(9))
                _, s, vh = np.linalg.svd(np.vstack(A)); null = vh[np.sum(s > 1e-9):]
                if len(null):
                    r = np.linalg.matrix_rank(sum(np.random.default_rng(0).normal(size=len(null))[i] * null[i] for i in range(len(null))).reshape(3, 3), 1e-9); best = max(best, r)
    res1[str(n)] = int(best)
O["three_plane_max_coupling_rank"] = res1; print("(1) max rank of an invariant coupling per flux pattern:", sorted(set(res1.values())), " (3 needed)")
# (2)
tau = np.exp(1j * np.pi / 3)
L = [a + b * tau for a in range(-40, 41) for b in range(-40, 41)]
L = np.array(L); half = 0.5
def F(shift, f): v = np.abs(L + shift); v = v[v > 1e-12]; return float(np.sum(f(v)))
rows = []
for d in (0, 1, 2, 4):
    for m in (0.0, 2.0, 5.0, 10.0, 15.0, 20.0):
        if m == 0 and d < 3: continue
        f = lambda v, m=m, d=d: np.exp(-m * v) / v ** d
        F0 = F(0, f); F1s = [F(p, f) for p in (half, half * tau, half * (1 + tau))]
        rows.append(dict(d=d, m=m, eps=F0 / F1s[0], equal_weights_spread=float(np.ptp(F1s) / np.mean(F1s))))
O["winding_self_term"] = rows
for r in rows: print(f"(2) d={r['d']} m={r['m']:5.1f}  eps = {r['eps']:.3e}  (half-period weights spread {r['equal_weights_spread']:.1e})")
# (4)
comps = {"10": [("D", 3, 1, 1, Fr(-2, 3)), ("Dbar", 3, 1, 1, Fr(2, 3)), ("Delta", 1, 2, 2, Fr(0))],
         "16": [("q", 3, 2, 1, Fr(1, 3)), ("qc", 3, 1, 2, Fr(-1, 3)), ("l", 1, 2, 1, Fr(-1)), ("lc", 1, 1, 2, Fr(1))],
         "45": [("g", 8, 1, 1, Fr(0)), ("WL", 1, 3, 1, Fr(0)), ("WR", 1, 1, 3, Fr(0)), ("BL", 1, 1, 1, Fr(0)), ("X43", 3, 1, 1, Fr(4, 3)), ("X43b", 3, 1, 1, Fr(-4, 3)), ("Q622", 3, 2, 2, Fr(-2, 3)), ("Q622b", 3, 2, 2, Fr(2, 3))]}
cls = {}
for rep, cs in comps.items():
    for nm, c3, l, r, q in cs:
        z2 = (-1) ** (l - 1); z3 = (q.denominator == 1); cls.setdefault(rep, []).append(dict(field=nm, dim=c3 * l * r, Z2=z2, Z3_untwisted=z3))
unbroken = sum(c["dim"] for c in cls["45"] if c["Z2"] == 1 and c["Z3_untwisted"])
O["wilson_classes"] = cls; O["unbroken_dim"] = unbroken
print("(4) untwisted 45 dimension:", unbroken, "(left-right group: 15)")
for rep in cls: print("   ", rep, [(c["field"], c["Z2"], c["Z3_untwisted"]) for c in cls[rep]])
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13028.json"), "w"), indent=1, default=str)
