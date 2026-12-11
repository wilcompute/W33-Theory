r"""Pass 12866a.
(1) Democracy = F-theory rank one.  A single Yukawa point gives a rank-one Yukawa matrix at leading order (Heckman-Vafa); our
    Delta(27) fit was forced to the democratic rank-one point.  For Y = u u^T + eps A + eps^2 B with generic complex Gaussian
    A, B (no structure), the invariant c = m1 m3 / m2^2 is O(1): its distribution, and where the observed c (up 0.57, down 2.8,
    lepton 0.081, at M_Z) fall.
(3) Mod-3 triality: monomial automorphisms of the E6 glue (A2*/A2)^3 = F_3^3 with q = sum x_i^2 (times 2/3) that preserve the
    repetition code; image on the 3 coordinates and splitting.
(5) D4 per tritangent plane: the E6 roots orthogonal to the three line-weights of a plane form a D4 (24 roots); the plane
    stabiliser (order 1152) acts faithfully on them, i.e. it IS Aut(D4) = W(F4) -- the point group of the parallel D4-lattice
    models.  The projections of the three line-weights onto the D4 span lie in the three non-trivial classes of D4*/D4
    (8v, 8s, 8c): the three lines of a tritangent plane are the triality triple."""
import json, os, io, contextlib, itertools
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rng = np.random.default_rng(128661)
res = {}
obs = {'up': 0.569, 'down': 2.771, 'lepton': 0.081}
cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
dist = {}
for eps in (0.05, 0.1, 0.2):
    cs = []
    for _ in range(20000):
        u = cg(3); u /= np.linalg.norm(u)
        Y = np.outer(u, u) + eps * cg(3, 3) / np.sqrt(2) + eps ** 2 * cg(3, 3) / np.sqrt(2)
        s = np.linalg.svd(Y, compute_uv=False)
        cs.append(s[2] * s[0] / s[1] ** 2)
    lc = np.log10(cs)
    dist[eps] = dict(median_c=round(float(10 ** np.median(lc)), 3), q05=round(float(10 ** np.quantile(lc, 0.05)), 3),
                     q95=round(float(10 ** np.quantile(lc, 0.95)), 3),
                     frac_below_lepton=round(float(np.mean(lc < np.log10(obs['lepton']))), 4),
                     frac_above_down=round(float(np.mean(lc > np.log10(obs['down']))), 4))
res['c_distribution_rank_one_plus_generic'] = {str(k): v for k, v in dist.items()}
# (3) mod-3 triality on the E6 glue
rep = {(0, 0, 0), (1, 1, 1), (2, 2, 2)}
mono = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, 2), repeat=3):
        def f(v, perm=perm, sg=sg): return tuple((sg[i] * v[perm[i]]) % 3 for i in range(3))
        if {f(c) for c in rep} == rep: mono.append((perm, sg))
res['repetition_code_monomial_automorphisms'] = len(mono)
res['image_on_coordinates'] = len({p for p, _ in mono})
res['split_S3'] = any(sg == (1, 1, 1) for p, sg in mono) and len({p for p, sg in mono if sg == (1, 1, 1)}) == 6
# (5) D4 per tritangent plane
_keep = dict(res)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12848e_A5_27lines.py')).read().split("res['A5_classes'] = out")[0])
res = _keep
Ainv_ = np.linalg.inv(A.astype(float))
ip = lambda i, j: float(np.array(wts[i]) @ Ainv_ @ np.array(wts[j]))
meet = lambda i, j: i != j and abs(ip(i, j) + 2 / 3) < 1e-6
planes = [t for t in itertools.combinations(range(27), 3) if meet(t[0], t[1]) and meet(t[0], t[2]) and meet(t[1], t[2])]
pl = planes[0]
# pairing weight (weight coords) with root (root coords): w . r  (w in fundamental-weight basis, r in simple-root basis)
D4 = [np.array(r) for r in roots if all(int(np.array(wts[i]) @ np.array(r)) == 0 for i in pl)]
res2 = {'D4_roots_orthogonal_to_plane': len(D4)}
G = np.array([[int(a @ A @ b) for b in D4] for a in D4])
res2['D4_rank'] = int(np.linalg.matrix_rank(np.array(D4)))
img = lambda N, i: widx[tuple(N @ np.array(wts[i]))]
stab = [(M, N) for M, N in W if frozenset(img(N, i) for i in pl) == frozenset(pl)]
Dset = {tuple(r): k for k, r in enumerate(D4)}
perms = {tuple(Dset[tuple(M @ r)] for r in D4) for M, N in stab}
res2['plane_stabiliser_order'] = len(stab)
res2['faithful_on_D4_roots'] = len(perms) == len(stab)
# projections of the 3 line weights onto span(D4) in the E6 inner product (roots: A; weights: A^-1 metric)
Rm = np.array(D4[:]).T.astype(float)                          # 6 x 24 root coords
basis = []
for r in D4:
    if np.linalg.matrix_rank(np.array(basis + [r])) > len(basis): basis.append(r)
Bm = np.array(basis).T.astype(float)                          # 6 x 4 in root coords
Gram = Bm.T @ A @ Bm
def proj_coeffs(i):
    # coefficients c with projection = Bm c: solve Gram c = (w . b_k) where w.b = wts . b (weight-root pairing)
    rhs = np.array([float(np.array(wts[i]) @ b) for b in Bm.T])
    return np.linalg.solve(Gram, rhs)
eights = [sorted(j for j in range(27) if j not in pl and meet(i, j)) for i in pl]
res2['eights_sizes'] = [len(e) for e in eights]
res2['eights_partition_the_other_24'] = sorted(sum(eights, [])) == sorted(j for j in range(27) if j not in pl)
Rc = np.array([np.linalg.solve(Gram, Bm.T @ A @ r) for r in D4])
def int_span_ok(Bz):
    return all(np.allclose(np.linalg.solve(Bz.T, rc), np.round(np.linalg.solve(Bz.T, rc)), atol=1e-8) for rc in Rc)
Zb = next(np.array(c) for c in itertools.combinations(Rc, 4) if abs(np.linalg.det(np.array(c))) > 1e-9 and int_span_ok(np.array(c)))
inL = lambda x: np.allclose(np.linalg.solve(Zb.T, x), np.round(np.linalg.solve(Zb.T, x)), atol=1e-8)
cls = []
for E in eights:
    P = [proj_coeffs(j) for j in E]
    same = all(inL(P[0] - q) for q in P)                     # one D4*/D4 class per eight
    cls.append(dict(one_class=bool(same), in_root_lattice=bool(inL(P[0])), norm=round(float(P[0] @ Gram @ P[0]), 4),
                    D4_orbit_size_under_kernel=None))
    res2.setdefault('rep', []).append(P[0])
reps = res2.pop('rep')
res2['eights_classes'] = cls
res2['eights_pairwise_distinct_classes'] = all(not inL(reps[a] - reps[b]) for a, b in ((0, 1), (0, 2), (1, 2)))
res2['eights_nontrivial_classes'] = all(not c['in_root_lattice'] for c in cls)
kern = [(M, N) for M, N in stab if all(img(N, i) == i for i in pl)]
res2['kernel_W(D4)_orbits_on_eights'] = [len({img(N, E[0]) for _, N in kern}) for E in eights]
res2['three_lines_index_the_triality_triple'] = res2['eights_pairwise_distinct_classes'] and res2['eights_nontrivial_classes'] and all(c['one_class'] for c in cls)
res.update(res2)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12866a_rank_one_d4_lines.json'), 'w'), indent=1)
