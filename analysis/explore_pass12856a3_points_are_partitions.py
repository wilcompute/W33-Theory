r"""Pass 12856a3 -- the 4 family partitions of a trinification t are the 4 W(3,3) points on the line t: for each totally
singular line P of Q(4,3) through t, compute the Heisenberg centre Z(H(P)) and the plane H(P) & T(t); test that the 4 centres
are the 4 distinct body-diagonal Z3's (support 3) of T(t) = Z3^3, and that the 4 planes are the 4 planes free of axis elements."""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12856a2_centre_type.py')).read().split("HT = [k for k in H if k in T]")[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
# label translations by exponent vector (a,b,c) using axis generators
g = [next(WAi[i][k] for k in axes[i] if k != key(I6)) for i in range(3)]
vec = {}
for a in range(3):
    for b in range(3):
        for c in range(3):
            M = np.linalg.matrix_power(g[0], a) @ np.linalg.matrix_power(g[1], b) @ np.linalg.matrix_power(g[2], c)
            vec[key(M)] = (a, b, c)
assert len(vec) == 27 and set(vec) == set(T)
def heis(Pset):
    Pl_ = sorted(Pset)
    st = [M for M, _ in W if frozenset(act(M, q) for q in Pl_) == frozenset(Pl_)]
    ke = [M for M in st if all(act(M, q) == q for q in Pl_)]
    Hh = {key(M): M for M in ke if morder(M) in (1, 3)}
    Zz = [M for M in Hh.values() if all(np.array_equal(M @ N, N @ M) for N in Hh.values())]
    return Hh, Zz
through = [Q for Q in quads if t in Q]
out = {'W33_points_on_line_t': len(through), 'points': []}
centres, planes = set(), set()
for Q in through:
    Hh, Zz = heis(Q)
    cen = sorted(vec[key(M)] for M in Zz if key(M) != key(I6))
    pl = sorted(vec[k] for k in Hh if k in vec)
    centres.add(tuple(cen)); planes.add(tuple(pl))
    out['points'].append({'centre_exponents': cen, 'plane_H_and_T': pl,
                          'plane_has_axis_element': any(sum(1 for x in v if x) == 1 for v in pl)})
out['distinct_centres'] = len(centres)
diag_lines = {tuple(sorted([v, tuple((2 * x) % 3 for x in v)])) for v in vec.values() if all(v)}
out['body_diagonal_Z3s_in_T'] = len(diag_lines)
out['centres_are_all_4_diagonal_Z3s'] = {tuple(sorted(c)) for c in centres} == diag_lines
# plane = orthogonal complement of the centre under the standard dot product mod 3?
out['plane_is_dot_perp_of_centre'] = all(
    set(map(tuple, p['plane_H_and_T'])) == {v for v in vec.values() if sum(x * y for x, y in zip(v, p['centre_exponents'][0])) % 3 == 0}
    for p in out['points'])
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(ROOT, 'data', 'explore_pass12856a3_points_are_partitions.json'), 'w'), indent=1)
