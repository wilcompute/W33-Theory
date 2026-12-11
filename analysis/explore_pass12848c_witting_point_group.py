r"""Pass 12848c -- which index-2 subgroup of B3 is unitary on the 27 Witting bases, and what is the antiunitary coset?

Torus: bases B_t = D_t B0 (D_t = diag(1, w^a, w^b, w^c)), t in Z3^4 / Z3(1,1,1,1) = A3/3A3 = D3/3D3.
For every element g of G32 (projectively) fixing L (computational basis) and B0 we compute its action on t (an affine map
fixing 0 => linear) and do the same for complex conjugation.  Prediction: unitary part = coordinate permutations S4 = W(A3)
= T_d (contains reflections, not -1), conjugation = central inversion t -> -t, so B3 = T_d x {+-1} with the antiunitary coset
= -T_d.  The inversion is exactly the deck transformation of the FCC torus over the tomotope ((R^3/2Z^3)/+-1, parallel).
"""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12847_witting_flavour.py')).read().split('# (iii) L = computational basis')[0]
exec(src)
L = frozenset(range(4)); disj = [B for B in bases if not (B & L)]
T = list(itertools.product(range(3), repeat=3))
D = {t: np.diag([1, w ** t[0], w ** t[1], w ** t[2]]) for t in T}
B0 = disj[0]
Bt = {t: frozenset(ray_index(D[t] @ rays[j]) for j in B0) for t in T}
inv = {b: t for t, b in Bt.items()}; assert len(inv) == 27
# group elements as matrices fixing L and B0
Gm = [g for g in G if set(ray_index(g @ rays[i]) for i in L) == set(L)
      and frozenset(ray_index(g @ rays[j]) for j in B0) == B0]
def action(f):  # f maps a basis (frozenset) to a basis
    return tuple(inv[f(Bt[t])] for t in T)
acts = set()
for g in Gm:
    acts.add(action(lambda B, g=g: frozenset(ray_index(g @ rays[j]) for j in B)))
conj_act = action(lambda B: frozenset(ray_index(rays[j].conj()) for j in B))
idx = {t: i for i, t in enumerate(T)}
def lin_matrix(a):
    # images of basis vectors of Z3^3
    e = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    M = np.array([a[idx[x]] for x in e]).T % 3
    # check linear on all points
    for t in T:
        assert tuple((M @ np.array(t)) % 3) == a[idx[t]]
    return M
mats = sorted({tuple(lin_matrix(a).flatten()) for a in acts})
Cm = lin_matrix(conj_act)
res = {'unitary_point_group_order': len(mats),
       'conjugation_matrix': Cm.tolist(),
       'conjugation_is_inversion': bool((Cm % 3 == (-np.eye(3, dtype=int)) % 3).all())}
neg = tuple(((-np.eye(3, dtype=int)) % 3).flatten())
res['inversion_in_unitary'] = neg in mats
# compare with coordinate permutations of Z3^4/(1,1,1,1): t=(a,b,c) <-> (0,a,b,c)
def perm_mat(p):
    M = np.zeros((3, 3), dtype=int)
    for j in range(3):
        v = [0, 0, 0, 0]; v[j + 1] = 1
        u = [v[p.index(k)] for k in range(4)]  # permuted vector
        u = [(x - u[0]) % 3 for x in u]          # normalise first coord to 0
        M[:, j] = u[1:]
    return tuple(M.flatten())
S4 = {perm_mat(list(p)) for p in itertools.permutations(range(4))}
res['unitary_equals_coordinate_S4'] = set(mats) == S4
# determinants over the reals: lift Z3 entries {0,1,2}->{0,1,-1}; T_d has 12 det +1, 12 det -1 (6 reflections+6 S4)
def lift(m): return np.array([[x if x < 2 else -1 for x in m[3 * i:3 * i + 3]] for i in range(3)])
dets = [round(np.linalg.det(lift(m))) for m in mats]
res['det_counts'] = {str(k): dets.count(k) for k in sorted(set(dets))}
orders = []
for m in mats:
    M = lift(m); P = np.eye(3, dtype=int); k = 0
    while True:
        P = (P @ M) % 3; k += 1
        if (P == np.eye(3, dtype=int)).all(): break
    orders.append(k)
res['element_orders'] = {str(k): orders.count(k) for k in sorted(set(orders))}
res['monomial_unitaries'] = all(np.count_nonzero(np.abs(g) > 1e-9) == 4 for g in Gm)
res['interpretation'] = ('unitary point group = W(A3) = S4 = T_d acting by permuting the four computational-basis phases; '
                         'complex conjugation acts as -1 on the FCC torus D3/3D3, i.e. B3 = T_d x <-1> with antiunitary coset -T_d; '
                         'the antiunitary symmetry is the inversion whose quotient of the torus is the tomotope (parallel)')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12848c_witting_point_group.json'), 'w'), indent=1)
