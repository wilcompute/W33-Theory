r"""Pass 12886g (outside-the-box O3) -- can the hidden E7 confine?  56-multiplets of the five-brane-free hidden bundles.

Hidden V' = L' + L'^-1 in E8' (12883d; 36 choices cancel the five-brane class exactly) breaks E8' -> E7 x U(1).  Under
E8 > E7 x SU(2): 248 = (133,1) + (56,2) + (1,3), so hidden 56's come from H^1(X, L') + H^1(X, L'^-1) (cover), divided by 3 on the
free quotient (index of L' is 0, so these come in vector-like pairs).  One-loop coefficient b(E7) = 3*18 - 6*n56 (index of the 56
= 6 in the normalisation where the adjoint has 18) [standard group theory; not confirmed by the literature search].  Condensation
needs b > 0; the scale Lambda = M_GUT exp(-8 pi^2 / (b g^2)) and m_3/2 ~ Lambda^3 / M_P^2 (order of magnitude).
Cohomology from the Koszul/Kuenneth bounds of pass 12882c (exact where forced)."""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12882c_balanced_cohomology_bianchi.py')).read().split('\nrows = []\nfor f in found')[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12882c_balanced_cohomology_bianchi.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, g)
X_cohom = g['X_cohom']
d = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883d_hidden_anomaly_free.json')))
import itertools
T, c2 = g['T'], g['c2']
cert = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12882e_balanced_certificate.json')))['certificates']
Wv = np.array(cert[0]['W'], float)
cands = [np.array(Lp, float) for Lp in itertools.product(range(-3, 4), repeat=6) if any(Lp) and np.allclose(Wv + np.einsum('ijk,i,j->k', T, np.array(Lp, float), np.array(Lp, float)), 0)]
rows = []
MGUT, MP, alpha = 2e16, 2.4e18, 1 / 25
for Lp in cands:
    _, _, lo1, hi1 = X_cohom(Lp); _, _, lo2, hi2 = X_cohom(-Lp)
    n_lo = (lo1[1] + lo2[1]) / 3; n_hi = (hi1[1] + hi2[1]) / 3
    b_hi = 54 - 6 * n_lo; b_lo = 54 - 6 * n_hi
    def scale(b):
        if b <= 0: return None
        L = MGUT * np.exp(-2 * np.pi / (b * alpha)); return dict(Lambda_GeV=float(f'{L:.3g}'), m32_GeV=float(f'{L ** 3 / MP ** 2:.3g}'))
    rows.append(dict(Lprime=list(map(int, Lp)), h1_Lp_bounds=[int(lo1[1]), int(hi1[1])], h1_minusLp_bounds=[int(lo2[1]), int(hi2[1])],
                     n56_quotient_range=[n_lo, n_hi], b_range=[b_lo, b_hi], best_case=scale(b_hi), worst_case=scale(b_lo)))
res = dict(candidates=len(rows), rows=rows[:12],
           any_condensing_for_sure=sum(1 for r in rows if r['b_range'][0] > 0),
           any_condensing_possible=sum(1 for r in rows if r['b_range'][1] > 0),
           n56_min_over_candidates=min(r['n56_quotient_range'][0] for r in rows))
print(json.dumps({k: v for k, v in res.items() if k != 'rows'}, indent=1)); print(json.dumps(res['rows'][:4], indent=0)[:1500])
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12886g_hidden_e7_condensation.json'), 'w'), indent=1)
