r"""Pass 12900d -- warm-started CKM fits: is the 1_23-only optimum improved by switching on the 1_31 / 1_12 channels?
Re-uses the model of 12900a (U(1)^2 entries, Higgs labels, |c| in (0,3] eps, tree couplings softly in [1/3,3], free complex Higgs
family vectors h^u, h^d).  Starts the all-channel fit at the 1_23-only optimum with the new channels switched almost off, plus
perturbations, so the all-channel chi^2 can only go down; reports per-observable log residuals."""
import json, os
import numpy as np
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12900a_ckm_three_channels.py')).read().split("fits = {}")[0]
src = src.replace("res['random_scan'] = scan", "")
g = {'__file__': os.path.join(HERE, 'explore_pass12900a_ckm_three_channels.py'), '__name__': 'x'}
exec(src.replace("for t in range(400):", "for t in range(2):"), g)
CH, patterns, ckm_of, mass_mat = g['CH'], g['patterns'], g['ckm_of'], g['mass_mat']
mu_t, md_t, ck_t = g['mu_t'], g['md_t'], g['ck_t']
NAMES = ['mu/mt', 'mc/mt', 'md/mb', 'ms/mb', 'Vus', 'Vcb', 'Vub', 'tree_bound']
def model(pat, chans, eps_max):
    ents = [e for e in CH['tree'] if (e[0], e[1]) in pat]; corr = [(ch, e) for ch in chans for e in CH[ch]]
    n = 2 * len(ents) + 2 * len(corr) + 12 + len(chans)
    def unpack(x):
        i = 0; Y = {'tree': {}}
        for e in ents: Y['tree'][e] = np.exp(x[i]) * np.exp(1j * x[i + 1]); i += 2
        epsv = {ch: eps_max / (1 + np.exp(-x[n - len(chans) + k])) for k, ch in enumerate(chans)}
        for ch in chans: Y[ch] = {}
        for ch, e in corr: Y[ch][e] = epsv[ch] * 3 * np.exp(-x[i] ** 2) * np.exp(1j * x[i + 1]); i += 2
        hu = x[i:i + 3] * np.exp(1j * x[i + 3:i + 6]); hd = x[i + 6:i + 9] * np.exp(1j * x[i + 9:i + 12])
        return Y, hu, hd, epsv
    def resid(x):
        Y, hu, hd, _ = unpack(x)
        pen = sum(max(0, abs(np.log(abs(v)) / np.log(3)) - 1) for v in Y['tree'].values())
        V, su, sd = ckm_of(mass_mat(pat, Y, hu, chans), mass_mat(pat, Y, hd, chans))
        su = su / su[2]; sd = sd / sd[2]
        return np.concatenate([np.log(np.maximum(su[:2], 1e-12) / mu_t[:2]), np.log(np.maximum(sd[:2], 1e-12) / md_t[:2]),
                               np.log(np.maximum([V[0, 1], V[1, 2], V[0, 2]], 1e-12) / np.array(list(ck_t.values()))), [10 * pen]])
    return ents, corr, n, unpack, resid
out = {}
for pn, pat in patterns.items():
    ents1, corr1, n1, _, r1 = model(pat, ['1_23'], 0.3)
    rng = np.random.default_rng(7)
    best1 = None
    for k in range(30):
        s = least_squares(r1, rng.normal(size=n1), max_nfev=1500)
        if best1 is None or s.cost < best1.cost: best1 = s
    entsA, corrA, nA, unpackA, rA = model(pat, ['1_23', '1_31', '1_12'], 0.3)
    nt, nc1 = 2 * len(ents1), 2 * len(corr1)
    x1 = best1.x
    def warm(scale):
        newc = []
        for _ in range(len(corrA) - len(corr1)): newc += [2.5 + scale * rng.normal(), rng.uniform(0, 2 * np.pi)]
        return np.concatenate([x1[:nt + nc1], newc, x1[nt + nc1:nt + nc1 + 12], [x1[-1], 0.0, 0.0]])
    x0 = warm(0.0)
    base = 2 * float(np.sum(rA(x0) ** 2))
    bestA = least_squares(rA, x0, max_nfev=3000)
    for k in range(20):
        s = least_squares(rA, warm(1.0) + 0.1 * rng.normal(size=nA), max_nfev=3000)
        if s.cost < bestA.cost: bestA = s
    YA, hu, hd, epsv = unpackA(bestA.x)
    out[pn] = dict(chi2_1_23_only=float(2 * best1.cost), resid_1_23_only=dict(zip(NAMES, np.round(r1(best1.x), 3).tolist())),
                   chi2_all_start=base, chi2_all=float(2 * bestA.cost), resid_all=dict(zip(NAMES, np.round(rA(bestA.x), 3).tolist())),
                   eps_all={k: round(float(v), 3) for k, v in epsv.items()},
                   max_coeff_over_eps={ch: round(float(max(abs(v) for v in YA[ch].values()) / epsv[ch]), 3) for ch in ('1_23', '1_31', '1_12')})
    print(pn, json.dumps(out[pn]), flush=True)
out['reading'] = ('log residuals (0 = exact); chi2 = sum of squares. Compare the 1_23-only optimum with the warm-started all-channel '
                  'fit: a large drop means the 1_31/1_12 channels (non-common Higgs labels) supply the missing mixing at U(1)^2 level.')
json.dump(out, open(os.path.join(ROOT, 'data', 'explore_pass12900d_ckm_warmstart.json'), 'w'), indent=1)
