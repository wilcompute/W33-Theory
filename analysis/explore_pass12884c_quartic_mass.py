r"""Pass 12884c -- the first-generation (diagonal) mass from the D/F-flat singlet VEV: the 4-point coupling Q_3 L_1 R_3 1_23.

Turning on <1_23> in Ext^1(L3, L2) deforms V to a non-split extension.  The L3 family form nu3 acquires an L2 component
kappa with dbar kappa = phi nu3 (H^2(X,L2) = 0), and the epsilon-contraction of the E6 cubic gives at first order
   C = int_X Omega (kappa_Q nu3_R - nu3_Q kappa_R) nu1  .
Koszul/Kuenneth (phi = sum_n theta_n (x) y_n, nu3 = theta3 (x) 1, nu1 = sum_m s_m (x) eta^m, eta dual to y) reduce it to Sx:
   C = - sum_n < Massey<theta3_Q, theta_n, theta3_R> , s_n >_Sx ,
   Massey<y,x,z> = A z + y B,  delta A = y x,  delta B = x z  (Cech, H^1(a2) = H^2(a2) = 0: no indeterminacy).
Representatives: a3 = H - Z3, D23 = 2H - Z23, a1 - H = 2H - Z1; 2Z3 + Z23 + Z1 = div G' with G' the unique degree-7 section.
Output: the cover tensor C[Theta (1_23, 24 = 32 mod p-image), theta3_Q (3), theta3_R (3), s (3)], with the check that it vanishes
on the p-image of H^1(D23-H) (consistency)."""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from explore_pass12883_common import *
import explore_pass12883a_tianyau_yukawa_cech as Y
import explore_pass12884a_singlet_cubic as S1
def zsum(*zs):
    d = {}
    for Z in zs:
        for n, m in Z: d[n] = d.get(n, 0) + m
    return tuple(sorted(d.items()))
def mono(e): return {tuple(e): 1}
def run(L=4, log=print):
    t0 = time.time(); out = {}
    _, _, yctx = Y.run(2)
    Z1, Z2, Z3 = yctx['Z']
    C3, R3 = yctx['C3'], yctx['R3']                                # H^1(a3), level 2, module (Z3, 1)
    th3 = [C3.split(1, C3.amb_vec(1, R3[:, t])) for t in range(3)]
    # nu1 tuples s'_k (sum x_k s'_k = 0) -> s_n = s'_{sigma n} / c_{sigma n}
    CK, SIG = [1, 2, 3, 4], [0, 1, 3, 2]
    S = [[{e: v * pow(CK[SIG[n]], P - 2, P) % P for e, v in tup[SIG[n]].items()} for n in range(4)] for tup in yctx['S1']]
    # Theta reps: module (Z23, 2) level 2
    Z23 = S1.Z23
    Cth = Cech(Z23, 2, 2); Rth, _, _ = stable_reps(Cth, 1, 4)
    ths = [Cth.split(1, Cth.amb_vec(1, Rth[:, t])) for t in range(Rth.shape[1])]
    # solve delta A = y x and delta B = x z in module (Z3 + Z23, 3) at level L (cup level 4 lifted to L)
    ZA = zsum(Z3, Z23); CA = Cech(ZA, 3, L); DA = CA.delta(1)
    def lifted_cup(a, b):
        c, M = cup(a, 2, 1, b, 2, 1)
        v = np.concatenate([to_vec(poly_mul(c[J], mono([L - M if l in J else 0 for l in range(4)])), CA.deg[2]) if c[J] else np.zeros(CA.amb[2], np.int64) for J in SUBSETS[2]])
        return v
    rhsA = [lifted_cup(th3[i], ths[t]) for i in range(3) for t in range(len(ths))]
    rhsB = [lifted_cup(ths[t], th3[j]) for t in range(len(ths)) for j in range(3)]
    Aug = np.concatenate([DA % P, np.array(rhsA + rhsB).T % P], 1)
    R, piv = rref(Aug); nB = DA.shape[1]
    assert all(pc < nB for pc in piv), 'not exact at level L'
    sols = []
    for idx in range(len(rhsA) + len(rhsB)):
        x = np.zeros(nB, np.int64)
        for r_, pc in enumerate(piv): x[pc] = R[r_, nB + idx]
        sols.append(CA.split(1, CA.amb_vec(1, x)))
    A = {(i, t): sols[i * len(ths) + t] for i in range(3) for t in range(len(ths))}
    B = {(t, j): sols[len(rhsA) + t * 3 + j] for t in range(len(ths)) for j in range(3)}
    log('Massey primitives', round(time.time() - t0, 1))
    # G' : unique degree-7 section vanishing on 2Z3 + Z23 + Z1
    Zt = zsum(Z3, Z3, Z23, Z1); g7 = ideal_deg_gen(Zt, 7); out['h0_Gprime'] = int(g7.shape[1]); assert g7.shape[1] == 1
    Gp = vec_poly(g7[:, 0], 7)
    M = L + 2
    # numerator of the (1,2,3) component of (A z + y B) * s_n : degree
    def comp123(i, t, j):
        a12 = A[(i, t)][(1, 2)]; z23 = th3[j][(2, 3)]; y12 = th3[i][(1, 2)]; b23 = B[(t, j)][(2, 3)]
        f = {}
        if a12 and z23: f = add({0: f}, {0: poly_mul(poly_mul(a12, z23), mono([0, M - L, 0, M - 2]))})[0]
        if y12 and b23: f = add({0: f}, {0: poly_mul(poly_mul(y12, b23), mono([0, M - 2, 0, M - L]))})[0]
        return f
    dm = 2 * L + 3 + 2 * 2 + 1 + (M - L) + (M - 2)            # numerator degree of the Massey (1,2,3) component
    dnum = dm + 2
    Gm = mul_poly_mat(Gp, dnum - 7); Bt, ix = nbasis(dnum - 7)
    Phi = S1.left_inverse_row(Gm, [ix[(2, M - 1, M - 1, M - 1)]])[0]
    T = np.zeros((4, len(ths), 3, 3, len(S)), np.int64)            # [n, t, i, j, s]
    for i in range(3):
        for t in range(len(ths)):
            for j in range(3):
                f = comp123(i, t, j)
                if not f: continue
                for si in range(len(S)):
                    for n in range(4):
                        if S[si][n]:
                            T[n, t, i, j, si] = int(Phi @ to_vec(poly_mul(f, S[si][n]), dnum) % P)
    log('4-point traces', round(time.time() - t0, 1))
    # Theta in 32 = (n, t); restrict to the complement of the p-image (from 12884a machinery)
    _, _, sctx = S1.run(log=lambda *a: None)
    img, comp = sctx['img'], sctx['comp']
    T32 = T.reshape(4 * len(ths), 3, 3, len(S))
    out['vanishes_on_p_image'] = bool(not (np.einsum('xijs,xk->kijs', T32, img) % P).any())
    TQ = T32[comp]
    out['shape'] = list(TQ.shape); out['nonzero'] = int((TQ % P != 0).sum())
    out['rank_Theta_flattening'] = rank(TQ.reshape(TQ.shape[0], -1))
    out['rank_s_flattening'] = rank(TQ.transpose(3, 0, 1, 2).reshape(TQ.shape[3], -1))
    out['time'] = round(time.time() - t0, 1)
    out['C_symmetric_in_family3_slots'] = bool(np.array_equal(T32 % P, T32.transpose(0, 2, 1, 3) % P))
    return TQ, out, dict(T32=T32, img=img, comp=comp)
if __name__ == '__main__':
    TQ, out, _ = run()
    print(json.dumps(out, indent=1))
    np.save(os.path.join(ROOT, 'data', f'explore_pass12884c_quartic_mass_p{P}.npy'), TQ)
    json.dump(dict(prime=P, **out), open(os.path.join(ROOT, 'data', f'explore_pass12884c_quartic_mass_p{P}.json'), 'w'), indent=1)
