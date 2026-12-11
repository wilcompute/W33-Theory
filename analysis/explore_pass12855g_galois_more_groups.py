r"""Pass 12855g -- extra group hypotheses for the Frobenius statistics of pass 12855f: the pointwise stabiliser of a grid
(9 lines of a trihedral pair fixed individually: the Cayley-Salmon surface with rational linear forms has the 9 lines
L_i = M_j = 0 defined over Q) and the trinification / Steiner-triad group S3 wr S3 (1296)."""
import json, os, io, contextlib, itertools
import numpy as np
from collections import Counter
from math import log
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12848e_A5_27lines.py')).read().split("res['A5_classes'] = out")[0])
prev = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12855f_galois_frobenius.json')))
def dist(mats):
    c = Counter(int(round(np.trace(M))) for M, _ in mats); n = sum(c.values()); return {k: v / n for k, v in sorted(c.items())}
Ainv_ = np.linalg.inv(A.astype(float))
adj27 = [[int(i != j and abs(float(np.array(wts[i]) @ Ainv_ @ np.array(wts[j])) + 2 / 3) < 1e-6) for j in range(27)] for i in range(27)]
tri = [frozenset(t) for t in itertools.combinations(range(27), 3) if adj27[t[0]][t[1]] and adj27[t[0]][t[2]] and adj27[t[1]][t[2]]]
# a grid: 3 disjoint planes R and 3 disjoint planes C with |r cap c| = 1
grid = None
for R in itertools.combinations(tri, 3):
    if any(a & b for a, b in itertools.combinations(R, 2)): continue
    L9 = frozenset().union(*R)
    Cs = [p for p in tri if p <= L9 and p not in R and all(len(p & r) == 1 for r in R)]
    if len(Cs) >= 3: grid = L9; break
img = lambda N, i: widx[tuple(N @ np.array(wts[i]))]
G_point = [(M, N) for M, N in W if all(img(N, i) == i for i in grid)]
# trinification group = stabiliser of an isotropic point (pass 12855b)
p0 = iso[0]; G_tri = [(M, N) for M, N in W if ptkey(M @ np.array(p0)) == p0]
groups = {g: {int(k): v for k, v in d.items()} for g, d in prev['group_trace_distributions'].items()}
groups['grid pointwise'] = dist(G_point); groups['trinification S3wrS3'] = dist(G_tri)
res = {'orders': {'grid pointwise': len(G_point), 'trinification S3wrS3': len(G_tri)}, 'group_trace_distributions_added': {k: groups[k] for k in ('grid pointwise', 'trinification S3wrS3')}}
for name in ('generic', 'cayley_salmon', 'determinantal'):
    h = {int(k): v for k, v in prev[name]['a_p_histogram'].items()}
    ll = {g: round(sum(c * log(groups[g].get(k, 1e-9)) for k, c in h.items()), 1) for g in groups}
    res[name] = dict(loglik=ll, best=max(ll, key=ll.get))
    print(name, res[name], flush=True)
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12855g_galois_more_groups.json'), 'w'), indent=1)
