r"""Pass 12830b -- equal spacing in real time: explicit leapfrog vs the Euclidean transfer matrix.
Explicit leapfrog (and kick-drift-kick):  cos(w dt) = 1 - dt^2 q/2,  q = sum 4 sin^2(k_i/2) in [0, 12]: stable iff
dt^2 q < 4 for all k, i.e. dt < 2/sqrt(12) a = 0.577 a.  At dt = a the modes with q > 4 grow.
Euclidean nearest-neighbour action with tau = a: positive transfer matrix, dispersion cosh(E a) = 1 + q/2, real for all q,
E ~ |k| at small k (speed 1); the same relation holds for the transfer matrix of the gauge-fixed TT graviton sector, so
bare graviton and matter share the dispersion at all momenta.
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
n = 64; k = 2 * np.pi * np.arange(n) / n
K1, K2, K3 = np.meshgrid(k, k, k, indexing="ij")
q = 4 * (np.sin(K1 / 2) ** 2 + np.sin(K2 / 2) ** 2 + np.sin(K3 / 2) ** 2)
res = dict(dt_max_over_a=float(2 / np.sqrt(q.max())), unstable_fraction_at_dt_a=float(np.mean(q > 4)),
           transfer_matrix_energy_max=float(np.arccosh(1 + q.max() / 2)),
           small_k_speed_transfer=float(np.arccosh(1 + 4 * np.sin(0.005) ** 2 / 2) / 0.01))
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12830_courant_transfer.json"), "w"), indent=1)
