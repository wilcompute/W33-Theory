r"""Pass 12815c -- E8 hypercharge vectors with k_Y = 4/3 on a rational grid (denominators 6, 12, 18): which reproduce a full SM
generation (as in 12815b), and do they avoid fractionally charged colour singlets?  Integrality test: in the SU(6) frame,
colour singlets are (1,1,35) [charge y_i - y_j] and (1,2,20) [sum of three y]; they must carry integer, resp. half-integer
(doublet: Q = Y +- 1/2 integer) charge.  Colour triplets (3,2,6b), (3,1,15) must obey the Z6 rule (charges = 1/6 mod 1/3 etc.)."""
import itertools, json, os
import numpy as np
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def sm_ok(y):
    ys = list(y)
    Qa = [a for a in range(6) if ys[a] == F(1, 6)]
    if not Qa: return False
    ps = {i + 0: None for i in range(0)}
    pairsum = {tuple(p): ys[p[0]] + ys[p[1]] for p in itertools.combinations(range(6), 2)}
    tri = [ys[a] + ys[b] + ys[c] for a, b, c in itertools.combinations(range(6), 3)]
    diffs = [ys[i] - ys[j] for i in range(6) for j in range(6) if i != j]
    has_u = any(abs(v) == F(2, 3) for v in pairsum.values()); has_d = any(abs(v) == F(1, 3) for v in pairsum.values())
    has_L = any(abs(v) == F(1, 2) for v in tri); has_e = F(1) in diffs
    return has_u and has_d and has_L and has_e
def exotic(y):
    ys = list(y)
    sing = [ys[i] - ys[j] for i in range(6) for j in range(6) if i != j]
    dbl = [ys[a] + ys[b] + ys[c] for a, b, c in itertools.combinations(range(6), 3)]
    bad_s = sum(1 for v in sing if v.denominator != 1)
    bad_d = sum(1 for v in dbl if (v - F(1, 2)).denominator != 1)
    return bad_s, bad_d
out = {}
for den in (6, 12, 18, 24, 30, 36, 42, 48, 54, 60, 66, 72, 84, 90, 126):
    target = F(2, 3) * den * den        # sum n_i^2 with y = n/den
    sols = []
    R = range(-den, den + 1)
    # enumerate sorted n vectors (S6 symmetry), sum zero, sum of squares = target
    def rec(prefix, start, s, q):
        if len(prefix) == 5:
            n6 = -s
            if n6 >= prefix[-1] and q + n6 * n6 == target: sols.append(prefix + [n6])
            return
        for v in range(start, den + 1):
            if q + v * v > target: continue
            rec(prefix + [v], v, s + v, q + v * v)
    rec([], -den, 0, 0)
    good = []
    for n in sols:
        for perm in {tuple(n)}:
            y = [F(x, den) for x in perm]
            if sm_ok(y) or sm_ok([-v for v in y]): good.append((perm, exotic(y)))
    clean = [g for g in good if g[1] == (0, 0)]
    out[str(den)] = dict(norm_solutions=len(sols), reproduce_SM=len(good), exotic_free=len(clean),
                         examples=[dict(y=[str(F(x, den)) for x in g[0]], exotic_singlet_roots=g[1][0], exotic_doublet_roots=g[1][1]) for g in sorted(good, key=lambda t: sum(t[1]))[:4]])
    print(den, out[str(den)]["norm_solutions"], out[str(den)]["reproduce_SM"], out[str(den)]["exotic_free"], out[str(den)]["examples"][:2])
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12815_e8_exotics.json"), "w"), indent=1)
