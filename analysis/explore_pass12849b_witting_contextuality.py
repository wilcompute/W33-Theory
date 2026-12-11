r"""Pass 12849b -- can a contextuality experiment on the 40 Witting rays see the antiunitary (CP) element of W(E6)?
(a) State-independent inequality  sum_v <P_v> : quantum value 10 for every state (tight frame), noncontextual bound
    alpha(orthogonality graph) (MILP), Lovasz theta (SDP-free: eigenvalue bound for this SRG).
(b) Kochen-Specker colourability of all 40 bases and of the 28 bases {L} u {27 clock-gate bases}.
(c) Theorem check: for any real-weighted witness W = sum_v w_v P_v, the conjugated witness W^c = sum_v w_v P_{v*} has the
    same spectrum (W^c = conj(W)), and the noncontextual bound is invariant under the ray permutation v -> v*, so maximal
    quantum and classical values coincide: no optimised contextuality test distinguishes PSp(4,3) from W(E6).
    A fixed state can still be 'chiral': the operator W - W^c has nonzero expectation in suitable states.
"""
import json, os, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12847_witting_flavour.py')).read().split('# (ii) reflection group')[0]
exec(src)
res = {}
def ray_index(v):
    for j, u in enumerate(rays):
        if abs(abs(np.vdot(u, v)) - 1) < 1e-6: return j
    return None
P = [np.outer(v, v.conj()) for v in rays]
res['tight_frame'] = bool(np.allclose(sum(P), 10 * np.eye(4)))
adj = (ov < 1e-9) & ~np.eye(40, dtype=bool)
# (a) alpha: max sum x_v, x_u + x_v <= 1 for orthogonal pairs (equivalently <= 1 per basis since bases are the max cliques)
def alpha(nodes, cliques):
    idx = {v: i for i, v in enumerate(nodes)}
    A = np.zeros((len(cliques), len(nodes)))
    for r, c in enumerate(cliques):
        for v in c: A[r, idx[v]] = 1
    sol = milp(-np.ones(len(nodes)), constraints=LinearConstraint(A, -np.inf, 1), integrality=np.ones(len(nodes)), bounds=Bounds(0, 1))
    return int(round(-sol.fun))
B = [sorted(b) for b in bases]
res['alpha'] = alpha(list(range(40)), B)
ev = np.linalg.eigvalsh(adj.astype(float)); lmin = ev.min()
res['lovasz_theta_hoffman'] = round(float(40 * (-lmin) / (12 - lmin)), 6)     # = theta for vertex-transitive SRG
res['quantum_value'] = 10
# (b) KS colourability: x in {0,1}^rays, exactly one per basis
def ks_colourable(basis_list):
    nodes = sorted({v for b in basis_list for v in b}); idx = {v: i for i, v in enumerate(nodes)}
    A = np.zeros((len(basis_list), len(nodes)))
    for r, b in enumerate(basis_list):
        for v in b: A[r, idx[v]] = 1
    # also orthogonal pairs outside listed bases cannot both be 1
    extra = [(idx[u], idx[v]) for u, v in itertools.combinations(nodes, 2) if adj[u, v]]
    E = np.zeros((len(extra), len(nodes)))
    for r, (a, b) in enumerate(extra): E[r, a] = E[r, b] = 1
    sol = milp(np.zeros(len(nodes)), constraints=[LinearConstraint(A, 1, 1), LinearConstraint(E, -np.inf, 1)],
               integrality=np.ones(len(nodes)), bounds=Bounds(0, 1))
    return sol.status == 0
def max_satisfied(basis_list):
    """max number of bases containing exactly one 1, with orthogonal rays never both 1 (noncontextual score)."""
    nodes = sorted({v for b in basis_list for v in b}); idx = {v: i for i, v in enumerate(nodes)}
    nb = len(basis_list); nv = len(nodes)
    # variables x (nv), y (nb): y_b <= sum_{v in b} x_v ; sum_{v in b} x_v <= 1 automatically (orthogonal clique)
    A1 = np.zeros((nb, nv + nb)); 
    for r, b in enumerate(basis_list):
        for v in b: A1[r, idx[v]] = -1
        A1[r, nv + r] = 1
    extra = [(idx[u], idx[v]) for u, v in itertools.combinations(nodes, 2) if adj[u, v]]
    E = np.zeros((len(extra), nv + nb))
    for r, (a, b) in enumerate(extra): E[r, a] = E[r, b] = 1
    c = np.concatenate([np.zeros(nv), -np.ones(nb)])
    sol = milp(c, constraints=[LinearConstraint(A1, -np.inf, 0), LinearConstraint(E, -np.inf, 1)],
               integrality=np.ones(nv + nb), bounds=Bounds(0, 1))
    return int(round(-sol.fun))
L = frozenset(range(4)); disj = [sorted(b) for b in bases if not (b & L)]
sub28 = [sorted(L)] + disj
res['KS_all_40_bases_colourable'] = ks_colourable(B)
res['KS_28_clock_bases_colourable'] = ks_colourable(sub28)
res['KS_27_clock_bases_colourable'] = ks_colourable(disj)
res['noncontextual_max_satisfied_40'] = max_satisfied(B)
res['noncontextual_max_satisfied_28'] = max_satisfied(sub28)
res['rays_in_28'] = len({v for b in sub28 for v in b})
# (c) conjugation theorem, numerically
conj = [ray_index(v.conj()) for v in rays]
rng = np.random.default_rng(7); spec_ok = True; nc_ok = True; chiral = 0
for _ in range(20):
    w = rng.normal(size=40)
    W = sum(w[i] * P[i] for i in range(40)); Wc = sum(w[i] * P[conj[i]] for i in range(40))
    spec_ok &= np.allclose(np.linalg.eigvalsh(W), np.linalg.eigvalsh(Wc))
    spec_ok &= np.allclose(Wc, W.conj())
    psi = rng.normal(size=4) + 1j * rng.normal(size=4); psi /= np.linalg.norm(psi)
    chiral = max(chiral, abs(np.vdot(psi, (W - Wc) @ psi).real))
# classical bound invariance: the permutation v->v* is an automorphism of the orthogonality graph
res['conjugation_is_graph_automorphism'] = bool(all(adj[conj[i], conj[j]] == adj[i, j] for i in range(40) for j in range(40)))
res['conjugate_witness_same_spectrum'] = bool(spec_ok)
res['max_chiral_expectation_random_states'] = round(float(chiral), 4)
res['conclusion'] = ('optimal quantum and noncontextual values of every real-weighted ray witness are invariant under the antiunitary '
                     'element: contextuality bounds see W(E6) and PSp(4,3) identically; only fixed-state expectations of W - W^c are chiral')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12849b_witting_contextuality.json'), 'w'), indent=1)
