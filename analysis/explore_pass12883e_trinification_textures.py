r"""Pass 12883e -- Wilson-line trinification textures from the computed Tian-Yau cubic (pass 12883b).

Z3 Wilson line h = (w^cC, w^cL, w^cR) in the centre of SU(3)_C x SU(3)_L x SU(3)_R < E6 (breaks E6 -> SU(3)^3 iff the block
charges b = (cC-cL, cL-cR, cR-cC) are not all equal; then b is a permutation of (0,1,2)).  27 = Q(3,3b,1) + L(1,3,3b) + R(3b,1,3).
On X/Z3 the family from L_i keeps, in block X, the cohomology component of character rho = s_i - b_X (s_i = linearisation
shift of L_i, sum s = tau = 2 in the normalisation of 12883b, i.e. trivial determinant).  Since each H^1(L_i) is the regular
representation, every block of every family survives once: three full trinification families, one per L_i.
E6 cubic d(27,27,27) = det Q + det L + det R - tr(Q L R); U(1)^2 forces one field from each L_i, so the allowed couplings are
X_a Y_b Z_c with {a,b,c} = {1,2,3}: Q L R in 6 orders, and LLL, QQQ, RRR.  Coupling = Ye[rho_1, rho_2, rho_3] (computed support).
Quark mass matrix M_ac = sum_b y(Q_a L_b R_c) <L_b>: ZERO DIAGONAL (U(1)^2), entries from the computed support."""
import json, os, itertools
import numpy as np
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
d = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883b_z3_quotient_yukawa.json')))
SUPPORT = {tuple(e[0]) for e in d['nonzero_eigen_entries']}; tau = d['tau_label']
res = dict(support=sorted(SUPPORT), tau=tau)
wilson = []
for cC, cL, cR in itertools.product(range(3), repeat=3):
    b = {'Q': (cC - cL) % 3, 'L': (cL - cR) % 3, 'R': (cR - cC) % 3}
    if len(set(b.values())) == 1: continue
    key = (b['Q'], b['L'], b['R'])
    if key not in [w for w in wilson]: wilson.append(key)
res['wilson_block_charges'] = wilson
rows = []
summary = {}
for bq, bl, br in wilson:
    b = {'Q': bq, 'L': bl, 'R': br}
    for s in itertools.product(range(3), repeat=3):
        if sum(s) % 3 != tau: continue
        def y(blocks):                              # blocks[i] = block taken from family i
            rho = tuple((s[i] - b[blocks[i]]) % 3 for i in range(3))
            return 1 if rho in SUPPORT else 0
        coup = {}
        for perm in itertools.permutations('QLR'):
            coup[''.join(perm)] = y(perm)
        for X in 'QLR': coup[X * 3] = y((X, X, X))
        # quark mass matrix with symbolic couplings and Higgs VEVs v1,v2,v3 in L-blocks
        v = sp.symbols('v1:4'); M = sp.zeros(3, 3)
        for a, bb, c in itertools.permutations(range(3)):
            blocks = [None] * 3; blocks[a] = 'Q'; blocks[bb] = 'L'; blocks[c] = 'R'
            if y(blocks): M[a, c] += sp.Symbol(f'y{a+1}{bb+1}{c+1}') * v[bb]
        rk_all = M.rank(); dets = sp.factor(M.det())
        rk_single = [M.subs({v[j]: 0 for j in range(3) if j != i}).rank() for i in range(3)]
        rows.append(dict(wilson=(bq, bl, br), s=s, couplings=coup, n_QLR=sum(coup[k] for k in coup if len(set(k)) == 3),
                         lepton_LLL=coup['LLL'], quark_rank_all_higgs=int(rk_all), det=str(dets), rank_single_higgs=rk_single))
        key = (sum(coup[k] for k in coup if len(set(k)) == 3), rk_all, tuple(sorted(rk_single)), coup['LLL'], coup['QQQ'], coup['RRR'])
        summary[str(key)] = summary.get(str(key), 0) + 1
res['cases'] = len(rows)
res['summary (nQLR, rank_all, ranks_single_sorted, LLL, QQQ, RRR): count'] = summary
res['examples'] = rows[:4]
res['zero_diagonal_theorem'] = 'M_aa = 0 for all a: Q_a L_b R_a carries U(1)^2 charge 2e_a + e_b != 0'
print(json.dumps(res, indent=1, default=str)[:4500])
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12883e_trinification_textures.json'), 'w'), indent=1, default=str)
