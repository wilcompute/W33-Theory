r"""Pass 12830 -- fermion contribution to the induced Newton constant on the spacetime-symmetric (Euclidean hypercubic) lattice.
Normalisation (corrects pass 12829 by a factor 1/2): Gamma[h] = -1/2 <(h T)^2>_c ; for a real scalar the vertex is
-(nabla_x phi nabla_y phi) and two Wick contractions give chi_s = 1/2 mean[(2 s_x s_y)^2 G G].  Gradient part
+1/2 B k^2 h^2 matched to (1/32 pi G)(dh_xy)^2 gives 1/G = 16 pi B (B from the correctly normalised chi).
Wilson fermion D(q) = i sum gamma_mu sin q_mu + r sum (1 - cos q_mu), r = 1 (no doublers).  Metric coupling via the
vierbein (e_x^y = -h_xy/2) and the Wilson Laplacian (g^xy = -h_xy):  V = -(i/2)(gamma_x sin q_y + gamma_y sin q_x) - r s_x s_y,
s = 2 sin(q/2).  With p along tau or z the vertex is p-independent.  chi_f = - mean tr[V S(q) V S(q+p)].
Continuum heat-kernel weights: Dirac fermion = 2 real-scalar equivalents.
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s0 = np.eye(2); sx = np.array([[0, 1], [1, 0]]); sy = np.array([[0, -1j], [1j, 0]]); sz = np.array([[1, 0], [0, -1]])
gam = [np.kron(sx, s0), np.kron(sy, sx), np.kron(sy, sy), np.kron(sy, sz)]   # Euclidean, Hermitian, anticommuting
for a in range(4):
    for b in range(4):
        assert np.allclose(gam[a] @ gam[b] + gam[b] @ gam[a], 2 * (a == b) * np.eye(4))
def grid(n):
    q = (np.arange(n) + 0.5) * 2 * np.pi / n
    return np.meshgrid(q, q, q, q, indexing="ij")
def scalar_chi(pt, pz, n):
    Q = grid(n); s = lambda x: 2 * np.sin(x / 2)
    D1 = sum(s(x) ** 2 for x in Q)
    Qp = [Q[0] + pt, Q[1], Q[2], Q[3] + pz]
    D2 = sum(s(x) ** 2 for x in Qp)
    return 0.5 * float(np.mean((2 * s(Q[1]) * s(Q[2])) ** 2 / (D1 * D2)))
def fermion_chi(pt, pz, n, r=1.0):
    Q = grid(n); Qp = [Q[0] + pt, Q[1], Q[2], Q[3] + pz]
    def S(QQ):
        sn = [np.sin(x) for x in QQ]; W = r * sum(1 - np.cos(x) for x in QQ)
        den = sum(x ** 2 for x in sn) + W ** 2
        M = -1j * sum(sn[m][..., None, None] * gam[m] for m in range(4)) + W[..., None, None] * np.eye(4)
        return M / den[..., None, None]
    s = lambda x: 2 * np.sin(x / 2)
    V = -0.5j * (np.sin(Q[2])[..., None, None] * gam[1] + np.sin(Q[1])[..., None, None] * gam[2]) \
        - (r * s(Q[1]) * s(Q[2]))[..., None, None] * np.eye(4)
    A = np.einsum("...ab,...bc,...cd,...da->...", V, S(Q), V, S(Qp))
    return float(-np.mean(A).real)
res = {}
n = 24; e = 0.12
c0s = scalar_chi(0, 0, n); c0f = fermion_chi(0, 0, n)
Bs_t = -(scalar_chi(e, 0, n) - c0s) / e ** 2; Bs_z = -(scalar_chi(0, e, n) - c0s) / e ** 2
Bf_t = -(fermion_chi(e, 0, n) - c0f) / e ** 2; Bf_z = -(fermion_chi(0, e, n) - c0f) / e ** 2
res = dict(n=n, scalar=dict(B_tau=Bs_t, B_z=Bs_z, inv_G_per_real_scalar=16 * np.pi * Bs_z),
           wilson_dirac=dict(B_tau=Bf_t, B_z=Bf_z, c_g_squared=Bf_z / Bf_t, inv_G_per_dirac=16 * np.pi * Bf_z),
           dirac_over_scalar=Bf_z / Bs_z, continuum_dirac_over_scalar=2.0)
rho_weyl = res["dirac_over_scalar"] / 2                  # scalar-equivalents per Weyl fermion on this lattice
chiral = 2 + rho_weyl; vector = -4 + rho_weyl            # gauge vector keeps continuum weight (-2/3)/(1/6) = -4
neq = 405 * chiral + 64 * vector
invG = neq * 16 * np.pi * Bs_z
res["explicit_model"] = dict(weyl_scalar_equivalents_lattice=rho_weyl, scalar_equivalents_total=neq,
                             Mbar_times_a=float(np.sqrt(invG / (8 * np.pi))), continuum_weights_Mbar_a=float(np.sqrt(1023 * 16 * np.pi * Bs_z / (8 * np.pi))),
                             link_Mbar_a=12.8)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12830_lattice_fermion_G.json"), "w"), indent=1)

# Wilson-parameter dependence of the fermion weight (non-universal Lambda^2 coefficient)
rows = {}
for r in (0.5, 1.0, 1.5):
    c0 = fermion_chi(0, 0, 20, r); B = -(fermion_chi(0, e, 20, r) - c0) / e ** 2
    c0s20 = scalar_chi(0, 0, 20); Bs20 = -(scalar_chi(0, e, 20) - c0s20) / e ** 2
    rows[str(r)] = dict(dirac_over_scalar=B / Bs20)
res["wilson_r_dependence_n20"] = rows
print(rows)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12830_lattice_fermion_G.json"), "w"), indent=1)
