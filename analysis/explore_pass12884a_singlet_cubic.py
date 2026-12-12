r"""Pass 12884a -- the singlet cubic 1_12 1_23 1_31 of the balanced Tian-Yau model (the 'M0, M1' pencil left open by the
parallel extension-quiver analysis a9780019a), computed by Cech cohomology on Sx.

Singlets: 1_ij = H^1(X, L_i - L_j).  D12 = a1-a2, D23 = a2-a3, D31 = a3-a1 on Sx; Sy parts -2H, H, H.  Koszul types (2,1,2):
  1_12 <- ker( H^0(Sx,D12-H) (x) H^2(Sy,-3H) -> H^0(Sx,D12) (x) H^2(Sy,-2H) ),  H^2(Sy,-3H) = H^0(Sy,2H)^*:
          S : Sym^2(y) -> H^0(D12-H) with  sum_k c_k x_k S(y_sk y_j) = 0  for all j             (cover dim 24 expected)
  1_31 <- ker( H^2(Sx,D31-H) -> H^2(Sx,D31) (x) H^0(Sy,H) ):  phi with x_k phi = 0 in H^2(D31)       (6 expected)
  1_23 <- H^1(Sx,D23) (x) H^0(Sy,H) / p H^1(Sx,D23-H):  Theta = (theta_n), theta_n ~ theta_n + c_sn x_sn theta'   (24)
Dolbeault reduction (as for the 27^3, the omega_12 term vanishes for degree reasons on Sx):
  lambda(S, phi, Theta) = sum_{k,n} c_k < S(y_sk y_n) e_k(phi) , theta_n >_Sx ,   delta e_k = x_k c(phi).
Representatives (all lines simple): D12 = 5H - Z12, D23 = 2H - Z23, D31 = -H - Z31, Z12+Z23+Z31 = div (x1^3+x2^3)(x1^3+x3^3).
Stable Cech cohomology (level-N cocycles modulo level-N' coboundaries).  Trace = coefficient of x0^2(x1x2x3)^(M-1) in the
(1,2,3) numerator (exact Laurent formula; agrees with full division)."""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from explore_pass12883_common import *
Z12 = ((10, 1), (12, 1), (17, 1), (19, 1), (21, 1), (26, 1)); Z23 = ((11, 1), (13, 1), (15, 1), (18, 1), (23, 1), (25, 1))
Z31 = ((9, 1), (14, 1), (16, 1), (20, 1), (22, 1), (24, 1))
CK = [1, 2, 3, 4]; SIG = [0, 1, 3, 2]
G = {(0, 0, 0, 0): 1}
for (i, j) in ((1, 2), (1, 3)):
    G = poly_mul(G, {tuple(3 if t == i else 0 for t in range(4)): 1, tuple(3 if t == j else 0 for t in range(4)): 1})
QUAD = [(a, b) for a in range(4) for b in range(a, 4)]
def qidx(a, b): return QUAD.index((min(a, b), max(a, b)))
def mono(e): return {tuple(e): 1}
def xk(k): return mono([1 if t == k else 0 for t in range(4)])
def left_inverse_row(Mt, target_rows):
    """for injective Mt (rows x cols): functional rows Phi with Phi @ (Mt h) = h[target] ; returns matrix (len(target) x rows)"""
    R, piv = rref(Mt.T)                       # row space of Mt^T
    # solve Mt^T Phi^T = e_target  -> Phi^T in column space; use solve per target
    out = []
    for t in target_rows:
        e = np.zeros(Mt.shape[1], np.int64); e[t] = 1
        x = solve(Mt.T % P, e); assert x is not None; out.append(x)
    return np.array(out)
def run(N_phi=4, N_e=6, N_th=2, log=print):
    t0 = time.time(); out = {}
    # ---- 1_12 : S ----
    b12 = ideal_deg_gen(Z12, 4); assert b12.shape[1] == 10
    X5 = [mulmono_mat(4, tuple(1 if t == k else 0 for t in range(4))) @ b12 % P for k in range(4)]
    rows = []
    for j in range(4):
        blk = np.zeros((X5[0].shape[0], 100), np.int64)
        for k in range(4):
            q = qidx(SIG[k], j)
            blk[:, q * 10:(q + 1) * 10] = (blk[:, q * 10:(q + 1) * 10] + CK[k] * X5[k]) % P
        rows.append(blk)
    Sker = nullspace(np.vstack(rows)); out['dim_1_12'] = int(Sker.shape[1]); log('1_12 dim', Sker.shape[1])
    # ---- 1_31 : phi ----
    Cphi = Cech(Z31, -2, N_phi); Rphi, _, _ = stable_reps(Cphi, 2, N_e); out['h2_D31mH'] = int(Rphi.shape[1]); log('H2(D31-H)', Rphi.shape[1], round(time.time() - t0, 1))
    zeta = ideal_deg_gen(tuple(sorted(dict(Z12 + Z23).items())), 6); out['h0_K_minus_D31'] = int(zeta.shape[1]); assert zeta.shape[1] == 1
    zeta = vec_poly(zeta[:, 0], 6)
    phis = [Cphi.split(2, Cphi.amb_vec(2, Rphi[:, t])) for t in range(Rphi.shape[1])]
    Kmat = np.zeros((4, len(phis)), np.int64)
    for t, c in enumerate(phis):
        for k in range(4):
            w = {J: (divide(poly_mul(poly_mul(f, xk(k)), zeta), G, 6) if f else {}) for J, f in c.items()}
            Kmat[k, t] = trace_fast(w, N_phi)
    phik = nullspace(Kmat); out['dim_1_31'] = int(phik.shape[1]); log('1_31 dim', phik.shape[1])
    # ---- e_k at level N_e ----
    Ce = Cech(Z31, -1, N_e); De = Ce.delta(1)
    rhs = []
    for a in range(phik.shape[1]):
        coeffs = phik[:, a]
        c = {}
        for t in range(len(phis)):
            if coeffs[t] % P: c = add(c, phis[t], int(coeffs[t]))
        for k in range(4):
            xc = {}
            for J, f in c.items():
                lift = [0] * 4
                for l in J: lift[l] = N_e - N_phi
                xc[J] = poly_mul(poly_mul(f, xk(k)), mono(lift)) if f else {}
            rhs.append(np.concatenate([to_vec(xc[J], Ce.deg[2]) if xc[J] else np.zeros(Ce.amb[2], np.int64) for J in SUBSETS[2]]))
    Aug = np.concatenate([De % P, np.array(rhs).T % P], 1)
    R, piv = rref(Aug); nB = De.shape[1]
    assert all(p_ < nB for p_ in piv), 'x_k phi not exact at level N_e'
    E12 = {}                                   # (a,k) -> numerator vector of e_{(1,2)} component (degree 2N_e - 1)
    for idx in range(len(rhs)):
        x = np.zeros(nB, np.int64)
        for i, pc in enumerate(piv): x[pc] = R[i, nB + idx]
        ev = Ce.amb_vec(1, x)
        j12 = SUBSETS[1].index((1, 2))
        E12[(idx // 4, idx % 4)] = ev[j12 * Ce.amb[1]:(j12 + 1) * Ce.amb[1]]
    log('e_k solved', round(time.time() - t0, 1))
    # ---- 1_23 : theta ----
    Cth = Cech(Z23, 2, N_th); Rth, _, _ = stable_reps(Cth, 1, N_th + 2); out['h1_D23'] = int(Rth.shape[1])
    ths = [Cth.split(1, Cth.amb_vec(1, Rth[:, t])) for t in range(Rth.shape[1])]
    # ---- trace functional: level M = N_e + N_th; component (1,2,3): num = u * e_(12) * th_(23) * x1^(M-N_e) x3^(M-N_th)
    M = N_e + N_th; dnum = 4 + Ce.deg[1] + Cth.deg[1] + (M - N_e) + (M - N_th)
    Gm = mul_poly_mat(G, dnum - 6); Bt, ix = nbasis(dnum - 6)
    Phi = left_inverse_row(Gm, [ix[(2, M - 1, M - 1, M - 1)]])[0]          # functional on R_dnum
    log('division functional', round(time.time() - t0, 1))
    du_e = 4 + Ce.deg[1]
    psi = []
    for th in ths:
        f = poly_mul(th[(2, 3)], mono([0, M - N_e, 0, M - N_th])) if th[(2, 3)] else {}
        psi.append((Phi @ mul_poly_mat(f, du_e) % P) if f else np.zeros(len(nbasis(du_e)[0]), np.int64))
    U = [mul_poly_mat(vec_poly(b12[:, u], 4), Ce.deg[1]) for u in range(10)]
    E = np.zeros((10, 4, phik.shape[1], len(ths)), np.int64)
    for u in range(10):
        for (a, k), ev in E12.items():
            ue = U[u] @ ev % P
            for t in range(len(ths)): E[u, k, a, t] = int(psi[t] @ ue % P)
    log('elementary traces', round(time.time() - t0, 1))
    # ---- assemble lambda(S, phi, Theta) with Theta = (n, theta_t) in 32 dims ----
    nS = Sker.shape[1]; Lam = np.zeros((nS, phik.shape[1], 4 * len(ths)), np.int64)
    for s in range(nS):
        Sm = Sker[:, s].reshape(10, 10)          # Sm[q, u]
        for k in range(4):
            for n in range(4):
                coef = Sm[qidx(SIG[k], n)] * CK[k] % P                 # over u
                Lam[s, :, n * len(ths):(n + 1) * len(ths)] = (Lam[s, :, n * len(ths):(n + 1) * len(ths)] + np.einsum('u,uat->at', coef, E[:, k]) ) % P
    # ---- image of p H^1(D23-H) in the 32-dim Theta space: check lambda vanishes on it ----
    Cp = Cech(Z23, 1, N_th + 1); Rp, _, _ = stable_reps(Cp, 1, N_th + 3); out['h1_D23mH'] = int(Rp.shape[1])
    Cbig = Cech(Z23, 2, N_th + 2)
    Bb = Cbig.delta(0)
    TH = np.array([lift_cochain(Cth, 1, Cth.amb_vec(1, Rth[:, t]), Cbig)[0] for t in range(Rth.shape[1])]).T
    A = np.concatenate([TH, Bb], 1)
    img = []
    for t in range(Rp.shape[1]):
        thp = Cp.split(1, Cp.amb_vec(1, Rp[:, t]))
        vec = np.zeros(4 * len(ths), np.int64)
        for n in range(4):
            i = SIG[n]
            w = {J: (poly_mul(poly_mul(f, xk(i)), mono([1 if l in J else 0 for l in range(4)])) if f else {}) for J, f in thp.items()}
            v = np.concatenate([to_vec(w[J], Cbig.deg[1]) if w[J] else np.zeros(Cbig.amb[1], np.int64) for J in SUBSETS[1]])
            x = solve(A, v); assert x is not None
            vec[n * len(ths):(n + 1) * len(ths)] = CK[i] * x[:len(ths)] % P
        img.append(vec)
    img = np.array(img).T
    out['image_rank'] = rank(img)
    vanish = np.einsum('sat,ti->sai', Lam, img) % P
    out['lambda_vanishes_on_p_image'] = bool(not vanish.any())
    # quotient coordinates for Theta: complement of the image
    Rimg, pivimg = rref(img.T); comp = [c for c in range(4 * len(ths)) if c not in pivimg]
    LamQ = Lam[:, :, comp]
    out['dims'] = list(LamQ.shape)
    out['nonzero'] = int((LamQ % P != 0).sum())
    out['flattening_ranks'] = [rank(LamQ.reshape(LamQ.shape[0], -1)), rank(LamQ.transpose(1, 0, 2).reshape(LamQ.shape[1], -1)),
                               rank(LamQ.transpose(2, 0, 1).reshape(LamQ.shape[2], -1))]
    out['time'] = round(time.time() - t0, 1)
    return LamQ, out, dict(Sker=Sker, phik=phik, Rth=Rth, comp=comp, img=img, Lam=Lam)
if __name__ == '__main__':
    LamQ, out, _ = run()
    print(json.dumps(out, indent=1))
    np.save(os.path.join(ROOT, 'data', f'explore_pass12884a_singlet_cubic_p{P}.npy'), LamQ)
    json.dump(dict(prime=P, **out), open(os.path.join(ROOT, 'data', f'explore_pass12884a_singlet_cubic_p{P}.json'), 'w'), indent=1)
