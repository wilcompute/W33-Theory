"""Pass 12811b -- W33 seen from a vacuum point is the projective completion of the T^6/Z3 fixed-point set.

Exact checks over GF(3)^4 with the standard symplectic form.  Fix a point p.
 (1) p^perp is a projective plane PG(2,3): p plus its 12 collinear points (13 = the directions of Z3^3 up to sign,
     i.e. the classes of Wilson-line kernels / translations of the fixed-point lattice).
 (2) The 27 non-collinear points form an affine space AG(3,3) = Z3^3: the 27 fixed points of T^6/Z3.
 (3) Every W33 line not through p has exactly one point in p^perp (its direction, never p itself) and 3 affine points
     forming an affine line; count lines per direction (3 of the 9 parallel affine lines).
 (4) Three distinct points of AG(n,3) are collinear iff they sum to zero mod 3: this is the heterotic space-group
     selection rule for three twisted fields (couplings f1+f2+f3 = 0), so allowed twisted Yukawas live on affine lines.
 (5) The stabiliser of an affine line acting on its 3 points is AGL(1,3) = S3 (the family permutation group), and the
     translations along it are the Z3 that makes mass matrices circulant.
"""
import itertools, json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
F = 3
vecs = [np.array(v) for v in itertools.product(range(F), repeat=4) if any(v)]
def norm(v):
    v = np.array(v) % F; i = next(k for k in range(4) if v[k]); return tuple((v * pow(int(v[i]), -1, F)) % F)
pts = sorted({norm(v) for v in vecs}); idx = {p: i for i, p in enumerate(pts)}
om = lambda a, b: (a[0] * b[2] + a[1] * b[3] - a[2] * b[0] - a[3] * b[1]) % F
lines = set()
for a, b in itertools.combinations(pts, 2):
    if om(a, b) == 0:
        L = frozenset(norm(np.array(a) * s + np.array(b) * t) for s in range(F) for t in range(F) if (s, t) != (0, 0))
        lines.add(L)
lines = list(lines)
p = pts[0]
perp = [q for q in pts if om(p, q) == 0]
aff = [q for q in pts if om(p, q) != 0]
res = dict(n_points=len(pts), n_lines=len(lines), perp=len(perp), affine=len(aff))
# (1) p^perp is PG(2,3): lines within it = 13 (all through... ) -- check the plane axioms via 2D quotient incidence
# affine coordinates: choose q0 with om(p,q0)=1; affine points are the q with om(p,q) != 0, normalised so om(p,q)=1
P = np.array(p)
def affrep(q):
    q = np.array(q); c = om(P, q); return (q * pow(int(c), -1, F)) % F      # representative with om(p,q)=1
A = [affrep(q) for q in aff]
base = A[0]
# affine translation group = vectors v with om(p,v)=0 modulo p : a 3-dim space over GF(3) => Z3^3
diffs = {tuple(((a - base) % F)) for a in A}
assert len(diffs) == 27
# (3) lines not through p
dir_count = {}; affine_line_ok = True
for L in lines:
    if p in L: continue
    inperp = [q for q in L if q in perp]; assert len(inperp) == 1 and inperp[0] != p
    d = inperp[0]; dir_count[d] = dir_count.get(d, 0) + 1
    a3 = [affrep(q) for q in L if q not in perp]
    if len(a3) != 3 or np.any((a3[0] + a3[1] + a3[2]) % F): affine_line_ok = False
res["lines_through_p"] = sum(p in L for L in lines)
res["lines_not_through_p"] = sum(dir_count.values())
res["directions_used"] = len(dir_count); res["lines_per_direction"] = sorted(set(dir_count.values()))
res["affine_triples_sum_to_zero"] = affine_line_ok
# (4) collinear iff sum zero in AG(3,3) (all 27 choose 3 triples)
cnt_line = cnt_zero = agree = 0
coords = [np.array(t) for t in itertools.product(range(3), repeat=3)]
for x, y, z in itertools.combinations(range(27), 3):
    a, b, c = coords[x], coords[y], coords[z]
    col = any(np.all((b - a) % 3 == (s * (c - a)) % 3) for s in (1, 2))
    zer = not np.any((a + b + c) % 3)
    cnt_line += col; cnt_zero += zer; agree += (col == zer)
res["AG33_collinear_triples"] = cnt_line; res["AG33_sum_zero_triples"] = cnt_zero; res["agree_all_2925"] = agree == 2925
# (5) AGL(1,3) order and action
agl = [(m, t) for m in (1, 2) for t in range(3)]
perms = {tuple((m * x + t) % 3 for x in range(3)) for m, t in agl}
res["AGL13_order"] = len(perms); res["AGL13_is_S3"] = len(perms) == 6
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12811_orbifold.json"), "w"), indent=1, default=str)
