r"""Pass 12859a -- (1) higher Bargmann invariants of the Witting states: 4-cycles a-b-c-d-a with consecutive pairs non-orthogonal.
If a diagonal is non-orthogonal the 4-cycle factorises into triangles; the genuinely new ones have both diagonals orthogonal.
Test whether their phase is fixed by the symplectic data: chi4 = B(a,b)B(b,c)B(c,d)B(d,a) mod 3 (projectively invariant).
(2) reconstruction: from the measured triangle phases (sign of Im Delta and |arg| = 30/90) recover chi on all triangles,
then solve x_ab + x_bc + x_ca = [chi*hyp-flip] over F_2 for the signs x_ab of B on the 540 non-collinear pairs.  Solution space
= gauge (rescaling of point representatives) iff the measured phases determine the symplectic form up to projective
equivalence; report rank, gauge dimension and the size of a minimal set of triangles."""
import json, os, io, contextlib, itertools
import numpy as np
import networkx as nxg
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
Vr = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
Gm = np.array([[np.vdot(Vr[a], Vr[b]) for b in range(40)] for a in range(40)])
orth = np.abs(Gm) < 1e-9
pts = [np.array(v) for v in itertools.product(range(3), repeat=4) if any(v) and v[next(i for i in range(4) if v[i])] == 1]
J = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]])
Bs = lambda u, v: int(u @ J @ v) % 3
G1 = nxg.Graph(); G2 = nxg.Graph(); G1.add_nodes_from(range(40)); G2.add_nodes_from(range(40))
for a in range(40):
    for b in range(a + 1, 40):
        if orth[a, b]: G1.add_edge(a, b)
        if Bs(pts[a], pts[b]) == 0: G2.add_edge(a, b)
phi = next(nxg.algorithms.isomorphism.GraphMatcher(G1, G2).isomorphisms_iter())
P = [pts[phi[a]] for a in range(40)]
sg = lambda x: 1 if x % 3 == 1 else -1
res = {}
# (1) 4-cycles with both diagonals orthogonal
tab = defaultdict(Counter); tab2 = defaultdict(Counter); n4 = 0
for a, b, c, d in itertools.permutations(range(40), 4):
    if a != min(a, b, c, d) or b > d: continue
    if orth[a, b] or orth[b, c] or orth[c, d] or orth[d, a]: continue
    if not (orth[a, c] and orth[b, d]): continue
    D = Gm[a, b] * Gm[b, c] * Gm[c, d] * Gm[d, a]
    chi4 = sg(Bs(P[a], P[b]) * Bs(P[b], P[c]) * Bs(P[c], P[d]) * Bs(P[d], P[a]))
    ang = int(round(np.degrees(np.angle(D)))) % 360
    eps = sg(int(round(np.linalg.det(np.array([P[a], P[b], P[c], P[d]])))) * Bs(P[a], P[b]) * Bs(P[c], P[d]))
    tab[chi4][ang] += 1; tab2[(chi4, eps)][ang] += 1; n4 += 1
res['genuine_4cycles'] = n4
res['arg_D4_by_chi4'] = {k: dict(sorted(v.items())) for k, v in sorted(tab.items())}
res['modulus_D4'] = round(float(1 / 9), 6)
res['D4_determined_by_chi4'] = all(len(v) == 1 for v in tab.values())
res['arg_D4_by_(chi4, eps=det/(B_ab B_cd))'] = {f'{k[0]},{k[1]}': dict(sorted(v.items())) for k, v in sorted(tab2.items())}
res['D4_determined_by_chi4_and_eps'] = all(len(v) == 1 for v in tab2.values())
# cone decomposition: D4 = prod_x D(x, x+, e) / prod_x |<x|e>|^2 for a cone point e non-orthogonal to all four
ok_cone, no_cone = 0, 0
for a, b, c, d in itertools.permutations(range(40), 4):
    if a != min(a, b, c, d) or b > d: continue
    if orth[a, b] or orth[b, c] or orth[c, d] or orth[d, a] or not (orth[a, c] and orth[b, d]): continue
    es = [e for e in range(40) if not any(orth[e, x] for x in (a, b, c, d))]
    if not es: no_cone += 1; continue
    e = es[0]; cyc = [a, b, c, d]
    prod = np.prod([Gm[x, y] * Gm[y, e] * Gm[e, x] for x, y in zip(cyc, cyc[1:] + cyc[:1])]) / np.prod([abs(Gm[x, e]) ** 2 for x in cyc])
    ok_cone += bool(np.isclose(prod, Gm[a, b] * Gm[b, c] * Gm[c, d] * Gm[d, a]))
res['4cycles_with_cone_point'] = ok_cone; res['4cycles_without_cone_point'] = no_cone
res['all_higher_phases_fixed_by_triangle_law'] = no_cone == 0 and ok_cone == n4
# (2) reconstruction over F_2
pairs = [(a, b) for a in range(40) for b in range(a + 1, 40) if not orth[a, b]]
pid = {p: i for i, p in enumerate(pairs)}
tri = [(a, b, c) for a, b, c in itertools.combinations(range(40), 3) if not (orth[a, b] or orth[b, c] or orth[a, c])]
# true signs of B(a,b) for a<b with the chosen representatives
xtrue = np.array([0 if Bs(P[a], P[b]) == 1 else 1 for a, b in pairs], dtype=np.uint8)
rows, rhs = [], []
for a, b, c in tri:
    D = Gm[a, b] * Gm[b, c] * Gm[c, a]
    hyp = abs(abs(np.degrees(np.angle(D))) - 90) < 1
    s = int(np.sign(D.imag)) * (-1 if hyp else 1)            # measured chi(a,b,c) = B(a,b)B(b,c)B(c,a)
    # B(c,a) = -B(a,c): sign bits x_ab + x_bc + x_ac + 1 (the minus sign) = [chi == -1]
    r = np.zeros(len(pairs), dtype=np.uint8); r[pid[(a, b)]] = 1; r[pid[(b, c)]] = 1; r[pid[(a, c)]] = 1
    rows.append(r); rhs.append((1 if s == -1 else 0) ^ 1)
M = np.array(rows); y = np.array(rhs, dtype=np.uint8)
def gf2_rank_solve(M, y):
    M = M.copy(); y = y.copy(); r = 0; piv = []
    for c in range(M.shape[1]):
        p = next((i for i in range(r, M.shape[0]) if M[i, c]), None)
        if p is None: continue
        M[[r, p]] = M[[p, r]]; y[[r, p]] = y[[p, r]]
        for i in range(M.shape[0]):
            if i != r and M[i, c]: M[i] ^= M[r]; y[i] ^= y[r]
        piv.append(c); r += 1
    consistent = not any(y[i] and not M[i].any() for i in range(M.shape[0]))
    return r, consistent
rank, ok = gf2_rank_solve(M, y)
res['unknown_signs'] = len(pairs); res['triangle_equations'] = len(tri)
res['rank'] = rank; res['consistent_with_measured_phases'] = ok
res['solution_space_dim'] = len(pairs) - rank
res['true_form_satisfies'] = bool(np.all((M.astype(int) @ xtrue.astype(int)) % 2 == y))
res['gauge_dim_expected (40 point rescalings, minus global)'] = 39
res['phases_determine_form_up_to_rescaling'] = (len(pairs) - rank == 39) and ok
res['minimal_triangles_needed'] = rank
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12859a_bargmann_higher_and_reconstruction.json'), 'w'), indent=1)
