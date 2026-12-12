r"""Pass 12892a -- step 3/4: lifting of the massless exotic triplet and a bound on the trinification scale.

Class A: det M_u = det M_D = 0 at tree level; q H_u u^c and D S D^c are the same Q L R coupling (D, S, D^c in the Q, L, R blocks),
so their lifting obeys identical U(1)^2 x Z3 selection rules (pass 12889b) and appears at the same order eps^2 in the singlet
VEVs; only the E6 group factor kappa and the VEV (<S> vs v_u) differ.  If the same holomorphic suppression lifts both,
   m_D / <S> ~ kappa * m_u / v_u   (kappa = O(1) group-factor ratio, Kaehler factors assumed comparable).
The lifted triplet is a B-conserving scalar leptoquark multiplet (couplings q l D^c only); LHC pair production excludes
m_D < ~1.7-1.8 TeV (CMS-PAS-EXO-24-019; ATLAS arXiv:2507.18295).  Hence <S> >~ m_D,min * v_u / (kappa m_u)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
mu_MZ, mt_MZ, vu = 1.27e-3, 171.7, 174.0 * 0.99      # GeV, MSbar at M_Z (PDG-level values), v_u ~ v sin(beta) with tan(beta) large
res = dict(assumptions='same eps^2 lifting for u and D, kappa in [0.3, 3], Kaehler factors comparable', mD_min_TeV=1.75)
out = {}
for kappa in (0.3, 1.0, 3.0):
    S_min = 1750.0 * vu / (kappa * mu_MZ)
    out[str(kappa)] = float(f'{S_min:.3g}')
res['S_min_GeV_by_kappa'] = out
res['ratio_mu_over_vu'] = mu_MZ / vu
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12892a_leptoquark_scale_bound.json'), 'w'), indent=1)
