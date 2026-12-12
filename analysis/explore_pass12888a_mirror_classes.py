r"""Pass 12888a (step 3) -- physics of the monodromy classes: mirror structure of the 9 triples.

The identity map Sx -> Sy (both Fermat; the true Z3 acts by diag(1,1,w,w^2) on both) sends line n to line n.  Pass-12882a
markings differ (Sy marked with the generator diag(1,1,w^2,w)), so compute N with clsY[n] = N clsX[n] restricted to the invariant
lattices, and check whether each triple (a_i | b_i) is the x<->y mirror (N^-1 b_i | N a_i) of another certified triple.
Mirror triples on X carry the same holomorphic data as the original triples on the transposed threefold X' (bilinear
x0y0+2x1y1+4x2y3+3x3y2, a point of the same complex-structure family): the Yukawa/singlet engines never use the values of c_k.
So monodromy classes related by the mirror have identical holomorphic Yukawa structure (Levi-Civita, r = -1, protection)."""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12882a_balanced_tianyau_bundles.py')).read().split('\nout = {}')[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12882a_balanced_tianyau_bundles.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, g)
def surf(gdiag):
    cls, perm, M = g['surface_data'](gdiag)
    K = g['integer_kernel'](M - np.eye(7, dtype=int)); return np.array(cls), K
clsX, KX = surf([1, 1, g['w'], g['w'] ** 2]); clsY, KY = surf([1, 1, g['w'] ** 2, g['w']])
C = clsX.T; Ci = clsY.T
idx = []
for a in range(27):
    if np.linalg.matrix_rank(C[:, idx + [a]]) > len(idx): idx.append(a)
    if len(idx) == 7: break
N = np.rint(Ci[:, idx] @ np.linalg.inv(C[:, idx].astype(float))).astype(int)
assert np.array_equal(N @ C, Ci)
R = np.rint(np.linalg.lstsq(KY.astype(float), (N @ KX).astype(float), rcond=None)[0]).astype(int)
assert np.array_equal(N @ KX, KY @ R)
Rinv = np.rint(np.linalg.inv(R)).astype(int)
cert = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12882e_balanced_certificate.json')))['certificates']
triples = [frozenset(tuple(v) for v in c['L']) for c in cert]
mirror_of = []
for T in triples:
    M = frozenset(tuple(int(x) for x in np.concatenate([Rinv @ np.array(v[3:]), R @ np.array(v[:3])])) for v in T)
    mirror_of.append(triples.index(M) if M in triples else None)
mono = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12886a_we6_monodromy_triples.json')))['orbits']
cls_of = {i: k for k, o in enumerate(mono) for i in o}
res = dict(R_xy=R.tolist(), mirror_of=mirror_of, monodromy_orbits=mono,
           mirror_classes=sorted({tuple(sorted({cls_of[i], cls_of[m]})) for i, m in enumerate(mirror_of) if m is not None}),
           all_have_mirror=all(m is not None for m in mirror_of))
# classes up to mirror + monodromy
parent = list(range(len(mono)))
def find(a):
    while parent[a] != a: a = parent[a]
    return a
for i, m in enumerate(mirror_of):
    if m is not None: parent[find(cls_of[i])] = find(cls_of[m])
res['classes_up_to_monodromy_and_mirror'] = len({find(k) for k in range(len(mono))})
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12888a_mirror_classes.json'), 'w'), indent=1)
