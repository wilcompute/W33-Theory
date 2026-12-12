r"""Pass 12884g -- what the Kaehler metric must do in class A, and whether any symmetry can force a degeneracy.

(1) Yukawa = Levi-Civita (12884f): after holomorphic rescaling y_abc = eps_abc; the physical couplings are
    y^phys_abc = eps_abc / sqrt(K^Q_a K^L_b K^R_c) (Z3 x U(1)^2 make every block-family Kaehler metric a positive scalar).
    Quark mass matrix M = D_Q A(v~) D_R, A(v~) = eps . v~ antisymmetric, D = diag(K^-1/2), v~_b = v_b / sqrt(K^L_b).
    Without Kaehler splitting (D = 1): masses (0, |v~|, |v~|) exactly -> the 2-3 hierarchy is entirely a Kaehler effect.
(2) Required splitting: scan D_Q, D_R and v~ to realise m_c/m_t and m_s/m_b; record the minimal log-spread of K needed.
(3) Symmetry test: a symmetry of (X, V) permuting the families would equalise Kaehler factors.  Numerical invariants of
    L_i (L_i^3, L_i^2.H, L_i.H^2, c2.L_i) distinguish the three line bundles?"""
import json, os, io, contextlib, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12882b_balanced_fast.py')).read().split('res[\'balanced_slope_zero_found\']')[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12882b_balanced_fast.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, g)
T, c2 = g['T'], g['c2']
cert = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12882e_balanced_certificate.json')))['certificates']
Ls = [np.array(v, float) for v in cert[0]['L']]
Hs = np.concatenate([g['X']['H'], g['Y']['H']])
def tri(a, b, c): return float(np.einsum('ijk,i,j,k->', T, a, b, c))
inv = [dict(L3=round(tri(L, L, L), 6), L2H=round(tri(L, L, Hs), 6), LH2=round(tri(L, Hs, Hs), 6), c2L=round(float(c2 @ L), 6)) for L in Ls]
res = dict(numerical_invariants=inv, families_distinguished=len({tuple(d.values()) for d in inv}) == 3)
# (1)-(2): masses from D_Q A D_R
def masses(lq, lr, v):
    A = np.array([[0, v[2], -v[1]], [-v[2], 0, v[0]], [v[1], -v[0], 0]])
    M = np.diag(np.exp(lq)) @ A @ np.diag(np.exp(lr))
    s = np.sort(np.linalg.svd(M, compute_uv=False)); return s
res['unsplit_masses'] = [round(float(x), 6) for x in masses(np.zeros(3), np.zeros(3), np.array([0.3, 0.5, 0.81]) / np.linalg.norm([0.3, 0.5, 0.81]))]
# bound: for M = D_Q A(v) D_R the ratio of the two nonzero singular values is at most (spread_Q * spread_R), spread = max/min of D
rng = np.random.default_rng(1); worst = 0.0
for _ in range(20000):
    lq, lr, v = rng.normal(size=3) * 2, rng.normal(size=3) * 2, rng.normal(size=3)
    sv = masses(lq, lr, v); ratio = sv[2] / sv[1]
    bound = np.exp(np.ptp(lq) + np.ptp(lr))
    worst = max(worst, ratio / bound)
res['bound_check_max_ratio_over_bound'] = round(float(worst), 6)
res['bound_attained_example'] = [round(float(x), 6) for x in masses(np.array([0, 1.0, 0]), np.array([1.0, 0, 0]), np.array([0, 0, 1.0]))]
res['required_kaehler_ratio_product'] = {'up (m_t/m_c)^2': round((172.6 / 0.619) ** 2, 0), 'down (m_b/m_s)^2': round((2.86 / 0.055) ** 2, 0),
                                         'meaning': '(K^Q_max/K^Q_min) * (K^R_max/K^R_min) >= (m3/m2)^2 at the matching scale (MSbar-like masses at 2 TeV)'}
res['hypothesis_for_numerics'] = ('the common slope-zero Kaehler class has ample margin 0.004 (12882f/12883d): it sits near a wall where '
                                  'curve volumes, hence Kaehler factors, become hierarchical; 1/margin ~ 250 is the same order as m_t/m_c ~ 280. '
                                  'Test: numerical HYM metrics along a path to the wall; fails if the block Kaehler factors stay O(1).')
res['note'] = ('m_1 = 0 exactly at this order for every Kaehler metric (antisymmetry survives diagonal rescaling); the 2-3 ratio '
               'needs a hierarchy in the block Kaehler factors (or in the Higgs-direction normalisation); the numbers above are '
               'the minimal spreads, i.e. a falsifiable target for a numerical HYM/CY metric computation.')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12884g_kahler_structure.json'), 'w'), indent=1)
