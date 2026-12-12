r"""Pass 12890b (step 3) -- is there a symmetry enhancement of gauge (x) family?
Trilinear forms T on V1 x V2 x V3; symmetry algebra = {(A,B,C) in gl(V1)+gl(V2)+gl(V3): T(A.,.,.) + T(.,B.,.) + T(.,.,C.) = 0}.
Restricted channel: the trinification coupling tr(Q L R) is the 3x3 matrix-multiplication tensor <3,3,3> (9 x 9 x 9); the
family coupling is eps (3 x 3 x 3).  Expected: dim sym(<3,3,3>) = 3*8 + 2 = 26 (PGL3^3 + scalings), dim sym(eps) = 8 + 2 = 10,
and for the tensor product the 'trivial' value 26 + 10 - 2 = 34 (scalings shared).  Larger = enhancement.
Dimension = nullity of the sparse linear map, via eigenvalues of L^T L."""
import json, os, itertools
import numpy as np
import scipy.sparse as sps
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def mm333():
    T = np.zeros((9, 9, 9))
    for i, j, k in itertools.product(range(3), repeat=3): T[3 * i + j, 3 * j + k, 3 * k + i] = 1
    return T
def eps():
    T = np.zeros((3, 3, 3))
    for a, b, c in itertools.permutations(range(3)): T[a, b, c] = 1 if (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1
    return T
def sym_dim(T):
    n1, n2, n3 = T.shape; nz = np.argwhere(T)
    rows, cols, vals = [], [], []
    off = [0, n1 * n1, n1 * n1 + n2 * n2]
    # (A.T)[i,j,k] = sum_i' A[i,i'] T[i',j,k]  -> coefficient of A[i,i'] in equation (i,j,k) is T[i',j,k]
    for (ip, j, k) in nz:
        t = T[ip, j, k]
        for i in range(n1): rows.append((i * n2 + j) * n3 + k); cols.append(off[0] + i * n1 + ip); vals.append(t)
    for (i, jp, k) in nz:
        t = T[i, jp, k]
        for j in range(n2): rows.append((i * n2 + j) * n3 + k); cols.append(off[1] + j * n2 + jp); vals.append(t)
    for (i, j, kp) in nz:
        t = T[i, j, kp]
        for k in range(n3): rows.append((i * n2 + j) * n3 + k); cols.append(off[2] + k * n3 + kp); vals.append(t)
    L = sps.csr_matrix((vals, (rows, cols)), shape=(n1 * n2 * n3, n1 * n1 + n2 * n2 + n3 * n3))
    G = (L.T @ L).toarray()
    ev = np.linalg.eigvalsh(G)
    return int((ev < 1e-9 * ev.max()).sum())
A, B = mm333(), eps()
P_ = np.einsum('ijk,abc->iajbkc', A, B).reshape(27, 27, 27)
res = dict(sym_mm333=sym_dim(A), sym_eps=sym_dim(B), sym_product=sym_dim(P_))
res['trivial_expectation_for_product'] = res['sym_mm333'] + res['sym_eps'] - 2
res['enhancement'] = res['sym_product'] - res['trivial_expectation_for_product']
# also det-block channel: det Q per family block: d restricted to Q x Q x Q (9x9x9 'determinant' tensor eps (x) eps)
D = np.einsum('abc,ijk->aibjck', B, B).reshape(9, 9, 9)
res['sym_detQ'] = sym_dim(D); res['sym_detQ_times_eps'] = sym_dim(np.einsum('ijk,abc->iajbkc', D, B).reshape(27, 27, 27))
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12890b_gauge_family_symmetry.json'), 'w'), indent=1)
