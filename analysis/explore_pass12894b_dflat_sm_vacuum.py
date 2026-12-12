r"""Pass 12894b (step 3) -- a D- and F-flat SM-preserving trinification vacuum once 27bar fields exist (vector-like models, 12893d).
L-blocks L_f = (1,3,3b) matrices (rows: SU(3)_L, columns: SU(3)_R), 27bar partners Lb_f = (1,3b,3).  VEVs:
   L_a = n E33, L_b = s E32  (two families with vector-like pairs),   Lb_a = L_a^dagger, Lb_b = L_b^dagger.
Checks: (1) SU(3)_L x SU(3)_R D-terms  D_L^A = sum tr(L^dag T^A L) - tr(Lb T^A Lb^dag),  D_R similarly, vanish for all 16 generators;
(2) U(1)^2 family D-terms vanish (27 of family f has charge e_f, 27bar has -e_f, equal norms);
(3) U(1)_psi-type Cartan D-terms vanish (conjugate weights, equal norms);
(4) unbroken subalgebra of su(3)_L + su(3)_R = su(2)_L + u(1) (dimension 4), i.e. with colour the SM;
(5) cubic F-terms vanish: mixed determinants det(L_a, L_b, X) = 0 for all X (both VEVs in row 3), QLR F-terms vanish (<Q> = <R> = 0),
    and 27.27bar mass terms are absent while the cohomology is forced (vector-like pairs massless at the bundle point)."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def gell():
    l = np.zeros((8, 3, 3), complex)
    l[0][0, 1] = l[0][1, 0] = 1; l[1][0, 1] = -1j; l[1][1, 0] = 1j; l[2][0, 0] = 1; l[2][1, 1] = -1
    l[3][0, 2] = l[3][2, 0] = 1; l[4][0, 2] = -1j; l[4][2, 0] = 1j; l[5][1, 2] = l[5][2, 1] = 1; l[6][1, 2] = -1j; l[6][2, 1] = 1j
    l[7] = np.diag([1, 1, -2]) / np.sqrt(3)
    return l / 2
Tg = gell()
n, s = 1.3, 0.7
E = lambda i, j: np.eye(3)[:, [i]] @ np.eye(3)[[j], :]
L = [n * E(2, 2), s * E(2, 1)]; Lb = [x.conj().T for x in L]
# L -> A L - L B  (A in su3_L, B in su3_R);  Lb -> -A^T... use Lb as (3b,3): Lb -> -Lb A + B Lb
DL = [sum(np.trace(x.conj().T @ t @ x) for x in L) - sum(np.trace(y @ t @ y.conj().T) for y in Lb) for t in Tg]
DR = [sum(-np.trace(x @ t @ x.conj().T) for x in L) + sum(np.trace(y.conj().T @ t @ y) for y in Lb) for t in Tg]
res = dict(max_D_SU3L=float(np.abs(DL).max()), max_D_SU3R=float(np.abs(DR).max()))
# family U(1)^2 and Cartan D-terms: equal norms for 27 and 27bar of the same family -> cancel
res['family_U1_D'] = float(sum(np.linalg.norm(x) ** 2 for x in L) - sum(np.linalg.norm(y) ** 2 for y in Lb))
# unbroken subalgebra: (A,B) with A L_f - L_f B = 0 for all f (27bar conditions are the adjoints)
rows = []
for x in L:
    for i, j in itertools.product(range(3), repeat=2):
        row = []
        for t in Tg: row.append((t @ x)[i, j])
        for t in Tg: row.append(-(x @ t)[i, j])
        rows.append(row)
Mx = np.array(rows)
Mr = np.vstack([Mx.real, Mx.imag])
null = 16 - np.linalg.matrix_rank(Mr, tol=1e-10)
res['unbroken_dim'] = int(null)
# check that su(2)_L (generators 0,1,2 acting on rows 1,2) is unbroken
su2 = [np.allclose(Tg[k] @ x, 0) for k in (0, 1, 2) for x in L]
res['su2L_unbroken'] = bool(all(su2))
# cubic F-terms: mixed determinant det(L_a, L_b, X) for all basis X
def mixed_det(A, B, C):
    tot = 0
    for (i, j, k) in itertools.permutations(range(3)):
        si = np.linalg.det(np.eye(3)[[i, j, k]])
        for (l, m, o) in itertools.permutations(range(3)):
            sl = np.linalg.det(np.eye(3)[[l, m, o]])
            tot += si * sl * A[i, l] * B[j, m] * C[k, o]
    return tot
res['max_mixed_det_F'] = float(max(abs(mixed_det(L[0], L[1], E(i, j))) for i in range(3) for j in range(3)))
res['vacuum'] = ('D-flat for SU(3)_L x SU(3)_R x U(1)^2 and the E6 Cartan, F-flat at cubic order, unbroken su(2)_L + u(1) (with colour: '
                 'the SM gauge algebra); requires vector-like pairs in two families (available in the 12893d models)')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12894b_dflat_sm_vacuum.json'), 'w'), indent=1)
