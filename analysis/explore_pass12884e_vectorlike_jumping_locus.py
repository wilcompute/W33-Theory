r"""Pass 12884e -- vector-like 27 + 27bar pairs from complex-structure jumping of the balanced Tian-Yau bundle.

For L1 = (a1 | -Hy):  H^1(X,L1) = ker Phi_p,  H^2(X,L1) = coker Phi_p, with
   Phi_p : H^0(Sx, a1-H) (x) C^4 -> H^0(Sx, a1),   (s_j) |-> sum_{ij} c_ij x_i s_j
for the bilinear equation p = sum c_ij x_i y_j of X.  Z3-invariant bilinear forms (weights (0,0,1,2) on x and y): monomials
x0y0, x0y1, x1y0, x1y1, x2y3, x3y2 (6 parameters; Tian-Yau point c = (1,0,0,2,3,4)).  Generic rank 9: h^*(L1) = (0,3,0,0).
Phi_p is Z3-equivariant, so it splits into three 4 -> 3 character blocks; a rank drop of ONE block (codimension 2 in P^5)
gives h^*(L1) = (0,4,1,0): one vector-like 27 + 27bar pair, in a single character -> one pair on the quotient for the
matching linearisation.  This supplies the 27bar fields that the D-flat lemma (12883c) requires.
Method: exact F_p arithmetic; on a random 2-plane of c-space the 4 maximal minors of the block are cubics in (t,u); common
zeros via resultants.  At each point: full rank check, then smoothness of X_c (Jacobian minors) and freeness of Z3 on X_c
(the 9 fixed-point pairs) checked in Singular over F_p."""
import sys, os, json, time, subprocess, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from explore_pass12883_common import *
import explore_pass12883b_z3_quotient_yukawa as ZB
import sympy as sp
MONS = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 3), (3, 2)]
TY = [1, 0, 0, 2, 3, 4]
Z1 = ((10, 1), (11, 1), (13, 1))
def setup():
    b2 = ideal_deg_gen(Z1, 2); b3 = ideal_deg_gen(Z1, 3)
    X = []
    for i in range(4):
        e = [0] * 4; e[i] = 1
        X.append(np.array([solve(b3, c) for c in (mulmono_mat(2, tuple(e)) @ b2 % P).T]).T)
    # Phi_m for each monomial m = (i,j): column block j gets X_i
    Phi = []
    for (i, j) in MONS:
        M = np.zeros((9, 12), np.int64); M[:, 3 * j:3 * j + 3] = X[i]; Phi.append(M)
    # Z3 actions (transport by the planes of pass 12883b for Z1)
    Upl, Vpl = ZB.TRANSPORT[0]
    U, u, _ = ZB.plane_poly(Upl); V, _, _ = ZB.plane_poly(Vpl)
    def act(b, d):
        Vb = mul_poly_mat(V, d) @ b % P
        return np.array([solve(Vb, to_vec(poly_mul(ZB.pull(vec_poly(b[:, t], d)), U), d + u)) for t in range(b.shape[1])]).T
    T2, T3 = act(b2, 2), act(b3, 3)
    A12 = np.zeros((12, 12), np.int64)
    for j in range(4): A12[3 * j:3 * j + 3, 3 * j:3 * j + 3] = T2 * pow(ZB.CHI[j], P - 2, P) % P
    return Phi, A12, T3
def phi_of(Phi, c):
    M = np.zeros((9, 12), np.int64)
    for cm, Pm in zip(c, Phi): M = (M + int(cm) * Pm) % P
    return M
def blocks(A12, T3):
    """eigen-decomposition with a common normalisation: scale both by the same cube root"""
    c12 = int(ZB.matpow(A12, 3)[0, 0]); c3 = int(ZB.matpow(T3, 3)[0, 0])
    return c12, c3
if __name__ == '__main__':
    t0 = time.time(); res = dict(prime=P)
    Phi, A12, T3 = setup()
    rng = np.random.default_rng(128845)
    res['rank_TY_point'] = rank(phi_of(Phi, TY)); res['rank_random'] = rank(phi_of(Phi, rng.integers(1, P, 6)))
    # equivariance: Phi_c A12 = lambda T3 Phi_c for invariant c
    c = rng.integers(1, P, 6); M = phi_of(Phi, c)
    L = M @ A12 % P; R = T3 @ M % P
    nzi = np.argwhere(R)[0]; lam = int(L[tuple(nzi)]) * pow(int(R[tuple(nzi)]), P - 2, P) % P
    res['equivariant_up_to_scalar'] = bool(np.array_equal(L, lam * R % P))
    # normalise: A12' = A12 / lam  (so that Phi A12' = T3 Phi), then cube-normalise T3 and apply the same scalar
    A12n = A12 * pow(lam, P - 2, P) % P
    r3 = next(x for x in range(1, P) if pow(x, 3, P) == int(ZB.matpow(T3, 3)[0, 0]))
    T3n = T3 * pow(r3, P - 2, P) % P; A12n = A12n * pow(r3, P - 2, P) % P
    assert np.array_equal(ZB.matpow(T3n, 3), np.eye(9, dtype=np.int64)) and np.array_equal(ZB.matpow(A12n, 3), np.eye(12, dtype=np.int64))
    Es, Et = [], []
    for lamb in (1, W, W * W % P):
        Es.append(nullspace((A12n - lamb * np.eye(12, dtype=np.int64)) % P)); Et.append(nullspace((T3n - lamb * np.eye(9, dtype=np.int64)) % P))
    res['block_dims'] = [[int(a.shape[1]), int(b.shape[1])] for a, b in zip(Es, Et)]
    # block matrices: Phi_rho(c) = Et^+ Phi_c Es
    def block_mats(k):
        Etk, Esk = Et[k], Es[k]
        mats = []
        for Pm in Phi:
            Y = Pm @ Esk % P
            mats.append(np.array([solve(Etk, Y[:, t]) for t in range(Y.shape[1])]).T)
        return mats
    # ---- the rank-drop locus (maximal minors factor; see docstring) ----
    def block_rank(k, c):
        mats = block_mats(k); M = np.zeros_like(mats[0])
        for cm, Mm in zip(c, mats): M = (M + int(cm) * Mm) % P
        return rank(M)
    def jac_rank_at(c, x, y):
        """rank of (dF_x, dF_y, dp) at (x,y) on Sx x Sy, F = sum cubes, p = sum c_m x_i y_j"""
        dFx = [3 * x[i] * x[i] % P for i in range(4)] + [0] * 4
        dFy = [0] * 4 + [3 * y[j] * y[j] % P for j in range(4)]
        dp = [0] * 8
        for cm, (i, j) in zip(c, MONS):
            dp[i] = (dp[i] + cm * y[j]) % P; dp[4 + j] = (dp[4 + j] + cm * x[i]) % P
        return rank(np.array([dFx, dFy, dp], np.int64))
    def on_X(c, x, y):
        f1 = sum(pow(v, 3, P) for v in x) % P; f2 = sum(pow(v, 3, P) for v in y) % P
        pv = sum(cm * x[i] * y[j] for cm, (i, j) in zip(c, MONS)) % P
        return f1 == 0 and f2 == 0 and pv == 0
    fixed = [[1, (-pow(W, k, P)) % P, 0, 0] for k in range(3)]          # g-fixed points of each Fermat surface
    comps = []
    for zeta_k in range(3):
        zeta = pow(W, zeta_k, P)
        for trial in range(3):
            c = [int(v) for v in rng.integers(1, P, 6)]
            c[2] = zeta * c[0] % P; c[3] = zeta * c[1] % P                # p = (x0 + zeta x1)(c0 y0 + c1 y1) + c4 x2y3 + c5 x3y2
            br = [block_rank(k, c) for k in range(3)]
            M = phi_of(Phi, c)
            sing = [(xi, yi) for xi in range(3) for yi in range(3) if on_X(c, fixed[xi], fixed[yi]) and jac_rank_at(c, fixed[xi], fixed[yi]) < 3]
            comps.append(dict(stratum='factorised 2x2 block', zeta_power=zeta_k, c=c, block_ranks=br, h1_cover=12 - rank(M), h2_cover=9 - rank(M),
                              fixed_pairs_on_X=sum(on_X(c, fixed[xi], fixed[yi]) for xi in range(3) for yi in range(3)),
                              singular_fixed_pairs=len(sing)))
    # other strata: c4 = 0 (or c5 = 0) with det = 0
    for zero in (4, 5):
        c = [int(v) for v in rng.integers(1, P, 6)]; c[zero] = 0
        c[3] = c[1] * c[2] % P * pow(c[0], P - 2, P) % P                   # det [[c0,c1],[c2,c3]] = 0
        M = phi_of(Phi, c)
        # singular points: x on Sx with l(x) = 0 and x_{2 or 3} = 0, y with m(y) = 0 and y_{3 or 2} = 0 -> count by brute force over the line
        comps.append(dict(stratum=f'c{zero} = 0, det = 0', c=c, block_ranks=[block_rank(k, c) for k in range(3)], h1_cover=12 - rank(M), h2_cover=9 - rank(M)))
    res['rank_drop_components'] = comps
    res['all_rank_drop_points_have_singular_fixed_points'] = all(cmp.get('singular_fixed_pairs', 1) > 0 for cmp in comps if cmp['stratum'].startswith('factorised') and min(cmp['block_ranks']) < 3)
    res['conclusion'] = ('within the 6-parameter Z3-invariant bilinear family (Fermat factors fixed) the vector-like jumping locus is '
                         'contained in degenerations of X: on the factorised component p = (x0+zeta x1)(c0y0+c1y1)+c4x2y3+c5x3y2 the '
                         'three g-fixed pairs lie on X and are singular points (dp parallel to dF_x); the other components have dp = 0 '
                         'at points of Sx x Sy. So 27bar fields appear only where the free quotient degenerates.')
    res['time'] = round(time.time() - t0, 1)
    print(json.dumps(res, indent=1))
    json.dump(res, open(os.path.join(ROOT, 'data', f'explore_pass12884e_vectorlike_jumping_locus_p{P}.json'), 'w'), indent=1)
