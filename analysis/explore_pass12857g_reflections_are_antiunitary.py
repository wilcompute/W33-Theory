r"""Pass 12857g -- the sign character of W(E6) is the chirality of the Witting geometric phase.
Witting rays = points of W(3,3) (orthogonal = collinear).  Map rays to totally singular lines of Q(4,3) (the W33 points in the
E6 model, pass 12856a) by an isomorphism of the collinearity graphs; for every element of W(E6) (51840) compute the induced
permutation pi of the 40 rays and test, on all 3240 triangles, whether D(pi a, pi b, pi c) = D(a,b,c) (unitary) or conj(D)
(antiunitary).  Expectation: unitary <=> det = +1 (the simple group PSp(4,3) = G32 / centre), antiunitary <=> det = -1; every
reflection antiunitary.  Also: |arg D| = 90 deg exactly for triangles with 4 common perpendicular points, 30 deg for 1."""
import json, os, io, contextlib, itertools
import numpy as np
import networkx as nxg
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
Vr = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
Gm = np.array([[np.vdot(Vr[a], Vr[b]) for b in range(40)] for a in range(40)])
orth = np.abs(Gm) < 1e-9
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12848e_A5_27lines.py')).read().split("res['A5_classes'] = out")[0])
perp = lambda a, b: B(a, b) == 0
quads = set()
for a in iso:
    for b in iso:
        if a < b and perp(a, b):
            Sx = [c for c in iso if c not in (a, b) and perp(a, c) and perp(b, c)]
            for c in Sx:
                d = [x for x in Sx if x != c and perp(c, x)]
                if len(d) == 1: quads.add(frozenset([a, b, c, d[0]]))
quads = sorted(quads, key=sorted); assert len(quads) == 40
qidx = {q: i for i, q in enumerate(quads)}
G1 = nxg.Graph(); G1.add_nodes_from(range(40)); G2 = nxg.Graph(); G2.add_nodes_from(range(40))
for a in range(40):
    for b in range(a + 1, 40):
        if orth[a, b]: G1.add_edge(a, b)
        if len(quads[a] & quads[b]) == 1: G2.add_edge(a, b)
phi = next(nxg.algorithms.isomorphism.GraphMatcher(G1, G2).isomorphisms_iter())     # ray -> quad
inv = {v: k for k, v in phi.items()}
tri = np.array([(a, b, c) for a, b, c in itertools.combinations(range(40), 3) if not (orth[a, b] or orth[b, c] or orth[a, c])])
D3 = np.zeros((40, 40, 40), complex)
for a in range(40):
    for b in range(40):
        D3[a, b, :] = Gm[a, b] * Gm[b, :] * Gm[:, a]
D0 = D3[tri[:, 0], tri[:, 1], tri[:, 2]]
res = {'triangles': len(tri), 'all_triangles_nonreal': bool(np.all(np.abs(D0.imag) > 1e-9))}
cperp = np.array([int(np.sum(orth[a] & orth[b] & orth[c])) for a, b, c in tri])
ang = np.round(np.degrees(np.abs(np.angle(D0)))).astype(int)
res['|arg D| by common perp'] = {int(k): sorted(set(ang[cperp == k].tolist())) for k in sorted(set(cperp.tolist()))}
act = lambda M, q: ptkey(M @ np.array(q))
stats = Counter(); refl_stats = Counter()
roots_set = {tuple(r) for r in roots}
def is_reflection(M):
    D = M - I6
    return np.linalg.matrix_rank(D) == 1 and np.array_equal(M @ M, I6)
for M, N in W:
    qperm = [qidx[frozenset(act(M, q) for q in quads[i])] for i in range(40)]
    pi = np.array([inv[qperm[phi[a]]] for a in range(40)])
    Dp = D3[pi[tri[:, 0]], pi[tri[:, 1]], pi[tri[:, 2]]]
    kind = 'unitary' if np.allclose(Dp, D0) else ('antiunitary' if np.allclose(Dp, D0.conj()) else 'neither')
    det = int(round(np.linalg.det(M)))
    stats[(kind, det)] += 1
    if is_reflection(M): refl_stats[kind] += 1
res['kind_by_det'] = {f'{k},{d:+d}': v for (k, d), v in sorted(stats.items())}
res['reflections'] = dict(refl_stats)
res['sign_character_is_chirality'] = set(stats) == {('unitary', 1), ('antiunitary', -1)}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12857g_reflections_are_antiunitary.json'), 'w'), indent=1)
