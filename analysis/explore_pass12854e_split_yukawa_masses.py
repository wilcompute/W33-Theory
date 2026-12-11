r"""Pass 12854e -- masses from the 27 + 18 split of the E6 cubic invariant.
With the triad (W(3,3) line) chosen, the stabiliser S3 wr S3 allows two independent couplings: g_fp on the 27 family-point
tritangent planes and g_grid on the 18 grid planes.  (i) Higgs along the invariant direction (all 27 lines equally):
M = g_fp A_cross + g_grid A_par, with A_cross (6-valent: lines whose axis lines cross) and A_par (4-valent: meeting parallel
lines).  Eigenvalues and multiplicities as functions of r = g_grid / g_fp.  (ii) Higgs along one line k: the 5 planes through k
pair 10 lines: 3 family-point pairs (mass g_fp) and 2 grid pairs (mass g_grid).  (iii) Dimension of the space of S3 wr S3-
invariant cubic monomial sums on the 27 (orbits of the group on cubic monomials; permutation action, signs ignored)."""
import json, os, itertools, io, contextlib
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12853c_27_bridge.py')).read())
n = 27
Across = np.zeros((n, n)); Apar = np.zeros((n, n))
for x, y in itertools.combinations(range(n), 2):
    if adjE[x][y]:
        if trip_dirs[x] != trip_dirs[y]: Across[x, y] = Across[y, x] = 1
        else: Apar[x, y] = Apar[y, x] = 1
res = {'cross_degree': int(Across.sum(1)[0]), 'parallel_meet_degree': int(Apar.sum(1)[0]), 'commute': bool(np.allclose(Across @ Apar, Apar @ Across))}
def spec(M):
    w = np.round(np.linalg.eigvalsh(M), 6); c = Counter(w); return sorted(((float(k), v) for k, v in c.items()), reverse=True)
res['spec_cross'] = spec(Across); res['spec_par'] = spec(Apar)
# joint eigenspaces
w, V = np.linalg.eigh(Across + np.pi * Apar)
blocks = Counter(np.round(w, 6)); joint = []
for val in sorted(blocks, reverse=True):
    Vb = V[:, np.abs(w - val) < 1e-6]
    a = float(np.round(np.trace(Vb.T @ Across @ Vb) / Vb.shape[1], 6)); b = float(np.round(np.trace(Vb.T @ Apar @ Vb) / Vb.shape[1], 6))
    joint.append(dict(mult=int(Vb.shape[1]), cross_eig=a, par_eig=b))
res['joint_eigenspaces'] = joint
res['mass_formula'] = 'm = g_fp * cross_eig + g_grid * par_eig on each joint eigenspace'
# (ii) Higgs along line k
k = 0; planes_k = [t for t in itertools.combinations(range(27), 3) if k in t and adjE[t[0]][t[1]] and adjE[t[0]][t[2]] and adjE[t[1]][t[2]]]
res['planes_through_a_line'] = len(planes_k)
res['planes_through_a_line_family_vs_grid'] = dict(Counter('grid' if len({trip_dirs[x] for x in t}) == 1 else 'family' for t in planes_k))
# (iii) invariant cubic monomial classes under the stabiliser (permutation action)
mons = list(itertools.combinations_with_replacement(range(27), 3))
seen = set(); orbits = 0; orbit_types = Counter()
GXs = list(set(GX))
for m in mons:
    if m in seen: continue
    o = {tuple(sorted(g[i] for i in m)) for g in GXs}; seen |= o; orbits += 1
    t = m
    typ = 'tritangent-family' if (len(set(t)) == 3 and all(adjE[a][b] for a, b in itertools.combinations(t, 2)) and len({trip_dirs[x] for x in t}) > 1) else \
          ('tritangent-grid' if (len(set(t)) == 3 and all(adjE[a][b] for a, b in itertools.combinations(t, 2))) else 'other')
    orbit_types[typ] += 1
res['invariant_cubic_classes'] = orbits; res['invariant_cubic_class_types'] = dict(orbit_types)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12854e_split_yukawa_masses.json'), 'w'), indent=1)
