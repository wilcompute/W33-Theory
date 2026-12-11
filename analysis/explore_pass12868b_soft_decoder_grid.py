r"""Pass 12868b -- photon budget curve for the single-photon W(3,3) reconstruction with soft-decision BP: minimal photons per
triangle N (from 5, 10, 20, 40, 80) with all trials successful, as a function of static miscalibration eps and visibility v."""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12867b_soft_decoder.py')).read().split('\nrows = []\nfor drift')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = {}
TR = 12
grid = []
for eps in (0.0, 0.05, 0.1, 0.15, 0.2):
    for vis in (1.0, 0.9, 0.8, 0.7):
        best = None; detail = {}
        for N in (5, 10, 20, 40, 80):
            ok = 0
            for _ in range(TR):
                d = counts(eps, vis, N, False)
                b = np.clip(bias_cls * vis, 1e-3, 0.999)
                llr = np.minimum(np.abs(d) * np.log((1 + b) / (1 - b)), np.log(0.92 / 0.08))
                yb = sgn_to_bit(np.where(d == 0, 1, d))
                ok += success(bp_soft(np.where(d == 0, 0.0, llr) * (1 - 2 * yb.astype(float))))
            detail[N] = ok / TR
            if ok == TR: best = N; break
        grid.append(dict(eps=eps, visibility=vis, min_photons_all_success=best, total_photons=None if best is None else 3240 * best, success_by_N=detail))
        print(grid[-1], flush=True)
res['trials_per_point'] = TR; res['grid'] = grid
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12868b_soft_decoder_grid.json'), 'w'), indent=1)
