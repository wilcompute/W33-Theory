r"""Pass 12851 -- the 27 lines of the massless locus det Y(h) = 0 of the topological Yukawa Y(h) = tau(3, 3', h), h in the 4.
Find all lines on the cubic surface (numerically, Gauss-Newton on line charts from many starts), their intersection graph
(must be the Schlafli complement: each line meets 10), and the A5 orbits on the lines.  Compare with the W(E6) double-six
split 6 + 6 + 15 under the transitive A5 found in pass 12848e.  Also: along each line Y(h) has rank 2; record the massless
left/right vectors and whether they are constant along the line."""
import json, os, itertools
import numpy as np
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850_cup_trilinear.py')).read().split('# ---- the massless locus')[0]
src = src.replace("print(json.dumps(res, indent=1))", "").replace("json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12850_cup_trilinear.json'), 'w'), indent=1)", "")
exec(src)
R4 = {x: B4.T @ reps[x] @ B4 for x in A5}
Tn = T334 / np.abs(T334).max()
def cub(h): return np.linalg.det(np.einsum('abc,c->ab', Tn, h))
def line_res(params, chart):
    a, b, c, d = params
    # chart: permutation of coordinates; line spanned by p = e_i + a e_k + b e_l, q = e_j + c e_k + d e_l
    i, j, k, l = chart
    p = np.zeros(4); q = np.zeros(4); p[i] = 1; q[j] = 1; p[k], p[l] = a, b; q[k], q[l] = c, d
    vals = []
    for s, t in ((1, 0), (0, 1), (1, 1), (1, -1), (1, 2), (2, 1), (1, -2)):
        vals.append(cub(s * p + t * q))
    return np.array(vals)
rng2 = np.random.default_rng(5)
lines = []
def canon_line(p, q):
    M = np.array([p, q]); u, s_, vh = np.linalg.svd(M); P = vh[:2].T @ vh[:2]; return P
for chart in itertools.permutations(range(4)):
    if chart[0] > chart[1] or chart[2] > chart[3]: continue
    for t in range(400):
        r = least_squares(line_res, rng2.normal(size=4) * 2, args=(chart,), xtol=1e-14, ftol=1e-14, gtol=1e-14)
        if np.abs(r.fun).max() > 1e-10: continue
        a, b, c, d = r.x; i, j, k, l = chart
        p = np.zeros(4); q = np.zeros(4); p[i] = 1; q[j] = 1; p[k], p[l] = a, b; q[k], q[l] = c, d
        P = canon_line(p, q)
        if not any(np.abs(P - Q).max() < 1e-6 for Q in lines): lines.append(P)
    if len(lines) >= 27 and chart[0] == 2: break
res = {'lines_found': len(lines)}
def basis(P):
    w, v = np.linalg.eigh(P); return v[:, -2:]
def meet(P, Q):
    M = np.hstack([basis(P), basis(Q)]); return abs(np.linalg.det(M)) < 1e-7
n = len(lines)
adj = np.array([[i != j and meet(lines[i], lines[j]) for j in range(n)] for i in range(n)])
res['meet_degrees'] = sorted(set(adj.sum(1).tolist()))
# A5 action on lines
def img(x, P): R = R4[x]; return R @ P @ R.T
def idx(P): return next(i for i, Q in enumerate(lines) if np.abs(P - Q).max() < 1e-5)
orbits = []; seen = set()
for i in range(n):
    if i in seen: continue
    o = {idx(img(x, lines[i])) for x in A5}; seen |= o; orbits.append(sorted(o))
res['A5_orbit_sizes_on_lines'] = sorted(len(o) for o in orbits)
# double-six test: the two 6-orbits, are they a double six (each a_i meets exactly the 5 b_j with j != i, a's pairwise skew)?
six = [o for o in orbits if len(o) == 6]
if len(six) == 2:
    A_, B_ = six
    res['sixes_pairwise_skew'] = bool(not any(adj[a][b] for a, b in itertools.combinations(A_, 2)) and not any(adj[a][b] for a, b in itertools.combinations(B_, 2)))
    res["cross_meetings_per_line"] = sorted({int(sum(adj[a][b] for b in B_)) for a in A_})
    fif = [o for o in orbits if len(o) == 15]
    if fif:
        # each c-line meets exactly 2 a's and 2 b's -> labels c_ij = edge of K6 on the double six
        res['c_lines_meet_2a_2b'] = all(sum(adj[c][a] for a in A_) == 2 and sum(adj[c][b] for b in B_) == 2 for c in fif[0])
# massless vectors along each line
const = []
for P in lines:
    Bp = basis(P); vs = []
    for s in np.linspace(0, np.pi, 5)[:-1]:
        h = Bp @ np.array([np.cos(s), np.sin(s)])
        U, S_, Vh = np.linalg.svd(np.einsum('abc,c->ab', Tn, h)); vs.append((U[:, 2], Vh[2]))
    const.append((all(abs(abs(vs[0][0] @ v[0]) - 1) < 1e-6 for v in vs), all(abs(abs(vs[0][1] @ v[1]) - 1) < 1e-6 for v in vs)))
res['lines_with_constant_massless_left_vector'] = sum(1 for c in const if c[0])
res['lines_with_constant_massless_right_vector'] = sum(1 for c in const if c[1])
print(json.dumps(res, indent=1, default=int))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12851_clebsch_lines.json"), "w"), indent=1, default=int)
left_const = {i for i, c in enumerate(const) if c[0]}; right_const = {i for i, c in enumerate(const) if c[1]}
res['left_constant_lines_are_one_six'] = any(set(o) == left_const for o in six)
res['right_constant_lines_are_other_six'] = any(set(o) == right_const for o in six) and left_const != right_const
# the 6 constant massless left vectors in the 3: pairwise angles (icosahedral axes?)
L6 = []
for i in sorted(left_const):
    Bp = basis(lines[i]); h = Bp @ np.array([1.0, 0.3]); U, S_, Vh = np.linalg.svd(np.einsum('abc,c->ab', Tn, h)); L6.append(U[:, 2])
cos = sorted({round(abs(float(L6[a] @ L6[b])), 6) for a, b in itertools.combinations(range(len(L6)), 2)})
res['six_massless_left_vectors_abs_cosines'] = cos
res['icosahedral_axes_cosine_1_over_sqrt5'] = round(1 / 5 ** 0.5, 6)
print({k: res[k] for k in ['left_constant_lines_are_one_six', 'right_constant_lines_are_other_six', 'six_massless_left_vectors_abs_cosines']})
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12851_clebsch_lines.json"), "w"), indent=1, default=int)
# export for the dictionary (pass 12852b): A5 permutations on the 27 lines and the meeting graph
A5perms = [[idx(img(x, lines[i])) for i in range(n)] for x in A5]
json.dump(dict(adj=adj.astype(int).tolist(), A5=A5perms, six_left=sorted(left_const), six_right=sorted(right_const)),
          open(os.path.join(ROOT, 'data', 'explore_pass12852b_clebsch_export.json'), 'w'))
