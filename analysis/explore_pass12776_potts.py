r"""Pass 12776 (2): width-3 first-order diagnostics for the twisted Z3 clock model (Pass 12774/12775 reduction).
For 2x4, 2x5, 2x6, 3x3, 3x4: g*/J, steepness abs(dr/dg) at g* (+-0.05), and the jump of the per-site transverse order parameter
m = -(1/V) dE0/dg across g* (finite differences at g* +- 0.1), i.e. the latent-heat proxy.  First order: steepness and jump sharpen with V
at fixed width; continuous: they saturate.  (3x5 from the running Pass 12775 job is merged if its log shows it.)
usage: py -3 analysis/explore_pass12776_potts.py"""
import json, os, time
import numpy as np
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
G = {"__file__": os.path.join(HERE, "explore_pass12775_potts.py"), "__name__": "x"}
exec(open(os.path.join(HERE, "explore_pass12775_potts.py"), encoding="utf-8").read().split("out = {}")[0], G)
diags, e0, SECT = G["diags"], G["e0"], G["SECT"]
out = {}
for (Lx, Ly) in ((2, 4), (2, 5), (3, 3), (2, 6), (3, 4)):
    t0 = time.time(); V, D = diags(Lx, Ly)
    cl = min(float(2 * D[(0, 0)].max() - 2 * D[q].max()) for q in SECT[1:])
    cache = {}
    def E(x):
        if x not in cache:
            cache[x] = (e0(V, D[(0, 0)], 1.0, x), min(e0(V, D[q], 1.0, x) for q in SECT[1:]))
        return cache[x]
    r = lambda x: (E(x)[1] - E(x)[0]) / cl
    gs = brentq(lambda x: r(x) - 0.5, 1.8, 3.4, xtol=1e-4)
    steep = abs(r(gs + 0.05) - r(gs - 0.05)) / 0.1
    h = 0.02
    m = lambda x: -(E(x + h)[0] - E(x - h)[0]) / (2 * h) / V
    m_lo, m_hi = m(gs - 0.1), m(gs + 0.1)
    curv = (E(gs + 0.1)[0] - 2 * E(gs)[0] + E(gs - 0.1)[0]) / 0.01 / V
    out[f"{Lx}x{Ly}"] = dict(V=V, width=min(Lx, Ly), gstar_over_J=gs, steepness=steep, m_below=m_lo, m_above=m_hi, jump=m_hi - m_lo,
                             susceptibility_per_site=-curv)
    print(f"{Lx}x{Ly} V={V}: g*/J {gs:.4f}, steepness {steep:.4f}, m jump {m_hi-m_lo:.4f}, chi/V {-curv:.4f} ({time.time()-t0:.0f}s)", flush=True)
    del D
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12776_potts.json"), "w"), indent=1)
