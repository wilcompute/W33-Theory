r"""Pass 12884h (own idea B) -- is the geometric Z3 inside the emergent family SL(3) of the Levi-Civita Yukawa?

The cover Yukawa is GL3^3-equivalent to eps_abc (12884f).  The symmetry group of eps (up to scalars) in GL3 x GL3 x GL3 is
{(aA, bA, cA)}: one matrix acting on all three family spaces after the eps-identification.  Test: transport the normalised
Z3 actions (M1, M2, M3) of 12883b into the eps-frame (permutations + diagonal scalings, solved mod p) and check whether
they are proportional to a common matrix A.  If yes: the freely acting Z3 is a subgroup of the emergent SL(3)_family, and
the Kaehler metric (not the holomorphic data) is the only source of family-symmetry breaking."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from explore_pass12883_common import *
import explore_pass12883b_z3_quotient_yukawa as ZB
Y, _, ctx = ZB.run(2)
M1 = ZB.cube_normalise(ZB.action_nu1(ctx['S1'], ctx['Z'][0])); M2 = ZB.cube_normalise(ZB.action_cech(ctx['C2m'], 2, ctx['R2'], 1))
M3 = ZB.cube_normalise(ZB.action_cech(ctx['C3'], 1, ctx['R3'], 2))
# eps-frame: Yeps[a, pb[b], pc[c]] = Y[a,b,c] * d2[pb[b]] * d3[pc[c]]
pb = {1: 0, 2: 1, 0: 2}; pc = {0: 2, 1: 1, 2: 0}
def eps(a, b, c):
    if len({a, b, c}) < 3: return 0
    return 1 if (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else P - 1
T = {(a, pb[b], pc[c]): int(Y[a, b, c]) for a in range(3) for b in range(3) for c in range(3) if Y[a, b, c] % P}
# solve d2, d3 with d1 = 1 by propagation
d2 = {}; d3 = {}
d2[0] = 1
changed = True
while changed:
    changed = False
    for (a, b, c), v in T.items():
        target = eps(a, b, c)
        if b in d2 and c not in d3:
            d3[c] = target * pow(v * d2[b] % P, P - 2, P) % P; changed = True
        if c in d3 and b not in d2:
            d2[b] = target * pow(v * d3[c] % P, P - 2, P) % P; changed = True
consistent = all((v * d2[b] * d3[c] - eps(a, b, c)) % P == 0 for (a, b, c), v in T.items())
# coordinate changes: old basis vector e_b (Cech) -> eps-frame: u = S^{-1} v ; Y(v1,v2,v3) = Yeps(u1,u2,u3) with
# v2 = S2 u2, S2[b, pb[b]] = d2[pb[b]]  (column pb[b] of the eps frame is d2 * e_b), similarly S3; S1 = I
S1 = np.eye(3, dtype=np.int64)
S2 = np.zeros((3, 3), np.int64); S3 = np.zeros((3, 3), np.int64)
for b in range(3): S2[b, pb[b]] = d2[pb[b]]
for c in range(3): S3[c, pc[c]] = d3[pc[c]]
def inv3(M):
    A = np.concatenate([M % P, np.eye(3, dtype=np.int64)], 1); R, piv = rref(A); return R[:, 3:]
Yeps = tcontract(Y, [S1, S2, S3])
check_eps = all(int(Yeps[a, b, c]) == eps(a, b, c) for a in range(3) for b in range(3) for c in range(3))
Ms = [inv3(S) @ M @ S % P for S, M in ((S1, M1), (S2, M2), (S3, M3))]
def proportional(A, B):
    nz = np.argwhere(B % P)
    if not len(nz): return False, None
    i = tuple(nz[0]); lam = int(A[i]) * pow(int(B[i]), P - 2, P) % P
    return bool(np.array_equal(A % P, lam * B % P)), lam
p12, l12 = proportional(Ms[0], Ms[1]); p13, l13 = proportional(Ms[0], Ms[2])
# eps(Au,Av,Aw) = det(A) eps -> also eps(A u, A v, A w) relation with the transposes? check invariance directly
inv_direct = tcontract(Yeps, [Ms[0], Ms[1], Ms[2]])
lab = {1: 0, W: 1, W * W % P: 2}
res = dict(prime=P, scalings_consistent=consistent, yukawa_is_eps_in_frame=check_eps,
           M_eps_frame=[m.tolist() for m in Ms], M1_prop_M2=p12, M1_prop_M3=p13,
           ratios=[lab.get(l12), lab.get(l13)] if p12 and p13 else None)
# what is the common A: eigenvalues / is it a permutation (cyclic) or diagonal (clock)?
A = Ms[0]
res['A_is_diagonal'] = bool(np.array_equal(A, np.diag(np.diag(A))))
res['A_is_monomial'] = bool(all((A[r] != 0).sum() == 1 for r in range(3)))
res['A_cube'] = tcontract(np.eye(3, dtype=np.int64), [A @ A % P @ A % P, np.eye(3, dtype=np.int64)]).tolist()
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12884h_family_su3_z3.json'), 'w'), indent=1)
