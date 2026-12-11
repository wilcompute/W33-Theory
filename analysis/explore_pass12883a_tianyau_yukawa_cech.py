r"""Pass 12883a -- the holomorphic Yukawa coupling 27_1 27_2 27_3 of the balanced three-family Tian-Yau line-bundle sum
(pass 12882) computed exactly (mod p) by Cech cohomology on the cubic surface Sx.

Reduction (Koszul + Kuenneth, X = (1,1) divisor in Sx x Sy).  For L1 = (a1|-Hy), L2 = (a2|Hy), L3 = (a3|0):
  nu1 in H^1(X,L1) <- ker( p : H^0(Sx,a1-H) (x) H^2(Sy,-2H) -> H^0(Sx,a1) (x) H^2(Sy,-H) )   (type 2)
  nu2 in H^1(X,L2) <- H^2(Sx,a2-H) (x) H^0(Sy,O)                                              (type 2)
  nu3 in H^1(X,L3) <- H^1(Sx,a3)   (x) H^0(Sy,O)                                              (type 1)
With p = sum_k c_k x_k y_sigma(k) and H^2(Sy,-2H) = H^0(Sy,H)^*, nu1 is a 4-tuple s'_k in H^0(a1-H) with sum_k x_k s'_k = 0,
and the Dolbeault computation of int_A mu nu1^ omega2 nu3^ reduces to a Massey product on Sx:
  lambda = < sum_k s'_k e_k , theta >,   delta(e_k) = x_k c(phi)  (Cech: x_k phi is exact because H^2(a2) = 0),
the pairing H^1(-a3-H) x H^1(a3) -> H^2(K_S) = C (Serre).  (Equivalently: X -> Sx is a plane-cubic fibration,
R^1 pi_* O_X = K_S, H^1(X,L1) = H^0(Sx, a1 (x) V^* (x) K), V = pi_* O_X(Hy).)
Divisors (pass 12882 marking, lines of fermat_lines()): a1 = 3H - (l10+l11+l13), a2 = -(l12+l13+l15), a3 = H - 2(l9+l10+l16),
Z1+Z2+Z3 = div G, G = (x0+x2)(x1+x3)(x1+w x3)^2.  Cech complexes on U_k = {x_k != 0}, field F_p (p = 10009, also re-run mod a
second prime), trace by the residue (delta w)_{0123} = F q, coefficient of (x0x1x2x3)^{M-1}; validated on the Serre pairing
H^0(O(1)) x H^2(O(-2)) (identity) and on coboundaries (trace 0)."""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explore_pass12883_common as cm
from explore_pass12883_common import *
def run(N=2, Np=None):
    Np = Np or N
    Z1 = ((10, 1), (11, 1), (13, 1)); Z2 = ((12, 1), (13, 1), (15, 1)); Z3 = ((9, 2), (10, 2), (16, 2))
    w = W
    G = poly_mul(poly_mul({(1, 0, 0, 0): 1, (0, 0, 1, 0): 1}, {(0, 1, 0, 0): 1, (0, 0, 0, 1): 1}),
                 poly_mul({(0, 1, 0, 0): 1, (0, 0, 0, 1): w}, {(0, 1, 0, 0): 1, (0, 0, 0, 1): w}))
    out = {}
    # nu1: kernel tuples
    b1 = ideal_deg(Z1, 2); assert b1.shape[1] == 3
    blocks = []
    for k in range(4):
        e = [0] * 4; e[k] = 1; blocks.append(mulmono_mat(2, tuple(e)) @ b1 % P)
    Kt = nullspace(np.concatenate(blocks, 1)); out['nu1_dim'] = int(Kt.shape[1])
    S1 = []
    for t in range(Kt.shape[1]):
        S1.append([vec_poly(b1 @ Kt[3 * k:3 * k + 3, t] % P, 2) for k in range(4)])
    # nu2: H^2(a2 - H)
    C2m = Cech(Z2, -1, N); _, _, R2 = C2m.cohomology(2); out['nu2_dim'] = int(R2.shape[1])
    C2 = Cech(Z2, 0, Np); D2 = C2.delta(1)
    # nu3: H^1(a3)
    C3 = Cech(Z3, 1, N); _, _, R3 = C3.cohomology(1); out['nu3_dim'] = int(R3.shape[1])
    thetas = [C3.split(1, C3.amb_vec(1, R3[:, t])) for t in range(R3.shape[1])]
    Y = np.zeros((len(S1), R2.shape[1], R3.shape[1]), np.int64)
    for b in range(R2.shape[1]):
        c = C2m.split(2, C2m.amb_vec(2, R2[:, b]))
        E = []
        for k in range(4):
            e = [0] * 4; e[k] = 1
            xc = {}
            for J, f in c.items():
                lift = [0] * 4
                for l in J: lift[l] = Np - N
                xc[J] = poly_mul(poly_mul(f, {tuple(e): 1}), {tuple(lift): 1}) if f else {}
            rhs = np.concatenate([to_vec(xc[J], C2.deg[2]) if xc[J] else np.zeros(C2.amb[2], np.int64) for J in SUBSETS[2]])
            sol = solve(D2, rhs); assert sol is not None, 'x_k phi not exact at this level'
            E.append(C2.split(1, C2.amb_vec(1, sol)))
        for a in range(len(S1)):
            Bc = {}
            for k in range(4):
                Bc = add(Bc, scale(E[k], S1[a][k]))
            for t, th in enumerate(thetas):
                prod, M = cup(Bc, Np, 1, th, N, 1)
                wq = {J: divide(f, G, 4) if f else {} for J, f in prod.items()}
                Y[a, b, t] = trace(wq, M)
    ctx = dict(S1=S1, C2m=C2m, R2=R2, C3=C3, R3=R3, N=N, Z=(Z1, Z2, Z3))
    return Y, out, ctx
if __name__ == '__main__':
    t0 = time.time()
    Y, out, _ = run(2)
    print('dims', out, 'time', round(time.time() - t0, 1))
    print('Yukawa tensor (cover) mod', P); print(Y)
    flat = {'s|phi theta': rank(Y.reshape(3, 9)), 'phi|s theta': rank(Y.transpose(1, 0, 2).reshape(3, 9)),
            'theta|s phi': rank(Y.transpose(2, 0, 1).reshape(3, 9))}
    print('flattening ranks', flat, 'nonzero entries', int((Y % P != 0).sum()))
    json.dump(dict(prime=P, dims=out, Y=Y.tolist(), flattening_ranks=flat, nonzero=int((Y % P != 0).sum())),
              open(os.path.join(ROOT, 'data', 'explore_pass12883a_tianyau_yukawa_cech.json'), 'w'), indent=1)
