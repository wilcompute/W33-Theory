r"""Pass 12850g -- cross-check with the parallel 11-cell cup tensor: compute H^1(M;F2) (dim 10) and the triple cup product mod 2
on the Coxeter-orthoscheme Delta-complex, then the contraction-rank histogram of T_x(y,z) = tau(x,y,z) over all 1024 classes x.
Parallel (analysis/2026-12-10_toe_intrinsic_interactions): rank 0:1, 4:77, 6:330, 8:616 (77 = hexads of the Witt design)."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850_cup_trilinear.py')).read().split('# harmonic 1-cochains')[0]
exec(src)
d0 = (abs(D0.toarray()) % 2).astype(np.uint8); d1 = (abs(D1.toarray()) % 2).astype(np.uint8)
def rref2(A):
    A = A.copy() % 2; r = 0; piv = []
    for c in range(A.shape[1]):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        k = r + nz[0]; A[[r, k]] = A[[k, r]]
        rows = np.nonzero(A[:, c])[0]; rows = rows[rows != r]
        A[rows] ^= A[r]; piv.append(c); r += 1
        if r == A.shape[0]: break
    return A[:r], piv
def nullspace2(A):
    R, piv = rref2(A); n = A.shape[1]; free = [c for c in range(n) if c not in piv]
    N = np.zeros((len(free), n), dtype=np.uint8)
    for i, f in enumerate(free):
        N[i, f] = 1
        for r, c in enumerate(piv): N[i, c] = R[r, f]
    return N
Z1 = nullspace2(d1)                      # cocycles (rows)
B1 = d0.T.copy()                         # coboundaries: columns of d0 -> rows of d0^T
rB, _ = rref2(B1)
# choose cocycles independent modulo B1
basis = []; cur = rB.copy()
for z in Z1:
    test = np.vstack([cur, z[None, :]])
    if rref2(test)[0].shape[0] > cur.shape[0]:
        cur = rref2(test)[0]; basis.append(z)
    if len(basis) == 10: break
Hb = np.array(basis, dtype=np.int64)
res = {'dim_H1_F2': len(basis), 'dim_Z1': int(Z1.shape[0]), 'rank_B1': int(rB.shape[0])}
E01 = np.array([eid[(0, 1)] + Ed[(0, 1)][0][g] for g in range(N)])
E12 = np.array([eid[(1, 2)] + Ed[(1, 2)][0][g] for g in range(N)])
E23 = np.array([eid[(2, 3)] + Ed[(2, 3)][0][g] for g in range(N)])
a01, a12, a23 = Hb[:, E01], Hb[:, E12], Hb[:, E23]     # (10, N)
T = np.einsum('in,jn,kn->ijk', a01, a12, a23) % 2
# the triple product mod 2 must be well defined on classes; symmetrise check (mod 2 alternating -> symmetric, zero diagonal)
res['symmetric_mod2'] = bool((T == T.transpose(1, 0, 2)).all() and (T == T.transpose(0, 2, 1)).all())
hist = {}
for x in itertools.product((0, 1), repeat=10):
    M = np.einsum('i,ijk->jk', np.array(x), T) % 2
    r = rref2(M.astype(np.uint8))[0].shape[0]
    hist[r] = hist.get(r, 0) + 1
res['contraction_rank_histogram'] = {str(k): v for k, v in sorted(hist.items())}
res['matches_parallel'] = res['contraction_rank_histogram'] == {'0': 1, '4': 77, '6': 330, '8': 616}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12850g_cup_mod2_check.json'), 'w'), indent=1)
