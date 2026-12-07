r"""Pass 12800 (2): the truncation law for SU(2) quantum links (Brower-Chandrasekharan-Wiese SO(5) construction).
The link Hilbert space is an SO(5) irrep; its 10 generators J_ab split into SO(4) = SU(2)_L x SU(2)_R (left/right colour-electric fields,
J_{mu nu}, mu,nu = 1..4) and the four link components U_mu = i J_{mu 5} / N.  For the rank-n symmetric (harmonic) irrep, C2(SO5) = n(n+3) and
the SO(4) content is (k/2, k/2), k = 0..n, so L^2 = R^2 = (k/2)(k/2+1).  With N^2 = n(n+3):
    sum_mu U_mu^2 = 1 - 2 (L^2 + R^2) / (n(n+3))        (unitarity defect quadratic in the colour-electric field, as e^2/S^2 for U(1)).
Plaquette -J Tr U_p ~ -2J prod(1 - delta_l/2) cos(F/2): each link in 4 plaquettes gives the induced electric term (U_ind/2) L^2 with
U_ind = 32 J / (n(n+3)); magnetic stiffness K = J/2 (Tr U_p ~ 2 - F^2/4).  Hence g^2_YM = sqrt(U_ind/K) = 8/sqrt(n(n+3)),
alpha_s = 2/(pi sqrt(n(n+3))) ~ 2/(pi n) at pure ring exchange (U(1) analogue: g^2 = 2/S, alpha = 1/(2 pi S)).
This script verifies the representation theory numerically (harmonic polynomials on R^5): the Casimir, the l = r content and the defect spectrum.
usage: py -3 analysis/explore_pass12800_su2.py"""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)

def monomials(n):
    return [m for m in itertools.product(range(n + 1), repeat=5) if sum(m) == n]

def J_matrix(a, b, mons, idx):
    M = np.zeros((len(mons), len(mons)))
    for j, m in enumerate(mons):                     # J_ab = x_a d_b - x_b d_a
        if m[b] > 0:
            t = list(m); t[b] -= 1; t[a] += 1; M[idx[tuple(t)], j] += m[b]
        if m[a] > 0:
            t = list(m); t[a] -= 1; t[b] += 1; M[idx[tuple(t)], j] -= m[a]
    return M

def laplacian(n, mons, idx):
    lo = monomials(n - 2) if n >= 2 else []; lidx = {m: i for i, m in enumerate(lo)}
    M = np.zeros((len(lo), len(mons)))
    for j, m in enumerate(mons):
        for c in range(5):
            if m[c] >= 2:
                t = list(m); t[c] -= 2; M[lidx[tuple(t)], j] += m[c] * (m[c] - 1)
    return M

rows = []
for n in range(1, 7):
    mons = monomials(n); idx = {m: i for i, m in enumerate(mons)}
    if n >= 2:
        Lp = laplacian(n, mons, idx); _, s, Vt = np.linalg.svd(Lp); K = Vt[(s > 1e-9).sum():].T
    else:
        K = np.eye(len(mons))
    dim = K.shape[1]; Kp = np.linalg.pinv(K)
    J = {(a, b): Kp @ J_matrix(a, b, mons, idx) @ K for a in range(5) for b in range(a + 1, 5)}
    C5 = -sum(Jab @ Jab for Jab in J.values()); C4 = -sum(J[(a, b)] @ J[(a, b)] for a in range(4) for b in range(a + 1, 4))
    U2 = -sum(J[(m, 4)] @ J[(m, 4)] for m in range(4)) / (n * (n + 3))
    ev5 = np.unique(np.round(np.linalg.eigvals(C5).real, 6)); ev4 = np.unique(np.round(np.linalg.eigvals(C4).real, 6))
    LR = ev4 / 2                                   # L^2 + R^2 = C2(SO4)/2 for (l,r) with C2(SO4) = 2(l(l+1)+r(r+1))
    defect = np.unique(np.round(1 - np.linalg.eigvals(U2).real, 6))
    pred_defect = np.unique(np.round([k * (k + 2) / (n * (n + 3)) for k in range(n + 1)], 6))
    rows.append(dict(n=n, dim=dim, dim_formula=(n + 1) * (n + 2) * (2 * n + 3) // 6, C2_SO5=ev5.tolist(), C2_SO4=ev4.tolist(), L2plusR2=LR.tolist(),
                     l_equals_r_content=[k * (k + 2) / 2 for k in range(n + 1)], defect=defect.tolist(), defect_pred=pred_defect.tolist(),
                     g2_YM=8 / np.sqrt(n * (n + 3)), alpha_s=2 / (np.pi * np.sqrt(n * (n + 3)))))
    print("n=%d dim %d (formula %d)  C2(SO5) %s  defect spectrum ok: %s  g2_YM %.3f  alpha_s %.4f" % (n, dim, rows[-1]["dim_formula"], ev5.tolist(),
          np.allclose(defect, pred_defect), rows[-1]["g2_YM"], rows[-1]["alpha_s"]))
json.dump(dict(rows=rows), open(os.path.join(ROOT, "data", "explore_pass12800_su2.json"), "w"), indent=1)
