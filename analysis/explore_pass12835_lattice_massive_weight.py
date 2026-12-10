r"""Pass 12835c -- lattice weight of a massive field in the induced Newton constant, f_lat(mu) = B(mu)/B(0), mu = m a,
on the spacetime-symmetric lattice; compared with the proper-time weight f_pt(x) = exp(-x) - x E1(x), x = m^2/Lambda^2.
If f_lat decays as a power of mu, the exponentially growing string tower cannot be summed in the lattice scheme: only
states below the lattice cutoff exist there, and the tower closure of pass 12834 is specific to the proper-time scheme.
"""
import json, os
import numpy as np
from scipy.special import exp1
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = lambda x: 2 * np.sin(x / 2)
def B(mu, n=24, e=0.12):
    q = (np.arange(n) + 0.5) * 2 * np.pi / n
    Q0, QX, QY, QZ = np.meshgrid(q, q, q, q, indexing="ij")
    D1 = s(Q0) ** 2 + s(QX) ** 2 + s(QY) ** 2 + s(QZ) ** 2 + mu ** 2
    V2 = (2 * s(QX) * s(QY)) ** 2
    chi = lambda pz: 0.5 * np.mean(V2 / (D1 * (s(Q0) ** 2 + s(QX) ** 2 + s(QY) ** 2 + s(QZ + pz) ** 2 + mu ** 2)))
    return -(chi(e) - chi(0)) / e ** 2
B0 = B(0.0)
rows = []
for mu in (0.25, 0.5, 1.0, 2.0, 3.0, 4.0, 6.0):
    rows.append(dict(mu=mu, f_lat=float(B(mu) / B0)))
mus = np.array([r["mu"] for r in rows[-3:]]); fl = np.array([r["f_lat"] for r in rows[-3:]])
slope = float(np.polyfit(np.log(mus), np.log(fl), 1)[0])
res = dict(rows=rows, large_mu_power=slope, proper_time_at_x_mu2=[dict(mu=r["mu"], f_pt=float(np.exp(-r["mu"] ** 2) - r["mu"] ** 2 * exp1(r["mu"] ** 2))) for r in rows])
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12835_lattice_massive_weight.json"), "w"), indent=1)
