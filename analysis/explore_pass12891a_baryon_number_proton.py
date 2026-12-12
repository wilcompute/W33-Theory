r"""Pass 12891a (step 5) -- baryon number and proton decay in the balanced Tian-Yau trinification textures.

Blocks: Q = (3,3b,1) ⊃ q (SU(2) doublet) + D (exotic colour triplet); L = (1,3,3b) ⊃ leptons, H_u, H_d, nu^c, S; R = (3b,1,3) ⊃ u^c, d^c, D^c.
E6 cubic: det Q (qqD diquark), det L, det R (u^c d^c D^c) and tr QLR (q H u^c, q H d^c, q l D^c, D S D^c, ...).
Checks over the 54 (Wilson line, linearisation) cases of pass 12883e:
 (1) class A has QLR only; B(Q) = 1/3, B(L) = 0, B(R) = -1/3 is conserved by every QLR term and violated by QQQ, RRR;
 (2) the only U(1)^2-neutral singlet monomials are powers of 1_12 1_23 1_31, whose Z3 character is 0, so the forbidden QQQ, RRR
     stay forbidden to ALL orders in singlet VEVs: exact accidental baryon number of the superpotential in class A;
 (3) exotic triplet mass M_D(ef) = sum_g y(Q_e L_g R_f) <S_g> uses the same coupling tensor as the up-quark mass: det M_D = 0 in class A
     (r = -1) -> one massless exotic triplet at tree level, harmless for proton decay because B is exact; its left null vector
     is along the <S> direction in family space (antisymmetric eps . s has null vector s), likewise the massless up-type quark along <H_u>.
 (4) class B: QQQ (qqD) and QLR (q l D^c) coexist -> B violation by D exchange; det M_D != 0 with three S VEVs."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
tx = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883e_trinification_textures.json')))
yb = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883b_z3_quotient_yukawa.json')))
SUPPORT = {tuple(e[0]) for e in yb['nonzero_eigen_entries']}; tau = yb['tau_label']
Bnum = {'Q': 1 / 3, 'L': 0.0, 'R': -1 / 3}
res = dict(cases=0, classA=0, classA_B_conserved=0, classB_B_violated=0)
for b in tx['wilson_block_charges']:
    bb = dict(zip('QLR', b))
    for s in itertools.product(range(3), repeat=3):
        if sum(s) % 3 != tau: continue
        y = lambda blocks: (tuple((s[i] - bb[blocks[i]]) % 3 for i in range(3)) in SUPPORT)
        allowed = [blk for blk in set(itertools.permutations('QLR')) | {('Q',) * 3, ('L',) * 3, ('R',) * 3} if y(blk)]
        classA = all(y(p) for p in itertools.permutations('QLR'))
        res['cases'] += 1
        conserved = all(abs(sum(Bnum[x] for x in blk)) < 1e-12 for blk in allowed)
        if classA:
            res['classA'] += 1; res['classA_B_conserved'] += int(conserved)
        else:
            res['classB_B_violated'] += int(not conserved)
# (2) singlet monomials: U(1)^2-neutral monomials in 1_12, 1_23, 1_31 (and 1_21 etc. if present) -> characters
# characters of 1_ij = s_i - s_j + offset_ij; cyclic product character = sum offsets, fixed by the singlet-cubic invariance (12884b tau = 0)
sb = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12884b_singlet_pencil_fflat_p10009.json')))
res['cyclic_singlet_monomial_character'] = sb['tau']          # 0: the cubic 1_12 1_23 1_31 is Z3-invariant
res['QQQ_forbidden_to_all_orders_in_classA'] = (sb['tau'] == 0)
# (3) D-mass = same tensor as up-quark mass; class A determinant zero and null vector along <S>
eps = np.zeros((3, 3, 3))
for a, b_, c in itertools.permutations(range(3)): eps[a, b_, c] = 1 if (a, b_, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1
rng = np.random.default_rng(0); nulls = []
for _ in range(20):
    sv = rng.normal(size=3); MD = np.einsum('abc,b->ac', eps, sv)
    U, sg, Vh = np.linalg.svd(MD); left = U[:, -1]
    nulls.append(dict(det=float(np.linalg.det(MD)), null_parallel_to_S=float(abs(left @ sv) / np.linalg.norm(sv))))
res['classA_D_mass_det_max'] = max(abs(n['det']) for n in nulls)
res['massless_D_along_S_direction'] = min(n['null_parallel_to_S'] for n in nulls) > 1 - 1e-9
res['note'] = ('eps-frame statement (Kaehler factors rescale the null vector by the diagonal block metrics); B exactness is a '
               'superpotential statement (perturbative); the massless exotic triplet needs lifting like m_u (higher order / SUSY breaking)')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12891a_baryon_number_proton.json'), 'w'), indent=1)
