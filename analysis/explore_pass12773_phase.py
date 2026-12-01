r"""Pass 12773 (2): deconfined-Higgs crossover of the Z3 gauge-Higgs model with dynamical matter on the 2x2 torus, in the (g, J) plane.
The 2x3 torus with matter in unitary gauge has 3^18 = 3.9e8 states (out of reach), so the scaling claim g* ~ 1.5 J of Pass 12772 is tested
instead across J: order parameter r = (E1 - E0) / (12 J), ~0 in the 9-sector (topological) regime and -> 1 in the Higgs regime (unique
ground state, gap 12J).  g* = g where r = 1/2 (log interpolation).  J in {0.05, 0.1, 12/49}, h/K = 0.1 (and 0.3 at J = 12/49).
usage: py -3 analysis/explore_pass12773_phase.py"""
import json, math, os, time, warnings
import numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
G = {"__file__": os.path.join(HERE, "explore_pass12772_matter.py"), "__name__": "x"}
exec(open(os.path.join(HERE, "explore_pass12772_matter.py"), encoding="utf-8").read(), G)
plaq, link, vmoves, NL, dim, roll = (G[k] for k in ("plaq", "link", "vmoves", "NL", "dim", "roll"))


def gap(J, h, g, v0=None):
    diag = -2 * plaq - 2 * J * link
    def mv(x):
        T = x.reshape([3] * NL); acc = np.zeros_like(T); acc2 = np.zeros_like(T)
        for a in range(NL):
            acc += np.roll(T, 1, axis=a) + np.roll(T, -1, axis=a)
        for m in vmoves:
            acc2 += roll(T, m) + roll(T, m, -1)
        return diag * x - h * acc.reshape(-1) - g * acc2.reshape(-1)
    w, v = eigsh(LinearOperator((dim, dim), matvec=mv, dtype=float), k=2, which="SA", v0=v0, tol=1e-8, ncv=30, maxiter=20000)
    o = np.argsort(w)
    return float(w[o[1]] - w[o[0]]), v[:, o[0]]


out = {"rows": [], "gstar": {}}
gs = (2.0, 1.0, 0.6, 0.4, 0.3, 0.2, 0.13, 0.08, 0.04, 0.0)
for J, h in ((0.05, 0.1), (0.1, 0.1), (12 / 49, 0.1), (12 / 49, 0.3)):
    rs = []; v0 = None
    for g in gs:
        t0 = time.time(); d, v0 = gap(J, h, g, v0)
        r = d / (12 * J); rs.append(r)
        out["rows"].append(dict(J=J, h=h, g=g, E1_E0=d, r=r))
        print(f"J={J:.4f} h={h} g={g:5.2f}: E1-E0 {d:.5f}, r = {r:.4f}  ({time.time()-t0:.0f}s)", flush=True)
    gstar = None
    for (g1, r1), (g2, r2) in zip(zip(gs, rs), zip(gs[1:], rs[1:])):
        if (r1 - 0.5) * (r2 - 0.5) <= 0 and g2 > 0:
            gstar = math.exp(math.log(g1) + (0.5 - r1) / (r2 - r1) * (math.log(g2) - math.log(g1))); break
    out["gstar"][f"J={J:.4f},h={h}"] = dict(gstar=gstar, gstar_over_J=gstar / J if gstar else None)
    print(f"  -> g* = {gstar} (g*/J = {gstar / J if gstar else None})", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12773_phase.json"), "w"), indent=1)
