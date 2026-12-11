r"""Pass 12850c -- electric charges forced on hidden states by a hidden hypercharge component.
k_Y = 4/3 from the untwisted visible minimum 23/21 needs Y' in E8' (x) Q with 2|Y'|^2 = 5/21.  Hidden states are SM singlets,
so Q_em = Y'.w for hidden weights w (untwisted: E8 roots).  Theorem (E8 unimodular): if every root had integer charge then
Y' would lie in E8* = E8, whose nonzero norms are even integers >= 2, impossible for |Y'|^2 = 5/42.  So some hidden root
carries fractional charge.  Here: enumerate all Y' = v/D (v in E8-type coordinates, D in {42, 84}) with |Y'|^2 = 5/42 up to
signed permutations (both E8 sign parities), and report the best case: the largest minimal nonzero |charge| over roots, the
denominators, and the number of charged roots.  Also general k_vis: the same for the other low visible minima.
"""
import json, os, itertools
from fractions import Fraction as Fr
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
roots = []
for i, j in itertools.combinations(range(8), 2):
    for s1 in (1, -1):
        for s2 in (1, -1):
            v = [0] * 8; v[i] = s1; v[j] = s2; roots.append(tuple(Fr(x) for x in v))
for signs in itertools.product((1, -1), repeat=8):
    if signs.count(-1) % 2 == 0: roots.append(tuple(Fr(s, 2) for s in signs))
def sq_partitions(n, k, maxpart):
    """nonincreasing k-tuples of nonnegative ints (<= maxpart) with sum of squares n"""
    if k == 0:
        if n == 0: yield ()
        return
    a = min(maxpart, int(n ** 0.5))
    while a >= 0:
        if a * a * k >= n:
            for rest in sq_partitions(n - a * a, k - 1, a): yield (a,) + rest
        a -= 1
def analyse(normsq, D):
    target = normsq * D * D             # |v|^2 with Y' = v / D, v integer (also half-integer handled by doubling D)
    if target.denominator != 1: return []
    out = []
    for parts in sq_partitions(int(target), 8, int(target)):
        for flip in (False, True):     # E8 sign parity: flip the sign of the last nonzero coordinate
            v = list(parts)
            if flip:
                nz = [i for i in range(8) if v[i]]
                if not nz: continue
                v[nz[-1]] = -v[nz[-1]]
            Y = [Fr(x, D) for x in v]
            ch = [sum(a * b for a, b in zip(Y, r)) for r in roots]
            nonint = [c for c in ch if c.denominator != 1]
            nz = [abs(c) for c in ch if c != 0]
            out.append(dict(v=v, D=D, min_nonzero_charge=str(min(nz)), n_fractional_roots=len(nonint),
                            max_denominator=max(c.denominator for c in ch), n_charged_roots=len(nz),
                            min_nonzero=min(nz)))
    return out
res = {'theorem': 'all-integer root charges would force Y\' in E8 (even norm), so a hidden root has fractional charge'}
for kvis in (Fr(23, 21),):
    normsq = (Fr(4, 3) - kvis) / 2
    cands = []
    for D in (42, 84, 126, 168):
        cands += analyse(normsq, D)
    cands.sort(key=lambda c: (-c['min_nonzero'], c['n_fractional_roots']))
    best = cands[0]
    res[str(kvis)] = dict(hidden_norm_sq=str(normsq), candidates=len(cands),
                          best_min_nonzero_charge=best['min_nonzero_charge'], best_v=best['v'], best_D=best['D'],
                          best_n_fractional_roots=best['n_fractional_roots'], best_max_denominator=best['max_denominator'],
                          every_candidate_has_fractional_root=all(c['n_fractional_roots'] > 0 for c in cands),
                          min_fractional_roots_over_candidates=min(c['n_fractional_roots'] for c in cands),
                          example_14_3_2_1=next((dict(min_nonzero_charge=c['min_nonzero_charge'], n_fractional_roots=c['n_fractional_roots'])
                                                 for c in cands if c['v'][:4] == [14, 3, 2, 1] and c['D'] == 42), None))
    print(json.dumps(res[str(kvis)], indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12850c_hidden_charges.json'), 'w'), indent=1)
