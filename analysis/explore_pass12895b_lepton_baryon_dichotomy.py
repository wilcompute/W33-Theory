r"""Pass 12895b (novel idea N2) -- the lepton-baryon dichotomy.

In trinification the charged-lepton and Dirac-neutrino masses (e e^c H_d, nu nu^c H_u: all three fields in the L block) come only
from det L (the LLL coupling); quark masses come from tr QLR; baryon number is violated by det Q and det R (qqD, u^c d^c D^c).
Claim (exact, from the computed Z3 character data of the Levi-Civita Yukawa + all-orders singlet argument of 12891a):
   LLL is allowed  <=>  QQQ is allowed  <=>  RRR is allowed,
in every one of the 54 (Wilson line, linearisation) cases, and every U(1)^2-neutral singlet monomial has trivial character, so
the equivalence holds to all orders in the singlet VEVs.  Hence: massive charged leptons (in the superpotential) <=> superpotential
baryon-number violation.  Class A (B exact) has exactly massless charged leptons; the observed lepton masses select class B.
Then: (i) class-B quark textures: cyclic QLR only, det M = v1 v2 v3 y123 y231 y312 (full rank with three Higgs families, rank 1 with
one); (ii) charged-lepton mass matrix from a single coupling y_L d(L1,L2,L3): M_ab = y_L v_c (c the third family), symmetric with
zero diagonal; (iii) D-exchange proton decay requires the exotic triplets near mu_* (archive bound lambda_QQD lambda_QLDc <~ 0.8 at
M_D = 10^15.9 GeV), i.e. trinification breaking <S> ~ mu_*."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
tx = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883e_trinification_textures.json')))
yb = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883b_z3_quotient_yukawa.json')))
SUPPORT = {tuple(e[0]) for e in yb['nonzero_eigen_entries']}; tau = yb['tau_label']
rows = []
for b in tx['wilson_block_charges']:
    bb = dict(zip('QLR', b))
    for s in itertools.product(range(3), repeat=3):
        if sum(s) % 3 != tau: continue
        y = lambda blocks: (tuple((s[i] - bb[blocks[i]]) % 3 for i in range(3)) in SUPPORT)
        rows.append(dict(LLL=y(('L',) * 3), QQQ=y(('Q',) * 3), RRR=y(('R',) * 3), nQLR=sum(y(p) for p in itertools.permutations('QLR'))))
res = dict(cases=len(rows), LLL_iff_QQQ_iff_RRR=all(r['LLL'] == r['QQQ'] == r['RRR'] for r in rows),
           classA_cases=sum(1 for r in rows if not r['LLL']), classB_cases=sum(1 for r in rows if r['LLL']),
           classA_has_6_QLR=all(r['nQLR'] == 6 for r in rows if not r['LLL']), classB_has_3_QLR=all(r['nQLR'] == 3 for r in rows if r['LLL']))
# charged-lepton matrix in class B: symmetric zero diagonal from a single coupling
rng = np.random.default_rng(3); ranks = {}
for name, v in (('one Higgs family', np.array([0, 0, 1.0])), ('three Higgs families', rng.normal(size=3))):
    M = np.array([[0, v[2], v[1]], [v[2], 0, v[0]], [v[1], v[0], 0]])
    sv = np.sort(np.linalg.svd(M, compute_uv=False)); ranks[name] = dict(rank=int((sv > 1e-12).sum()), masses=[round(float(x), 4) for x in sv])
res['classB_lepton_matrix'] = ranks
res['conclusion'] = ('charged-lepton masses in the superpotential occur exactly when QQQ/RRR do: the physical vacuum is class B. Proton '
                     'stability then requires heavy exotic triplets (M_D ~ mu_*), i.e. trinification breaking near the unification scale; '
                     'the exact massless quark generation of class A is not realised, and quark masses need several Higgs families.')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12895b_lepton_baryon_dichotomy.json'), 'w'), indent=1)
