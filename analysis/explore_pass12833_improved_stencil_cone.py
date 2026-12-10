r"""Pass 12833c -- induced graviton speed with the improved spatial stencil (parallel edc149526) at dt = a.
Euclidean form of leapfrog in time (standard 2 sin(q0/2)) and improved spatial derivative p(k) = 2 sin(k/2)(2 + cos k)/3.
Scalar loop: chi = 1/2 mean[(2 p_x p_y)^2 / (D D')],  D = s0^2 + sum_i p_i^2.  c_g^2 = B_z / B_tau.
Also the symmetric control (improved stencil in time as well) which must give 1.
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
std = lambda x: 2 * np.sin(x / 2)
imp = lambda x: 2 * np.sin(x / 2) * (2 + np.cos(x)) / 3
def chi(pt, pz, tder, n=36):
    q = (np.arange(n) + 0.5) * 2 * np.pi / n
    Q0, QX, QY, QZ = np.meshgrid(q, q, q, q, indexing="ij")
    D1 = tder(Q0) ** 2 + imp(QX) ** 2 + imp(QY) ** 2 + imp(QZ) ** 2
    D2 = tder(Q0 + pt) ** 2 + imp(QX) ** 2 + imp(QY) ** 2 + imp(QZ + pz) ** 2
    return 0.5 * float(np.mean((2 * imp(QX) * imp(QY)) ** 2 / (D1 * D2)))
res = {}
e = 0.08
for name, tder in (("leapfrog_time_improved_space", std), ("improved_both_symmetric", imp)):
    c0 = chi(0, 0, tder)
    Bt = -(chi(e, 0, tder) - c0) / e ** 2; Bz = -(chi(0, e, tder) - c0) / e ** 2
    res[name] = dict(B_tau=Bt, B_z=Bz, c_g_squared=Bz / Bt)
    print(name, res[name], flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12833_improved_stencil_cone.json"), "w"), indent=1)
