r"""Pass 12828 -- matter in the constraint algebra induces a relativistic TT graviton; how close to the matter cone?
One real massless lattice scalar, H = 1/2 pi^2 + 1/2 sum_i (nabla_i phi)^2, dispersion w_q^2 = sum s_i^2, s_i = 2 sin(q_i/2).
TT metric h_xy (k along z) couples as h_xy T_xy, T_xy = nabla_x phi nabla_y phi (conserved stress tensor; the metric
contact term removes chi(0,0) by the Ward identity).  Ground-state response (pair creation):
   chi(w,k) = (1/N) sum_q (2 s_x s_y)^2 (w_q + w_q') / (2 w_q w_q' ((w_q + w_q')^2 - w^2)),   q' = q + k z.
Induced quadratic action for h:  (B' w^2 - B k^2) h^2 with B = -d chi/d(k^2), B' = d chi/d(w^2) at 0.
Induced graviton speed^2  c_g^2 = B / B'  (matter speed 1).  The k^4 link term (z=3) is subleading once B > 0.
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def chi(w, kz, n=96):
    q = (np.arange(n) + 0.5) * 2 * np.pi / n
    QX, QY, QZ = np.meshgrid(q, q, q, indexing="ij")
    sx, sy = 2 * np.sin(QX / 2), 2 * np.sin(QY / 2)
    sz, szp = 2 * np.sin(QZ / 2), 2 * np.sin((QZ + kz) / 2)
    wq = np.sqrt(sx ** 2 + sy ** 2 + sz ** 2); wqp = np.sqrt(sx ** 2 + sy ** 2 + szp ** 2)
    V2 = (2 * sx * sy) ** 2
    return float(np.mean(V2 * (wq + wqp) / (2 * wq * wqp * ((wq + wqp) ** 2 - w ** 2))))
res = {}
for n in (64, 96, 128):
    e = 0.05
    c0 = chi(0, 0, n)
    B = -(chi(0, e, n) - c0) / e ** 2
    Bp = (chi(e, 0, n) - c0) / e ** 2
    res[f"n={n}"] = dict(chi0=c0, B=B, Bprime=Bp, c_g_squared=B / Bp)
    print(n, res[f"n={n}"], flush=True)
res["reading"] = ("B > 0: matter loops induce a positive k^2 gradient term (and B' > 0 a kinetic term), so the TT graviton is "
                  "relativistic (z=1) at small k. c_g^2 = B/B' differs from 1 by the lattice anisotropy of UV-dominated loops: "
                  "the common light cone must be fixed by the lattice dispersion of matter, not automatic.")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12828_induced_graviton.json"), "w"), indent=1)

# ---- regulator dependence: exact linear dispersion on the cubic zone (SLAC-type) and a spherical cutoff
def chi_reg(w, kz, kind, n=96):
    q = (np.arange(n) + 0.5) / n * 2 * np.pi - np.pi
    QX, QY, QZ = np.meshgrid(q, q, q, indexing="ij")
    sx, sy, sz, szp = QX, QY, QZ, QZ + kz
    wq = np.sqrt(sx ** 2 + sy ** 2 + sz ** 2); wqp = np.sqrt(sx ** 2 + sy ** 2 + szp ** 2)
    mask = np.ones_like(wq) if kind == "slac_cube" else (wq < np.pi).astype(float)
    V2 = (2 * sx * sy) ** 2
    return float(np.mean(mask * V2 * (wq + wqp) / (2 * wq * wqp * ((wq + wqp) ** 2 - w ** 2))))
for kind in ("slac_cube", "spherical"):
    e = 0.05
    c0 = chi_reg(0, 0, kind); B = -(chi_reg(0, e, kind) - c0) / e ** 2; Bp = (chi_reg(e, 0, kind) - c0) / e ** 2
    res[kind] = dict(B=B, Bprime=Bp, c_g_squared=B / Bp)
    print(kind, res[kind])
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12828_induced_graviton.json"), "w"), indent=1)

# ---- Euclidean spacetime lattice: chi_E(p) = (1/N) sum_q V^2 / (D(q) D(q+p)),  D = sum_mu s_mu^2 (mu = tau, x, y, z)
def chiE(p0, p3, n=40):
    q = (np.arange(n) + 0.5) * 2 * np.pi / n
    Q0, QX, QY, QZ = np.meshgrid(q, q, q, q, indexing="ij")
    s = lambda x: 2 * np.sin(x / 2)
    D1 = s(Q0) ** 2 + s(QX) ** 2 + s(QY) ** 2 + s(QZ) ** 2
    D2 = s(Q0 + p0) ** 2 + s(QX) ** 2 + s(QY) ** 2 + s(QZ + p3) ** 2
    V2 = (2 * s(QX) * s(QY)) ** 2
    return float(np.mean(V2 / (D1 * D2)))
e = 0.1; c0 = chiE(0, 0)
Bt = -(chiE(e, 0) - c0) / e ** 2; Bz = -(chiE(0, e) - c0) / e ** 2
res["euclidean_4d"] = dict(coef_p0sq=Bt, coef_pzsq=Bz, c_g_squared=Bz / Bt)
print("euclidean", res["euclidean_4d"])
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12828_induced_graviton.json"), "w"), indent=1)
