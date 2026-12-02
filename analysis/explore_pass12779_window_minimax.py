r"""Pass 12779 (addendum): robust exact caging of the ORIGINAL SM code.  Point-targeted optimisation of the exact |J(theta; g)| finds exact
zeros at any chosen g but is fine-tuned (Pass 12779 exactopt).  Here minimise the minimax window objective max_{g in W} log|J(theta; g)|, W = {0.15,
0.2, 0.25, 0.3}, over continuous link phases (Powell, starts from the Z3 optimum and perturbations), and report g_m/|J| on 0.05-0.3.
usage: py -3 analysis/explore_pass12779_window.py"""
import json, os, io, contextlib
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12778_cage.py"), encoding="utf-8").read().split("\ndef disc_search")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12778_cage.py"), "__name__": "c"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
levels_phase, matter_levels, nullspace_mod, rowspace, GX, c = (G[k] for k in ("levels_phase", "matter_levels", "nullspace_mod", "rowspace", "GX", "c"))
CAGE = json.load(open(os.path.join(ROOT, "data", "explore_pass12778_cage.json")))
W3 = np.exp(2j * np.pi / 3) ** np.arange(3); gs = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3]; WIN = [0.15, 0.2, 0.25, 0.3]
SA = GX % 3; SB = nullspace_mod(np.vstack([SA, c]) % 3, 3) % 3
KA = nullspace_mod(SA, 3) % 3; KB = nullspace_mod(SB, 3) % 3
RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
dA = min((v != 0).sum() for v in lA); dB = min((v != 0).sum() for v in lB)
vA = next(v for v in lA if (v != 0).sum() == dA); vB = next(v for v in lB if (v != 0).sum() == dB and int(vA @ v) % 3 == 1)
_, lm = matter_levels(SA, SB, gs, vB); gm = (0.5 * (lm[:, 1] + lm[:, 2]) - lm[:, 0]) / 3
J_of = lambda th, gg: 2 * np.abs(levels_phase(SB, SA, [g / 2 for g in gg], vA, th) @ W3) / 3
f = lambda th: float(np.max(np.log(J_of(th, WIN) + 1e-30)))
th0 = 2 * np.pi * np.array(CAGE["original"]["best"]["k"]) / 3; n = len(th0)
best = None
for s in range(6):
    x0 = th0 + (np.random.default_rng(100 + s).normal(0, 0.4, n) if s else 0)
    o = minimize(f, x0, method="Powell", options=dict(maxfev=3000, xtol=1e-4, ftol=1e-7))
    if best is None or o.fun < best.fun: best = o
    print(f"start {s}: objective {o.fun:.3f}", flush=True)
J = J_of(best.x, gs); Z3 = CAGE["original"]["best"]["ratio"]
print("Z3 pattern ratios:      " + ", ".join(f"{g}:{x:.2f}" for g, x in zip(gs, Z3)), flush=True)
print("window-optimal ratios:  " + ", ".join(f"{g}:{x:.3g}" for g, x in zip(gs, gm / J)), flush=True)
json.dump(dict(window=WIN, theta=best.x.tolist(), g=gs, ratio=(gm / J).tolist(), ratio_Z3=Z3), open(os.path.join(ROOT, "data", "explore_pass12779_window_minimax.json"), "w"), indent=1)
