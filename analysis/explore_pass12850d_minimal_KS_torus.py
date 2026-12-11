r"""Pass 12850d -- smallest Kochen-Specker sets inside the family torus (the 27 clock-gate bases disjoint from L).
KS-colourable = exists 0/1 on rays, exactly one 1 per chosen basis, orthogonal rays never both 1.
(i) irreducible uncolourable cores by deletion from many random orders; (ii) exact minimum by testing all subsets of size k
up to symmetry (torus translations Z3^3 x point group B3 acting on the 27 bases, order 1296) until uncolourable ones appear;
(iii) do the cores align with the 13 Z3 family directions (each splits the 27 bases into 9 parallel triples)?
"""
import json, os, itertools, random
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12849b_witting_contextuality.py')).read().split('L = frozenset(range(4)); disj')[0]
exec(src)
Lb = frozenset(range(4)); disj = [frozenset(b) for b in bases if not (b & Lb)]
# torus coordinates of the 27 bases: B_t = D_t B0
T = list(itertools.product(range(3), repeat=3))
D = {t: np.diag([1, w ** t[0], w ** t[1], w ** t[2]]) for t in T}
B0 = disj[0]
coord = {}
for t in T:
    coord[frozenset(ray_index(D[t] @ rays[j]) for j in B0)] = t
assert len(coord) == 27 and set(coord) == set(disj)
bt = {t: b for b, t in coord.items()}
orthmask = [sum(1 << j for j in range(40) if adj[i, j]) for i in range(40)]
bmask = {t: sum(1 << r for r in bt[t]) for t in T}
def colourable(ts):
    """exact backtracking: choose one ray per basis, chosen rays pairwise non-orthogonal (KS with exclusivity)."""
    bl = [bmask[t] for t in ts]
    def rec(todo, excluded, chosen):
        best = None; bestopts = None
        for b in todo:
            if b & chosen: continue
            opts = b & ~excluded
            if opts == 0: return False
            c = bin(opts).count('1')
            if best is None or c < bestopts: best, bestopts = b, c
            if c == 1: break
        if best is None: return True
        opts = best & ~excluded
        rest = [b for b in todo if b != best]
        while opts:
            r = opts & -opts; opts ^= r; i = r.bit_length() - 1
            if rec(rest, excluded | orthmask[i], chosen | r): return True
        return False
    return rec(bl, 0, 0)
assert colourable(T[:1]) and not colourable(T)
res = {}
# (i) deletion cores
rnd = random.Random(3); cores = []
for trial in range(300):
    cur = T[:]; rnd.shuffle(cur)
    assert not colourable(cur)
    i = 0
    while i < len(cur):
        trial_set = cur[:i] + cur[i + 1:]
        if not colourable(trial_set): cur = trial_set
        else: i += 1
    cores.append(tuple(sorted(cur)))
sizes = sorted({len(c) for c in cores})
res['deletion_core_sizes'] = {str(s): sum(1 for c in cores if len(c) == s) for s in sizes}
# (iii) structure: translate so that a core contains 0, look at difference vectors
dirs = {}
def canon_dir(d):
    d = tuple(x % 3 for x in d)
    m = tuple((2 * x) % 3 for x in d)
    return min(d, m)
for t in T:
    if t != (0, 0, 0): dirs.setdefault(canon_dir(t), None)
res['n_family_directions'] = len(dirs)        # 13
def core_profile(c):
    # is it a union of parallel triples (cosets of one direction)?  how many lines (full triples) does it contain, per direction
    cs = set(c); prof = {}
    for d in dirs:
        lines = {tuple(sorted(tuple((t[k] + s * d[k]) % 3 for k in range(3)) for s in range(3))) for t in cs}
        full = [l for l in lines if all(p in cs for p in l)]
        prof[str(d)] = len(full)
    return prof
smallest = min(cores, key=len)
res['smallest_deletion_core'] = [list(t) for t in smallest]
res['smallest_core_full_lines_per_direction'] = core_profile(smallest)
# affine-geometry test: is the smallest core an affine subspace / union of planes?
def affine_span_dim(c):
    """dimension over F3 of the affine span of the points c"""
    base = c[0]; rows = [[(x[k] - base[k]) % 3 for k in range(3)] for x in c[1:]]
    r = 0
    for col in range(3):
        piv = next((i for i in range(r, len(rows)) if rows[i][col]), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        iv = 1 if rows[r][col] == 1 else 2
        rows[r] = [(x * iv) % 3 for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][col]:
                f = rows[i][col]; rows[i] = [(x - f * y) % 3 for x, y in zip(rows[i], rows[r])]
        r += 1
    return r
res['smallest_core_affine_span_dim'] = affine_span_dim(smallest)
# (ii) exact minimum: subsets containing (0,0,0) (translation symmetry), sizes from 3 upward until found or 10
exact = None
for k in range(3, 13):
    found = None; tested = 0
    others = [t for t in T if t != (0, 0, 0)]
    for comb in itertools.combinations(others, k - 1):
        s = ((0, 0, 0),) + comb; tested += 1
        if not colourable(s): found = s; break
        if tested > 3000000: break
    res.setdefault('exact_search', {})[str(k)] = dict(tested=tested, uncolourable_found=found is not None)
    print(k, tested, found is not None, flush=True)
    if found is not None: exact = (k, found); break
if exact:
    res['exact_minimum_size'] = exact[0]; res['exact_minimum_example'] = [list(t) for t in exact[1]]
    res['exact_minimum_full_lines_per_direction'] = core_profile(exact[1])
    res['exact_minimum_affine_span_dim'] = affine_span_dim(exact[1])
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12850d_minimal_KS_torus.json'), 'w'), indent=1)
