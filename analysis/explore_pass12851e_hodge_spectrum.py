r"""Pass 12851e -- spectral fingerprint of the 11-cell manifold: combinatorial Hodge Laplacian on 1-cochains of the
Coxeter-orthoscheme triangulation (1562 edges).  Eigenspaces are G = PSL(2,11) x C2 modules; PSL(2,11) has irreps of
dimensions 1,5,5,10,10,11,12,12 only, so NO eigenspace can be a global triplet unless accidentally degenerate.  We list the low
levels: eigenvalue, multiplicity, G-character norm (number of irreducible constituents), and the A5 (vertex) content."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850_cup_trilinear.py')).read().split('# harmonic 1-cochains')[0]
exec(src)
Lap = (D1.T @ D1 + D0 @ D0.T).astype(float).toarray()
w, U = np.linalg.eigh(Lap)
levels = []; i = 0
while i < len(w) and len(levels) < 14:
    j = i
    while j < len(w) and abs(w[j] - w[i]) < 1e-7: j += 1
    levels.append((float(w[i]), i, j)); i = j
# G action on edges (left multiplication); edges keep their type order, so the action is a pure permutation
def perm_of(h):
    perm = np.zeros(nE, dtype=np.int64)
    for t, (lab, n) in Ed.items():
        for g in range(N):
            perm[eid[t] + lab[g]] = eid[t] + lab[S[compose(L[h], L[g])]]
    return perm
# conjugacy classes of G (via generator conjugation)
classes = []; seen = np.zeros(N, dtype=bool)
for x in range(N):
    if seen[x]: continue
    cl = {x}; fr = [x]
    while fr:
        nx = []
        for y in fr:
            for i2 in range(4):
                z = mult[lmult[y][i2]][i2]
                if z not in cl: cl.add(z); nx.append(z)
        fr = nx
    for y in cl: seen[y] = True
    classes.append(sorted(cl))
perms = {cl[0]: perm_of(cl[0]) for cl in classes}
def trace(V, perm): return float(np.trace(V.T @ V[np.argsort(perm)])) if False else float(np.sum(V * V[perm_inv(perm)]))
def perm_inv(p): q = np.empty_like(p); q[p] = np.arange(len(p)); return q
sub = closure_from([gl[1], gl[2], gl[3]])[0]
A5 = [S[x] for x in sub if x[-1] == 1]
def order(x):
    k, y = 1, x
    while y != e: y = S[compose(L[y], L[x])]; k += 1
    return k
def mul(x, y): return S[compose(L[x], L[y])]
inv = {x: next(y for y in A5 if mul(x, y) == e) for x in A5}
z5 = next(x for x in A5 if order(x) == 5)
cls5A = {mul(mul(g, z5), inv[g]) for g in A5}
r5 = (1 + 5 ** 0.5) / 2
def chi(name, x):
    o = order(x)
    tab = {'1': {1: 1, 2: 1, 3: 1}, '3': {1: 3, 2: -1, 3: 0}, "3'": {1: 3, 2: -1, 3: 0}, '4': {1: 4, 2: 0, 3: 1}, '5': {1: 5, 2: 1, 3: -1}}
    if o != 5: return tab[name][o]
    a = x in cls5A
    return {'1': 1, '3': r5 if a else 1 - r5, "3'": 1 - r5 if a else r5, '4': -1, '5': 0}[name]
A5perm = {x: perm_of(x) for x in A5}
out = []
for val, i0, j0 in levels:
    V = U[:, i0:j0]
    tr = {c[0]: float(np.sum(V * V[perm_inv(perms[c[0]])])) for c in classes}
    norm = sum(len(c) * tr[c[0]] ** 2 for c in classes) / N
    a5 = {}
    trA = {x: float(np.sum(V * V[perm_inv(A5perm[x])])) for x in A5}
    for nm in ['1', '3', "3'", '4', '5']:
        a5[nm] = round(sum(chi(nm, x) * trA[x] for x in A5) / 60, 3)
    out.append(dict(eigenvalue=round(val, 6), multiplicity=j0 - i0, G_character_norm=round(norm, 4), A5=a5))
    print(out[-1], flush=True)
res = dict(levels=out, PSL211_irrep_dims=[1, 5, 5, 10, 10, 11, 12, 12],
           any_multiplicity_3=any(o['multiplicity'] == 3 for o in out))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12851e_hodge_spectrum.json'), 'w'), indent=1)
