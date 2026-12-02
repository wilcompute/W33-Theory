r"""Pass 12778 (caging check): caged couplings J -> |J| e^{i phi} carry a residual phase, i.e. a background flux in the effective Z3 model
(chiral clock model).  Spread of the nine topological-sector ground energies on 3x3 and 3x4 tori vs phi and g/J.
usage: py -3 analysis/explore_pass12778_chiral.py"""
import os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12775_potts.py"), encoding="utf-8").read().split("out = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12775_potts.py"), "__name__": "p"}; exec(src, G)
edges, e0, SECT = G["edges"], G["e0"], G["SECT"]
def diags_phi(Lx, Ly, phi):
    V = Lx * Ly; E = edges(Lx, Ly); dim = 3 ** V; idx = np.arange(dim)
    dig = lambda a: ((idx // 3 ** (V - 1 - a)) % 3)
    out = {q: np.zeros(dim) for q in SECT}
    for (u, w, s1, s2) in E:
        base = (dig(w) - dig(u)) % 3
        for q in SECT: out[q] += np.cos(2 * np.pi * ((base + q[0] * s1 + q[1] * s2) % 3) / 3 + phi)
    return V, out
res = []
for (Lx, Ly) in ((3, 3), (3, 4)):
    for phi_frac in (0.0, -0.4, -0.64, -1.0, -1.24):
        phi = phi_frac * 2 * np.pi / 3; V, D = diags_phi(Lx, Ly, phi)
        cl0 = None
        for x in (2.0, 2.65, 5.0, 20.0, 50.0):
            E00 = min(e0(V, D[q], 1.0, x) for q in SECT[:1]); Et = min(e0(V, D[q], 1.0, x) for q in SECT[1:])
            Es = sorted([e0(V, D[q], 1.0, x) for q in SECT])
            res.append(dict(L=f"{Lx}x{Ly}", phi_over_2pi3=phi_frac, g_over_J=x, sector_spread=Es[-1]-Es[0]))
            print(f"{Lx}x{Ly} phi={phi_frac:+.2f}(2pi/3) g/J={x}: sector spread {Es[-1]-Es[0]:.4f} J", flush=True)

json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12778_chiral.json"), "w"), indent=1)
