"""Pass 12850i -- orbits of the unitary point group S4 = T_d (permutations of the four computational phases, pass 12848c) on the
13 Z3 directions of the family torus; check that the normals of the KS planes form the orbit of size 3 (the cube axes)."""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def perm_mat(p):
    M = np.zeros((3, 3), dtype=int)
    for j in range(3):
        v = [0, 0, 0, 0]; v[j + 1] = 1
        u = [v[p.index(k)] for k in range(4)]
        u = [(x - u[0]) % 3 for x in u]
        M[:, j] = u[1:]
    return M
G = [perm_mat(list(p)) for p in itertools.permutations(range(4))]
def canon(d):
    d = tuple(int(x) % 3 for x in d); m = tuple((2 * x) % 3 for x in d); return min(d, m)
dirs = sorted({canon(d) for d in itertools.product(range(3), repeat=3) if any(d)})
# normals transform by the inverse transpose; compute orbits of planes via normals under M^-T (mod 3)
def inv3(M):
    import sympy
    return np.array(sympy.Matrix(M.tolist()).inv_mod(3)).astype(int)
orb_dir, orb_norm = {}, {}
for d in dirs:
    orb_dir[d] = frozenset(canon(M @ np.array(d)) for M in G)
    orb_norm[d] = frozenset(canon(inv3(M).T @ np.array(d)) for M in G)
ks = load = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12850h_KS_planes.json')))['normals_of_KS_planes']
ks = {tuple(int(x) for x in s.strip('()').split(',')) for s in ks}
res = dict(direction_orbit_sizes=sorted({len(o) for o in orb_dir.values()}),
           normal_orbit_sizes=sorted(len(o) for o in set(orb_norm.values())),
           KS_normals_form_one_orbit=any(o == frozenset(ks) for o in orb_norm.values()),
           KS_normal_orbit_size=len(ks))
print(res); json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12850i_KS_normals_orbit.json'), 'w'), indent=1)
