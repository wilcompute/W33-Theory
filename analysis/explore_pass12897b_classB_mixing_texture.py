r"""Pass 12897b (step 2) -- which quark-mixing entries appear at first order in class B (1_23 channel).
Zeroth order (12896a): monomial M^{u,d}, nonzero at the three cyclic positions of the class-B QLR couplings, CKM = permutation.
First order in <1_23> (12884c 4-point tensor C, evaluated on class-B character labels, physical Theta block by the support-sum rule):
new entries M_33 (Q3 L1 R3, v_1), M_31 (Q3 L3 R1, v_3), M_13 (Q1 L3 R3, v_3).  Report which are nonzero (mod p) for generic and
F-flat Theta, and the resulting mixing texture: an entry outside the zeroth-order permutation pattern generates an O(eps) CKM angle
between the corresponding generations.  Only the 1_23 channel is computed (1_12, 1_31 channels involve Koszul type-2 classes)."""
import sys, os, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'explore_pass12884d_first_generation_mass.py')).read()
src = src.split("tx = json.load")[0]
exec(src)
tx = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883e_trinification_textures.json')))
sum_to_block = {1: 0, 0: 1, 2: 2}                    # C-support character sum -> Theta block (12884d)
rngx = np.random.default_rng(128972)
rows = []
for b in tx['wilson_block_charges']:
    bb = dict(zip('QLR', b))
    for s in itertools.product(range(3), repeat=3):
        if sum(s) % 3 != tau: continue
        rho = lambda fam, X: (s[fam] - bb[X]) % 3
        def y(a, l, c):
            blocks = [None] * 3; blocks[a] = 'Q'; blocks[l] = 'L'; blocks[c] = 'R'
            return YE.get(tuple(rho(i, blocks[i]) for i in range(3)), 0)
        LLL = YE.get((rho(0, 'L'), rho(1, 'L'), rho(2, 'L')), 0) != 0
        if not LLL: continue                                       # class B only
        zeroth = sorted({(a, c) for a, l, c in itertools.permutations(range(3)) if y(a, l, c)})
        q3 = lambda X, s=s, bb=bb: col(E3, L3, (s[2] - bb[X]) % 3); s1 = lambda X, s=s, bb=bb: col(E1, L1, (s[0] - bb[X]) % 3)
        need = (2 * s[2] + s[0]) % 3
        B = blocksTheta[sum_to_block[need]]
        pat = {}
        for trial in range(3):
            Theta = B @ rngx.integers(1, P, B.shape[1]) % P
            ent = {'M33': Cval(Theta, q3('Q'), q3('R'), s1('L')), 'M31': Cval(Theta, q3('Q'), q3('L'), s1('R')), 'M13': Cval(Theta, q3('L'), q3('R'), s1('Q'))}
            for k_, v_ in ent.items(): pat[k_] = pat.get(k_, False) or bool(v_)
        new_off = [k_ for k_, v_ in pat.items() if v_ and (int(k_[1]) - 1, int(k_[2]) - 1) not in zeroth]
        rows.append(dict(wilson=b, s=s, zeroth=[f'M{a+1}{c+1}' for a, c in zeroth], first_order_nonzero=[k_ for k_, v_ in pat.items() if v_], new_offpattern=new_off))
res = dict(classB_cases=len(rows), cases_with_new_offpattern=sum(1 for r in rows if r['new_offpattern']),
           patterns=sorted({(tuple(r['zeroth']), tuple(r['new_offpattern'])) for r in rows}), rows=rows[:6])
print(json.dumps({k: v for k, v in res.items() if k != 'rows'}, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', f'explore_pass12897b_classB_mixing_texture_p{P}.json'), 'w'), indent=1, default=str)
