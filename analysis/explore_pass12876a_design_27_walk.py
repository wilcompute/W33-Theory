r"""Pass 12876a -- three new outside-the-box tests.
(A) Complex projective t-designs: frame potentials F_t = (1/N^2) sum_{a,b} |<a|b>|^{2t} versus the Welch bound 1/C(d+t-1, t)
    for the 40 Witting states in C^4 (t = 1, 2, 3, 4).  A t-design makes the 40 states a tomography/shadow ensemble.
(B) The 27 lines inside the quantum configuration: for a fixed Witting state p, the 27 states non-orthogonal to p (the vertex
    figure, Hessian polyhedron).  Their mutual orthogonality graph: degree, strongly-regular parameters, isomorphism with the
    Schlaefli graph (27 lines: meet / skew, degrees 10 / 16).  Bargmann phase of (p, a, b) for non-orthogonal neighbours a, b
    versus meet/skew of the corresponding lines.
(C) Continuous-time quantum walk on the W(3,3) collinearity graph SRG(40,12,2,4): spectrum {12, 2, -4} is integral, so the
    walk is periodic; period, and perfect state transfer (|<b|e^{-iAt}|a>| = 1 for some a != b)?"""
import json, os, io, contextlib, itertools, math
import numpy as np
import networkx as nxg
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = {}
V = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
G = np.array([[np.vdot(V[a], V[b]) for b in range(40)] for a in range(40)])
A2 = np.abs(G) ** 2
d, N = 4, 40
des = {}
for t in (1, 2, 3, 4):
    F = float(np.sum(A2 ** t) / N ** 2); W = 1 / math.comb(d + t - 1, t)
    des[t] = dict(frame_potential=round(F, 6), welch_bound=round(W, 6), is_t_design=abs(F - W) < 1e-9)
res['t_design'] = des
res['max_t'] = max([t for t, v in des.items() if v['is_t_design']], default=0)
# (B)
orth = np.abs(G) < 1e-9
p = 0
nbr = [a for a in range(40) if a != p and not orth[p, a]]
res['nonorthogonal_neighbours'] = len(nbr)
H = nxg.Graph(); H.add_nodes_from(nbr)
for a, b in itertools.combinations(nbr, 2):
    if orth[a, b]: H.add_edge(a, b)
degs = sorted({dd for _, dd in H.degree()}); res['orthogonality_degree_among_27'] = degs
# SRG parameters
lam = sorted({len(set(H[a]) & set(H[b])) for a, b in H.edges()})
mu = sorted({len(set(H[a]) & set(H[b])) for a, b in itertools.combinations(nbr, 2) if not H.has_edge(a, b)})
res['srg_params'] = dict(k=degs, lam=lam, mu=mu)
# Schlaefli graph (27 lines, adjacency = meeting, degree 10) and its complement (skew, degree 16)
_keep = dict(res); _GW, _OW, _PW, _NB = G.copy(), orth.copy(), p, list(nbr)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12848e_A5_27lines.py')).read().split("res['A5_classes'] = out")[0])
res = _keep; Gl = G
G, orth, p, nbr = _GW, _OW, _PW, _NB
# graph on the 27 neighbours: also test 'non-orthogonal with a given Bargmann class' as adjacency
for cls_ in (30, 90):
    Hc = nxg.Graph(); Hc.add_nodes_from(nbr)
    for a, b in itertools.combinations(nbr, 2):
        if not orth[a, b] and int(round(abs(np.degrees(np.angle(G[p, a] * G[a, b] * G[b, p]))))) == cls_: Hc.add_edge(a, b)
    res[f'graph_|argDelta(p,a,b)|={cls_}_degrees'] = sorted({dd for _, dd in Hc.degree()})
    res[f'graph_|argDelta(p,a,b)|={cls_}_is_Schlaefli_meeting'] = None
Ainv_ = np.linalg.inv(A.astype(float))
meet = lambda i, j: i != j and abs(float(np.array(wts[i]) @ Ainv_ @ np.array(wts[j])) + 2 / 3) < 1e-6
S = nxg.Graph(); S.add_nodes_from(range(27))
for i, j in itertools.combinations(range(27), 2):
    if meet(i, j): S.add_edge(i, j)
Sc = nxg.complement(S)
for cls_ in (30, 90):
    Hc = nxg.Graph(); Hc.add_nodes_from(nbr)
    for a, b in itertools.combinations(nbr, 2):
        if not orth[a, b] and int(round(abs(np.degrees(np.angle(G[p, a] * G[a, b] * G[b, p]))))) == cls_: Hc.add_edge(a, b)
    res[f'graph_|argDelta(p,a,b)|={cls_}_is_Schlaefli_meeting'] = nxg.is_isomorphic(Hc, S)
    res[f'graph_|argDelta(p,a,b)|={cls_}_is_Schlaefli_skew'] = nxg.is_isomorphic(Hc, Sc)
iso_meet = nxg.is_isomorphic(H, S); iso_skew = nxg.is_isomorphic(H, Sc)
res['orthogonality_among_27_is_meeting_graph'] = iso_meet
res['orthogonality_among_27_is_skew_graph'] = iso_skew
phi = next(nxg.algorithms.isomorphism.GraphMatcher(H, S if iso_meet else Sc).isomorphisms_iter()) if (iso_meet or iso_skew) else None
if phi:
    tab = {}
    for a, b in itertools.combinations(nbr, 2):
        if orth[a, b]: continue
        D = G[p, a] * G[a, b] * G[b, p]
        key = (int(round(abs(np.degrees(np.angle(D))))), 'meet' if meet(phi[a], phi[b]) else 'skew')
        tab[key] = tab.get(key, 0) + 1
    res['nonorthogonal_neighbour_pairs_(|argDelta|, lines)'] = {f'{k[0]},{k[1]}': v for k, v in sorted(tab.items())}
    # tritangent planes = triangles of the meeting graph; in the quantum picture?
    tri = [t for t in itertools.combinations(nbr, 3) if all((orth[x, y] if iso_meet else not orth[x, y]) for x, y in itertools.combinations(t, 2))]
    res['tritangent_planes_found'] = len(tri)
    # sign of the three-neighbour Bargmann invariant for tritangent planes (if pairwise non-orthogonal)
    if not iso_meet:
        cls = {}
        for t in tri:
            a, b, c = t; D = G[a, b] * G[b, c] * G[c, a]
            k_ = int(round(np.degrees(np.angle(D)))); cls[k_] = cls.get(k_, 0) + 1
        res['tritangent_plane_Bargmann_phases'] = cls
# (C) quantum walk
Adj = orth.astype(float); np.fill_diagonal(Adj, 0)
ev, U = np.linalg.eigh(Adj)
res['walk_spectrum'] = sorted({int(round(x)) for x in ev})
def amp(t): return U @ np.diag(np.exp(-1j * ev * t)) @ U.conj().T
period = None
for T in np.linspace(0.01, 2 * np.pi, 6280):
    if np.allclose(np.abs(np.diag(amp(T))), 1, atol=1e-6): period = round(float(T), 4); break
res['walk_period'] = period
best = 0.0; when = None
for T in np.linspace(0.01, 2 * np.pi, 2000):
    M = np.abs(amp(T)); np.fill_diagonal(M, 0)
    if M.max() > best: best, when = float(M.max()), float(T)
res['max_transfer_probability_amplitude'] = round(best, 6); res['at_time'] = round(when, 4)
res['perfect_state_transfer'] = best > 1 - 1e-6
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12876a_design_27_walk.json'), 'w'), indent=1, default=str)
