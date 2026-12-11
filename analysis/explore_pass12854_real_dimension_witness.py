r"""Pass 12854 -- an exact real-dimension witness from the Witting transition probabilities.
For states/effects in real quantum theory of dimension d, density matrices and projectors live in Sym_d(R), a space of
dimension d(d+1)/2 (affine: trace fixed).  Any transition-probability table T_uv = Tr(rho_u P_v) realised in real QT of
dimension d therefore has rank(T) <= d(d+1)/2.  For the Witting rays T_uv = |<u|v>|^2 in {1, 1/3, 0}.  Complex QT in
dimension 4 gives rank(T) <= 16.  If rank(T) = 16 then real QT needs d(d+1)/2 >= 16, i.e. d >= 6 -- an exact (linear algebra)
lower bound matching the numerical faithful real rank >= 6 (pass 12853e), with realification giving d = 8.
Computed for all 40 rays, the 32-ray minimal Kochen-Specker set and the 25-ray core; exact rational rank via sympy."""
import json, os
import numpy as np
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
exec(src)
mins = [sorted(c) for c in cands if not colourable(sorted(c))]
nodes32 = sorted({r for t in mins[0] for r in bt[t]})
core25 = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12853b_real_orthogonal_rank.json')))['R4_core']['rays']
def Tmat(nodes):
    M = sp.zeros(len(nodes), len(nodes))
    for a, u in enumerate(nodes):
        for b, v in enumerate(nodes):
            x = ov[u, v]
            M[a, b] = sp.Integer(1) if x > 0.99 else (sp.Rational(1, 3) if x > 0.2 else sp.Integer(0))
    return M
res = {}
def min_real_dim(r):
    d = 1
    while d * (d + 1) // 2 < r: d += 1
    return d
def min_complex_dim(r):
    d = 1
    while d * d < r: d += 1
    return d
for name, nodes in (('all_40', list(range(40))), ('minimal_KS_32', nodes32), ('core_25', core25)):
    T = Tmat(nodes); r = T.rank()
    res[name] = dict(rays=len(nodes), rank_T=int(r), min_real_dimension=min_real_dim(r), min_complex_dimension=min_complex_dim(r),
                     T_values=sorted({str(x) for x in set(T)}))
    print(name, res[name], flush=True)
# robustness: singular values of T for all 40 (gap to zero) -> experimental estimability of the rank
s = np.linalg.svd(np.array(Tmat(list(range(40))).tolist(), dtype=float), compute_uv=False)
res['all_40_singular_values'] = sorted({round(float(x), 6) for x in s}, reverse=True)
res['all_40_smallest_nonzero_singular_value'] = float(min(x for x in s if x > 1e-9))
res['statement'] = ('rank(T) = 16 for the Witting transition table forces real quantum theory to dimension >= 6 '
                    '(5*6/2 = 15 < 16); complex QT realises it in dimension 4; realification realises it in dimension 8')
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12854_real_dimension_witness.json'), 'w'), indent=1)
print(res['all_40_singular_values'])
