r"""Pass 12807: (2) the heavy-vector hypercharge share r = Delta b_1/Delta b_2 from the trinification embedding; (3) a W(E6)-invariant Landau
potential selecting one of the 40 trinifications; (1) the action of the vacuum's Weyl group on the lines through the vacuum.
(2) For any X in su(3)_L + su(3)_R (Cartan), Tr_coset(X^2) / Tr_78(X^2) is checked to be 3/4 on random X; with GUT-normalised hypercharge
    (Tr_27 Y_GUT^2 = Tr_27 T3^2) this gives Delta b_1 = Delta b_2, i.e. r = 1.
(3) Order parameter phi in the 15- or 24-dim W(E6) irrep inside R^40 (eigenspaces of the W33 adjacency, eigenvalues -4, 2).  Maximise
    F(phi) = sum_x phi_x^4 on the unit sphere (random restarts); check that maximisers are the projections of single points delta_p.
(1) W(A2^3) of the vacuum as a permutation group on the 40 points; its action on each line through p (on the three other points).
usage: py -3 analysis/explore_pass12807_vacuum_family.py"""
import itertools, json, os, importlib.util, io, contextlib
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("tri", os.path.join(HERE, "explore_pass12805_e6_trinification.py")); tri = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(tri)
roots, ip, key, A2s, triples, rootsets, Gdis, p, G = tri.roots, tri.ip, tri.key, tri.A2s, tri.triples, tri.rootsets, tri.Gdis, tri.p, tri.G
rng = np.random.default_rng(7)
# (2) trace ratio
comp = [A2s[x] for x in triples[p]]; coset = [i for i in range(72) if i not in rootsets[p]]
ratios = []
for _ in range(20):
    k = rng.choice(3, size=2, replace=False)     # pick two of the three factors as "L" and "R"
    X = sum(rng.normal() * roots[i] for c in (comp[k[0]], comp[k[1]]) for i in c)   # element of the Cartan span of those two factors
    t78 = sum((roots[i] @ G @ X) ** 2 for i in range(72)); tc = sum((roots[i] @ G @ X) ** 2 for i in coset)
    ratios.append(tc / t78)
# (3) Landau potential
A = np.zeros((40, 40))
for a, b in Gdis.edges(): A[a, b] = A[b, a] = 1
ev, V = np.linalg.eigh(A)
res3 = {}
for lam in (-4, 2):
    B = V[:, np.abs(ev - lam) < 1e-8]; d = B.shape[1]
    proj_points = B @ B.T                       # column x = projection of delta_x
    pts = proj_points / np.linalg.norm(proj_points, axis=0)
    best = []
    for _ in range(60):
        c0 = rng.normal(size=d)
        f = lambda c: -np.sum((B @ (c / np.linalg.norm(c))) ** 4)
        r = minimize(f, c0, method="BFGS"); phi = B @ (r.x / np.linalg.norm(r.x)); best.append((-r.fun, phi))
    Fmax = max(b[0] for b in best); tops = [b[1] for b in best if b[0] > Fmax - 1e-6]
    overlap = [float(np.max(np.abs(pts.T @ phi))) for phi in tops]
    F_point = float(np.sum(pts[:, 0] ** 4))
    res3[str(lam)] = dict(dim=d, F_max=float(Fmax), F_at_point_direction=F_point, n_restarts_at_max=len(tops), max_overlap_with_point_directions=min(overlap))
# (1) W(A2^3) permutation group and lines through p
def act(t_idx, a):
    imgs = []
    for ci in triples[t_idx]:
        S = frozenset(key[tuple(roots[i] - int(round(ip(roots[i], a))) * a)] for i in A2s[ci]); imgs.append(A2s.index(S))
    return triples.index(tuple(sorted(imgs)))
gens = [tuple(act(t, roots[i]) for t in range(40)) for i in rootsets[p]]
group = {tuple(range(40))}; fr = [tuple(range(40))]
while fr:
    nf = []
    for g in fr:
        for h in gens:
            c = tuple(h[g[i]] for i in range(40))
            if c not in group: group.add(c); nf.append(c)
    fr = nf
cliques4 = [c for c in tri.nx.find_cliques(Gdis) if len(c) == 4]; lines_p = [c for c in cliques4 if p in c]
line_actions = []
for L in lines_p:
    others = sorted(y for y in L if y != p)
    stab = [g for g in group if set(g[y] for y in others) == set(others)]
    perms = {tuple(others.index(g[y]) for y in others) for g in stab}
    line_actions.append(dict(points=others, induced_group_order=len(perms), contains_3cycle=any(sorted(pp) == [0, 1, 2] and pp in [(1, 2, 0), (2, 0, 1)] for pp in perms)))
lines_perm = {tuple(sorted(range(4), key=lambda i: 0)) }
line_orbit = set()
for g in group:
    img = [frozenset(g[x] for x in L) for L in lines_p]; line_orbit.add(tuple(sorted([ [frozenset(L) for L in lines_p].index(I) for I in img ])))
out = dict(trace_ratio_coset_over_78=dict(min=float(min(ratios)), max=float(max(ratios))), r_value=1.0, landau=res3, weyl_group_order=len(group), lines_through_p_actions=line_actions)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12807_vacuum_family.json"), "w"), indent=1, default=list)
print("coset/E6 trace ratio over random X in su(3)+su(3):", round(min(ratios), 6), round(max(ratios), 6))
print("Landau maxima:", res3)
print("W(A2^3) order:", len(group)); print("lines through p:", line_actions)
