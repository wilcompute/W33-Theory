r"""Pass 12826b -- (1) crossover between the matter-induced z=1 Einstein term and the z=3 link term;
(2) can a simple rational CFT fill the c = 23/11 complement that SU(6)_5 would need?
(1) TT sector: H = pi^2/Mbar^2 + c_B (curl pi)^2 + Mbar^2 (grad h)^2/4 + c_R (grad grad h)^2, with link coefficients
    c_B ~ J a^3 / ... ; in natural link units the z=3 terms carry O(1)*(J a) relative to the induced Mbar^2 terms:
    omega^2 = k^2 (1 + eta k^2/Mbar^2)^2  -> crossover k_* = Mbar/sqrt(eta), eta = J a.
    Compare with the link cutoff 1/a = 1.9e17 GeV (paper) and Mbar = 2.435e18 GeV.
(2) c_X = 18 - 175/11 = 23/11.  Enumerate tensor products of up to 5 unitary Virasoro minimal models
    (c = 1 - 6/(p(p+1)), p >= 3) and Z_k parafermions (c = 2(k-1)/(k+2)) with total c exactly 23/11.
"""
import itertools, json, os
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
Mbar, inv_a = 2.435e18, 1.9e17
res["crossover"] = dict(Mbar_over_inv_a=Mbar / inv_a,
                        eta_max_for_z3_above_cutoff=(Mbar / inv_a) ** 2,
                        k_star_over_inv_a_for_eta_1=Mbar / inv_a,
                        statement="z=3 regime lies above the link cutoff unless eta = J a > (Mbar a)^2 ~ 164")
target = F(23, 11)
pieces = [("M(%d,%d)" % (p, p + 1), 1 - F(6, p * (p + 1))) for p in range(3, 200)]
pieces += [("Z%d-pf" % k, F(2 * (k - 1), k + 2)) for k in range(2, 200)]
pieces = [x for x in pieces if x[1] <= target]
# meet in the middle: all sums of up to 2 pieces, then pair them (up to 4 pieces total)
from collections import defaultdict
two = defaultdict(list)
idx = range(len(pieces))
for i in idx:
    two[pieces[i][1]].append((i,))
    for j in idx:
        if j >= i:
            c2 = pieces[i][1] + pieces[j][1]
            if c2 <= target: two[c2].append((i, j))
sols = []
for c1, combos1 in two.items():
    c2 = target - c1
    if c2 in two:
        for x in combos1[:3]:
            for y in two[c2][:3]:
                sols.append(sorted(pieces[k][0] for k in x + y))
    if c1 == target:
        for x in combos1[:3]: sols.append(sorted(pieces[k][0] for k in x))
uniq = []
for s_ in sols:
    if s_ not in uniq: uniq.append(s_)
sols = uniq
res["complement_c"] = str(target)
res["minimal_parafermion_products_with_c_23_11"] = sols[:20]
res["n_found"] = len(sols)
print(json.dumps(res, indent=1)[:3000])
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12826_crossover_and_complement.json"), "w"), indent=1)
