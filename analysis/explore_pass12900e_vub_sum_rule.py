r"""Pass 12900e -- a V_ub sum rule of the single-channel (1_23) class-B texture?
The 1_23-only best fit of 12900a/d has |V_ub| / (|V_us||V_cb|) ~ 1.1, while data give 0.0037/(0.225*0.041) = 0.40.
Test: fit masses + V_us + V_cb only (V_ub free) from many starts for the 1_23-only and the all-channel U(1)^2 textures and record
the predicted R = |V_ub|/(|V_us||V_cb|) at every good fit (chi2 < 0.01)."""
import json, os
import numpy as np
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12900d_ckm_warmstart.py')).read().split("out = {}")[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12900d_ckm_warmstart.py'), '__name__': 'x'}; exec(src, g)
model, patterns, ckm_of, mass_mat = g['model'], g['patterns'], g['ckm_of'], g['mass_mat']
out = {}
for pn, pat in patterns.items():
    for chans in (['1_23'], ['1_23', '1_31', '1_12']):
        ents, corr, n, unpack, resid = model(pat, chans, 0.3)
        def r6(x): return np.delete(resid(x), 6)          # drop V_ub
        rng = np.random.default_rng(11); fits = []
        for k in range(20):
            s = least_squares(r6, rng.normal(size=n), max_nfev=1500)
            Y, hu, hd, _ = unpack(s.x)
            V, _, _ = ckm_of(mass_mat(pat, Y, hu, chans), mass_mat(pat, Y, hd, chans))
            fits.append((2 * float(s.cost), float(V[0, 2] / (V[0, 1] * V[1, 2]))))
        fits.sort()
        key = f'{pn}:{"+".join(chans)}'
        out[key] = dict(best_chi2_without_Vub=round(fits[0][0], 4), R_at_best=round(fits[0][1], 3),
                        R_at_5_best=[round(f[1], 3) for f in fits[:5]], chi2_5_best=[round(f[0], 4) for f in fits[:5]])
        print(key, out[key], flush=True)
out['R_observed'] = 0.0037 / (0.225 * 0.041)
out['reading'] = 'best fits to masses + Vus + Vcb (Vub dropped) and the implied R = |Vub|/(|Vus||Vcb|); data R = 0.40'
json.dump(out, open(os.path.join(ROOT, 'data', 'explore_pass12900e_vub_sum_rule.json'), 'w'), indent=1)
