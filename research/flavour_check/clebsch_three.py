"""Pass 13022, part 5 (+2b).  (i) Is the lepton factor c (M_Delta = r k (c S + s |a|o)) one of the SO(10) Clebsch ratios available to a 10?
Single operators on 10 = (6,1,1)+(1,2,2): singlet 1, 54 -> D:Delta = 2:-3, 54^2 -> 4:9; (B-L)^2 and T3R^2 act on one block only.
So |c| in {1, 3/2, 9/4} (with either relative sign s); c = 3 would need a 4 of SU(4) (T15: lepton = -3 x quark), excluded for partners by P13012.
Fits with c, s fixed, several random starts (as fit1), c=3 control.  (ii) Delta(54) also allows d * diag(a) in M_Delta: fit with d free."""
import json, math, sys
import numpy as np
from scipy.optimize import least_squares
import independent as I
best = json.load(open("independent_fit.json"))[0][1]; xu, sp = best["xu"], best["sp"]; p0 = np.array(best["p"])
XS = np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]
def fitcs(c, s, seeds=6):
    out = []
    for seed in range(seeds):
        rng = np.random.default_rng(100 + seed)
        I.FAST = True; pre = []
        for _ in range(12):
            try: q = least_squares(lambda z: I.residuals(z, xu, sp, c, s, te=.05), I.start(rng, xu), x_scale=XS, max_nfev=200, loss='soft_l1', f_scale=10.); pre.append((q.cost, q.x))
            except Exception: pass
        I.FAST = False
        st = min(pre, key=lambda z: z[0])[1] if seed else p0
        try:
            b = least_squares(lambda z: I.residuals(z, xu, sp, c, s), st, x_scale=XS, diff_step=1e-5, max_nfev=80, loss="soft_l1", f_scale=10.)
            b = least_squares(lambda z: I.residuals(z, xu, sp, c, s), b.x, x_scale=XS, diff_step=1e-5, max_nfev=80); out.append(2 * b.cost)
        except Exception as e: pass
    return min(out) if out else None
orig = I.circ
def with_diag(d):
    I.circ = lambda a: orig(a) + d * np.diag(a)
O = {}
for c in (3., 1., 1.5, 2.25):
    for s in (1., -1.):
        O[f"c={c},s={s}"] = fitcs(c, s); print(c, s, O[f"c={c},s={s}"], flush=True)
prof = []
for d in (-1., -.3, -.1, .1, .3, 1.):
    with_diag(d); prof.append((d, fitcs(3., 1., seeds=3))); print("diag(a) coefficient", d, prof[-1][1], flush=True)
I.circ = orig; O["diag_profile"] = prof
json.dump(O, open("clebsch_three.json", "w"), indent=1)
