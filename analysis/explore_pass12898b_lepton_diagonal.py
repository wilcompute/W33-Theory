r"""Pass 12898b (step 4 continued) -- can the 1_23 channel generate the diagonal lepton entry that the triangle theorem demands?
Lepton masses come from LLL; with <1_23> the first-order 4-point coupling C(Theta, nu3, nu3', nu1) (12884c) gives the diagonal entry
M^l_33 = C(Theta, L-block of family 3, L-block of family 3, L-block of family 1) * v_1.  Both family-3 slots carry the SAME character
rho3(L); the 4-point support in some Theta blocks requires rho3 != rho3'.  Evaluate on class-B configurations in the physical Theta
block (support-sum rule) and report whether the diagonal lepton entry can be nonzero."""
import sys, os, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'explore_pass12884d_first_generation_mass.py')).read().split("tx = json.load")[0]
exec(src)
tx = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883e_trinification_textures.json')))
sum_to_block = {1: 0, 0: 1, 2: 2}
rngx = np.random.default_rng(128982)
rows = []
for b in tx['wilson_block_charges']:
    bb = dict(zip('QLR', b))
    for s in itertools.product(range(3), repeat=3):
        if sum(s) % 3 != tau: continue
        rhoL = [(s[f] - bb['L']) % 3 for f in range(3)]
        if YE.get(tuple(rhoL), 0) == 0: continue                    # class B only (LLL present)
        need = (2 * rhoL[2] + rhoL[0]) % 3                            # character sum of the (L3, L3, L1) slots
        B = blocksTheta[sum_to_block[need]]
        vals = []
        for trial in range(3):
            Theta = B @ rngx.integers(1, P, B.shape[1]) % P
            vals.append(Cval(Theta, col(E3, L3, rhoL[2]), col(E3, L3, rhoL[2]), col(E1, L1, rhoL[0])))
        rows.append(dict(wilson=b, s=s, rhoL=rhoL, diagonal_lepton_nonzero=any(v != 0 for v in vals)))
res = dict(classB_cases=len(rows), diagonal_lepton_entry_allowed=sum(r['diagonal_lepton_nonzero'] for r in rows), rows=rows[:6])
print(json.dumps({k: v for k, v in res.items() if k != 'rows'}, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', f'explore_pass12898b_lepton_diagonal_p{P}.json'), 'w'), indent=1, default=str)
