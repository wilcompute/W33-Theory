r"""Pass 12829 -- induced graviton speed on a discrete-time lattice with temporal spacing tau (spatial spacing 1).
Euclidean scalar: D(q) = (2 sin(q0/2)/tau)^2 + sum_i (2 sin(q_i/2))^2.  TT response chi(w_E, k) with w_E the physical
Euclidean frequency (q0 = w_E tau).  c_g^2 = (coefficient of k^2) / (coefficient of w_E^2).  tau -> 0 is the Hamiltonian
limit (0.417, pass 12828); tau = 1 should give exactly 1 by the tau <-> z exchange symmetry.
Also: the bare discrete-time graviton (kick-drift-kick, parallel c499e08ee) has cos(w dt) = 1 - dt^2 q/2 with
q = sum 4 sin^2(k/2): small-k speed 1 for any dt, so with dt = a bare and induced cones coincide.
Also: induced Newton constant per minimally coupled real scalar in this scheme, 1/G = 16 pi B (lattice units, a = 1),
from matching (1/32 pi G) k^2 h_xy^2 to (1/2) B k^2 h_xy^2.
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def chiE(w, kz, tau, n=36, nt=None):
    nt = nt or max(16, int(round(n / tau)))
    q = (np.arange(n) + 0.5) * 2 * np.pi / n; q0 = (np.arange(nt) + 0.5) * 2 * np.pi / nt
    Q0, QX, QY, QZ = np.meshgrid(q0, q, q, q, indexing="ij")
    s = lambda x: 2 * np.sin(x / 2)
    D1 = (s(Q0) / tau) ** 2 + s(QX) ** 2 + s(QY) ** 2 + s(QZ) ** 2
    D2 = (s(Q0 + w * tau) / tau) ** 2 + s(QX) ** 2 + s(QY) ** 2 + s(QZ + kz) ** 2
    V2 = (2 * s(QX) * s(QY)) ** 2
    return 0.5 * float(np.mean(V2 / (D1 * D2)))      # two Wick contractions (normalisation fix, pass 12830)
res = dict(rows={})
e = 0.08
for tau in (0.25, 0.5, 0.75, 1.0, 1.5):
    c0 = chiE(0, 0, tau)
    Bw = -(chiE(e, 0, tau) - c0) / e ** 2; Bk = -(chiE(0, e, tau) - c0) / e ** 2
    res["rows"][str(tau)] = dict(B_w=Bw, B_k=Bk, c_g_squared=Bk / Bw)
    print(tau, res["rows"][str(tau)], flush=True)
B1 = res["rows"]["1.0"]["B_k"]
res["induced_inverse_G_per_scalar_lattice_units"] = 16 * np.pi * B1
# total with the explicit model's content in scalar-equivalents: Sigma = 170.5 with scalar weight 1/6 -> 6*Sigma scalars
nscal = 6 * 170.5
invG = nscal * 16 * np.pi * B1           # in units 1/a^2
Mbar_a = np.sqrt(invG / (8 * np.pi))
res["explicit_model"] = dict(scalar_equivalents=nscal, inverse_G_a2=invG, Mbar_times_a=Mbar_a,
                             inverse_a_GeV=2.435e18 / Mbar_a, link_scale_inverse_a_GeV=1.9e17, link_Mbar_a=12.8)
print(json.dumps(res["explicit_model"], indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12829_anisotropic_cone.json"), "w"), indent=1)
