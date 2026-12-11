r"""Pass 12877b -- which of the 200 tritangent-plane partitions of the 27 lines is the Hesse-SIC partition (pass 12877a)?
Invariant: for a partition P (9 planes), the number of the 45 tritangent planes that meet every plane of P in exactly one line
(transversal planes).  Computed for all 200 partitions in the E6 matrix model, split by point (sign-even, 40) / flag (160),
and for the SIC partition in the Witting model (lines = 27 non-orthogonal partners of p; meet <=> orthogonal or
|arg Delta(p,a,b)| = 90 deg)."""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
# E6 matrix model
ents = [(X, i, j) for X in range(3) for i in range(3) for j in range(3)]
eid = {e: k for k, e in enumerate(ents)}
mons = []
for X in range(3):
    for perm in itertools.permutations(range(3)):
        mons.append((frozenset(eid[(X, i, perm[i])] for i in range(3)), int(round(np.linalg.det(np.eye(3)[list(perm)])))))
for i in range(3):
    for j in range(3):
        for k in range(3): mons.append((frozenset([eid[(0, i, j)], eid[(1, j, k)], eid[(2, k, i)]]), -1))
sign = dict(mons); planes = list(sign)
covers = []
def search(rem, ch, planes=planes, out=covers):
    if not rem: out.append(frozenset(ch)); return
    x = min(rem)
    for pl in planes:
        if x in pl and pl <= rem: search(rem - pl, ch + [pl], planes, out)
search(frozenset(range(27)), [])
def transversals(P, planes):
    return sum(1 for T in planes if all(len(T & Q) == 1 for Q in P))
from collections import Counter
def profile(P, allc): return tuple(sorted(Counter(len(P & Q) for Q in allc if Q != P).items()))
inv = {'point': set(), 'flag': set()}
for P in covers:
    typ = 'point' if np.prod([sign[q] for q in P]) == 1 else 'flag'
    inv[typ].add(profile(P, covers))
res['E6_profiles'] = {k: [list(map(list, x)) for x in sorted(v)] for k, v in inv.items()}
# Witting model
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
_k = dict(res)
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = _k
V = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
G = np.array([[np.vdot(V[a], V[b]) for b in range(40)] for a in range(40)])
orth = np.abs(G) < 1e-9
p = 0
nb = [a for a in range(40) if a != p and not orth[p, a]]
li = {a: i for i, a in enumerate(nb)}
def meets(a, b):
    if orth[a, b]: return True
    D = G[p, a] * G[a, b] * G[b, p]
    return abs(abs(np.degrees(np.angle(D))) - 90) < 1
wplanes = [frozenset(li[x] for x in t) for t in itertools.combinations(nb, 3) if all(meets(x, y) for x, y in itertools.combinations(t, 2))]
res['witting_tritangent_planes'] = len(wplanes)
wcovers = []
search(frozenset(range(27)), [], wplanes, wcovers)
res['witting_partitions'] = len(wcovers)
Pp = np.eye(4) - np.outer(V[p], V[p].conj())
proj = [(Pp @ V[a]) / np.linalg.norm(Pp @ V[a]) for a in nb]
fib = {}
for a, x in zip(nb, proj):
    key = next((k for k in fib if abs(abs(np.vdot(x, fib[k][0])) - 1) < 1e-9), None)
    if key is None: fib[len(fib)] = (x, [a])
    else: fib[key][1].append(a)
sicP = frozenset(frozenset(li[a] for a in v[1]) for v in fib.values())
res['SIC_partition_is_valid'] = sicP in set(wcovers)
sp = profile(sicP, wcovers)
res['SIC_profile'] = list(map(list, sp))
res['SIC_partition_class'] = 'point' if sp in inv['point'] and sp not in inv['flag'] else ('flag' if sp in inv['flag'] and sp not in inv['point'] else 'ambiguous')
wp = Counter(profile(P, wcovers) for P in wcovers)
res['witting_profile_counts'] = [[list(map(list, k)), v] for k, v in wp.items()]
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12877b_sic_partition_class.json'), 'w'), indent=1)
