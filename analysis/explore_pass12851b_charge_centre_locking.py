r"""Pass 12851b -- can hidden confinement hide the fractional charges of a k_Y = 4/3 hidden completion?
For Y' (hidden E8' component), the unbroken hidden group H has roots {alpha : Y'.alpha = 0}.  Fractional charges are confined
(all H-singlets have integer charge) iff exp(2 pi i Q) acts as an element of the centre of H on every E8' weight, i.e. iff
there is a coweight omega of H (omega in span(H), omega.beta in Z for H-roots) with Y' - omega in E8 (E8 self-dual).
Enumerate omega over P^vee(H)/Q^vee(H) (the centre) and test.  Run over all completions Y' = v/D of pass 12850c (D <= 168),
reporting how many admit charge-centre locking, and the H and minimal charge for the best ones."""
import json, os, itertools
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
R2 = []
for i, j in itertools.combinations(range(8), 2):
    for s1 in (1, -1):
        for s2 in (1, -1):
            v = [0] * 8; v[i] = 2 * s1; v[j] = 2 * s2; R2.append(v)
for signs in itertools.product((1, -1), repeat=8):
    if signs.count(-1) % 2 == 0: R2.append(list(signs))
R2 = np.array(R2)                       # roots x 2 (integer)
def in_E8(x):                           # x: list of Fractions
    if all(c.denominator == 1 for c in x): ints = True
    elif all((2 * c).denominator == 1 and (2 * c).numerator % 2 == 1 for c in x): ints = False
    else: return False
    return sum(x) % 2 == 0
def components(Hroots):
    # simple system via a generic functional
    if len(Hroots) == 0: return [], []
    f = np.array([1e3, 1.3e2, 17.1, 2.33, 0.311, 0.0417, 0.00523, 0.000711])
    pos = [r for r in Hroots if r @ f > 0]
    S = set(map(tuple, pos))
    simple = [r for r in pos if not any(tuple(r - p) in S for p in pos if tuple(p) != tuple(r))]
    return pos, simple
def locking(v, D):
    Y = np.array(v); q2 = R2 @ Y              # 2*D*charge
    H = R2[q2 == 0]
    pos, simple = components(H)
    r = len(simple)
    if r == 0:
        Yf = [Fr(int(x), D) for x in v]
        return False, 0, []
    S = np.array(simple)                     # x2 scaled
    C = (S @ S.T) // 4                       # Cartan (roots norm 2)
    Cinv = [[Fr(x) for x in row] for row in np.round(np.linalg.inv(C) * round(np.linalg.det(C))).astype(int)]
    det = int(round(np.linalg.det(C)))
    # fundamental coweights in coordinates: omega_i = sum_j Cinv_ij beta_j
    beta = [[Fr(int(x), 2) for x in s] for s in simple]
    fund = []
    for i in range(r):
        w = [sum(Fr(Cinv[i][j], det) * beta[j][k] for j in range(r)) for k in range(8)]
        fund.append(w)
    # enumerate centre elements via BFS on coefficient vectors mod 1
    def key(c): return tuple(x - (x.numerator // x.denominator) for x in c)
    start = tuple([Fr(0)] * r); seen = {start}; fr = [start]
    rows = [[Fr(Cinv[i][j], det) for j in range(r)] for i in range(r)]
    while fr:
        nx = []
        for c in fr:
            for i in range(r):
                c2 = key([a + b for a, b in zip(c, rows[i])])
                if c2 not in seen: seen.add(c2); nx.append(c2)
        fr = nx
    Yf = [Fr(int(x), D) for x in v]
    for c in seen:
        om = [sum(c[j] * beta[j][k] for j in range(r)) for k in range(8)]
        if in_E8([a - b for a, b in zip(Yf, om)]):
            return True, r, len(seen)
    return False, r, len(seen)
# regenerate the candidate list (as in 12850c, but integers only for speed)
def sq_partitions(n, k, maxpart):
    if k == 0:
        if n == 0: yield ()
        return
    a = min(maxpart, int(n ** 0.5))
    while a >= 0:
        if a * a * k >= n:
            for rest in sq_partitions(n - a * a, k - 1, a): yield (a,) + rest
        a -= 1
normsq = Fr(5, 42)
total = 0; locked = []; ranks = {}
for D in (42, 84, 126, 168):
    target = normsq * D * D
    for parts in sq_partitions(int(target), 8, int(target)):
        for flip in (False, True):
            v = list(parts)
            if flip:
                nz = [i for i in range(8) if v[i]]
                if not nz: continue
                v[nz[-1]] = -v[nz[-1]]
            total += 1
            ok, r, zc = locking(v, D)
            ranks[r] = ranks.get(r, 0) + 1
            if ok:
                q = (R2 @ np.array(v)); nzq = [Fr(int(abs(x)), 2 * D) for x in q if x]
                locked.append(dict(v=v, D=D, hidden_rank=r, centre_order=zc, min_charge=str(min(nzq))))
res = dict(candidates=total, unbroken_hidden_rank_histogram={str(k): v for k, v in sorted(ranks.items())},
           locked=len(locked), locked_examples=locked[:10])
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12851b_charge_centre_locking.json'), 'w'), indent=1)
