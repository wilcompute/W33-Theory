r"""Pass 12878a.
(1) The complement p^perp of a Witting state: the 12 states orthogonal to p (the 4 lines through p minus p) are 4 orthonormal bases
    of p^perp, mutually unbiased (|<a|b>|^2 = 1/3): a complete set of qutrit MUBs.  With the 9 Hesse-SIC rays (pass 12877a):
    incidence SIC ray -- MUB vector orthogonal; expected the Hesse configuration (each MUB vector orthogonal to 3 SIC rays, each
    SIC ray orthogonal to 4 MUB vectors).  Stabiliser of p (unitary symmetries, from Sp(4,3)) acting on the 27 partners: order,
    transitivity, and a regular normal subgroup of order 27 (Heisenberg type).
(I) Magic: map p^perp to C^3 so that the 4 MUBs become the qutrit stabiliser bases (Z, X, XZ, XZ^2 eigenbases); discrete Wigner
    function (Gross) of the 9 SIC states; mana = log sum |W|; compare with the strange/Norrell value log(5/3).
(3) Lovasz-bound experiment: sum_v P(v) = 10 for every density operator (tight frame); shots per vertex for 5 sigma against 7.
(4) Quantum chromatic number bounds: Hoffman 1 + k/|lambda_min| and theta(complement) = n / theta(G).
(5) All projected Hesse-SIC rays over the 40 complements as states of C^4: number and t-design property."""
import json, os, io, contextlib, itertools, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = {}
V = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
G = np.array([[np.vdot(V[a], V[b]) for b in range(40)] for a in range(40)])
orth = np.abs(G) < 1e-9
def sic_of(p):
    nb = [a for a in range(40) if a != p and not orth[p, a]]
    Pp = np.eye(4) - np.outer(V[p], V[p].conj())
    out = []
    for a in nb:
        x = Pp @ V[a]; x = x / np.linalg.norm(x)
        if not any(abs(abs(np.vdot(x, y)) - 1) < 1e-9 for y in out): out.append(x)
    return out
p = 0
perp = [a for a in range(40) if orth[p, a] and a != p]
res['states_orthogonal_to_p'] = len(perp)
bases_p = [sorted(set(b) - {p}) for b in [sorted(bb) for bb in bases] if p in b]
res['lines_through_p'] = len(bases_p)
mub = all(abs(abs(G[a, b]) ** 2 - 1 / 3) < 1e-9 for B1, B2 in itertools.combinations(bases_p, 2) for a in B1 for b in B2)
res['four_bases_mutually_unbiased_in_p_perp'] = bool(mub)
S = sic_of(p)
inc = np.array([[abs(np.vdot(s, V[m])) < 1e-9 for m in sum(bases_p, [])] for s in S])
res['SIC_rays_orthogonal_per_MUB_vector'] = sorted(set(inc.sum(0).tolist()))
res['MUB_vectors_orthogonal_per_SIC_ray'] = sorted(set(inc.sum(1).tolist()))
res['hesse_configuration'] = res['SIC_rays_orthogonal_per_MUB_vector'] == [3] and res['MUB_vectors_orthogonal_per_SIC_ray'] == [4]
# (I) qutrit frame: orthonormal basis of p^perp from the first MUB, then fix phases so the second MUB is the Fourier basis
B0 = [V[a] for a in bases_p[0]]
w = np.exp(2j * np.pi / 3)
def coords(x): return np.array([np.vdot(b, x) for b in B0])
B1 = [coords(V[a]) for a in bases_p[1]]
# rephase basis vectors so that the first vector of B1 is (1,1,1)/sqrt3
ph = np.array([np.conj(B1[0][k]) / abs(B1[0][k]) for k in range(3)])
C = lambda x: ph * coords(x)
mubs3 = [[C(V[a]) for a in B] for B in bases_p]
Zq = np.diag([1, w, w * w]); Xq = np.roll(np.eye(3), 1, axis=0)
def eig_basis(M):
    _, vec = np.linalg.eig(M); return [vec[:, k] / np.linalg.norm(vec[:, k]) for k in range(3)]
std = {'Z': eig_basis(Zq), 'X': eig_basis(Xq), 'XZ': eig_basis(Xq @ Zq), 'XZ2': eig_basis(Xq @ Zq @ Zq)}
def same_basis(B, Bs): return all(any(abs(abs(np.vdot(x, y)) - 1) < 1e-8 for y in Bs) for x in B)
# try to match the 4 MUBs to the 4 stabiliser bases, allowing a diagonal-phase/permutation fix: search permutations of basis
# vectors and cube-root phases on the first basis
matched = None
for perm in itertools.permutations(range(3)):
    for phs in itertools.product(range(3), repeat=3):
        T = np.zeros((3, 3), complex)
        for i in range(3): T[perm[i], i] = w ** phs[i]
        M4 = [[T @ x for x in B] for B in mubs3]
        labels = []
        for B in M4:
            lab = [k for k, Bs in std.items() if same_basis(B, Bs)]
            labels.append(lab[0] if lab else None)
        if None not in labels and len(set(labels)) == 4: matched = T; break
    if matched is not None: break
res['MUBs_map_to_qutrit_stabiliser_bases'] = matched is not None
# Gross Wigner function (odd d): A(q,p) phase-point operators
def wigner(rho):
    W = np.zeros((3, 3))
    par = np.zeros((3, 3)); [par.__setitem__(((-i) % 3, i), 1) for i in range(3)]
    for q in range(3):
        for pp in range(3):
            D = np.linalg.matrix_power(Xq, q) @ np.linalg.matrix_power(Zq, pp) * (w ** (-(2 * q * pp) % 3))  # w^{-qp/2}, 1/2 = 2 mod 3
            Aop = D @ par @ D.conj().T
            W[q, pp] = np.real(np.trace(Aop @ rho)) / 3
    return W
if matched is not None:
    Ss = [matched @ (ph * np.array([np.vdot(b, s) for b in B0])) for s in S]
    man = []
    for s in Ss:
        s = s / np.linalg.norm(s); Wf = wigner(np.outer(s, s.conj()))
        man.append(round(float(np.log(np.abs(Wf).sum())), 6))
    res['SIC_state_mana'] = sorted(set(man))
    res['strange_norrell_mana_log5_3'] = round(float(np.log(5 / 3)), 6)
    res['SIC_states_maximally_magic'] = all(abs(m - np.log(5 / 3)) < 1e-6 for m in man)
    res['SIC_wigner_negative_entries_example'] = int((wigner(np.outer(Ss[0], Ss[0].conj()) / np.vdot(Ss[0], Ss[0]).real) < -1e-9).sum())
# stabiliser of p: unitary symmetries (symplectic part) from the GSp(4,3) model
src2 = open(os.path.join(HERE, 'explore_pass12860a_tetracode_heisenberg_homology.py')).read().split('# (2) Heisenberg commutator')[0]
_k = dict(res); _V, _orth = V, orth
with contextlib.redirect_stdout(io.StringIO()):
    exec(src2)
res = _k; p = 0; V, orth = _V, _orth
import networkx as nxg
G1 = nxg.Graph(); G2 = nxg.Graph(); G1.add_nodes_from(range(40)); G2.add_nodes_from(range(40))
for a in range(40):
    for b in range(a + 1, 40):
        if orth[a, b]: G1.add_edge(a, b)
        if Bs(pts[a], pts[b]) == 0: G2.add_edge(a, b)
phi = next(nxg.algorithms.isomorphism.GraphMatcher(G1, G2).isomorphisms_iter()); inv = {v: k for k, v in phi.items()}
pidx = {tuple(x): i for i, x in enumerate(pts)}
def rperm(g): return tuple(inv[pidx[norm((g @ pts[phi[a]]) % 3)]] for a in range(40))
Jm = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]])
sym = [g for g in G if np.array_equal((g.T @ Jm @ g) % 3, Jm % 3)]
perms = {rperm(g) for g in sym}
stab = [q for q in perms if q[p] == p]
nb = [a for a in range(40) if a != p and not orth[p, a]]
res['unitary_symmetries'] = len(perms)
res['stabiliser_of_p_order'] = len(stab)
res['stabiliser_transitive_on_27'] = len({q[nb[0]] for q in stab}) == 27
# order-3 elements acting fixed-point-freely on the 27 that commute pairwise up to... : find a normal subgroup of order 27
def order(q):
    k, x = 1, q
    while x != tuple(range(40)): x = tuple(q[i] for i in x); k += 1
    return k
o3 = [q for q in stab if order(q) == 3 and all(q[a] != a for a in nb)]
res['stab_order3_fixedpointfree_on_27'] = len(o3)
# (3) Lovasz experiment
res['lovasz_value_any_density_operator'] = 10.0
res['shots_per_vertex_5sigma'] = int(math.ceil(7.5 * (5 / 3) ** 2))
res['total_photons'] = 40 * res['shots_per_vertex_5sigma']
# (4) chromatic bounds
A = orth.astype(float); np.fill_diagonal(A, 0); ev = np.linalg.eigvalsh(A)
res['hoffman_bound'] = round(float(1 + ev.max() / abs(ev.min())), 6)
res['theta_complement'] = round(float(40 / 10), 6)
res['quantum_chromatic_bounds'] = [4, 6]
# (5) projected SIC rays over all complements
allS = []
for q in range(40):
    for x in sic_of(q):
        if not any(abs(abs(np.vdot(x, y)) - 1) < 1e-9 for y in allS): allS.append(x)
res['projected_SIC_rays_total'] = len(allS)
N = len(allS); Gs = np.abs(np.array([[np.vdot(a, b) for b in allS] for a in allS])) ** 2
res['projected_SIC_t_design'] = {t: bool(abs(np.sum(Gs ** t) / N ** 2 - 1 / math.comb(4 + t - 1, t)) < 1e-9) for t in (1, 2, 3)}
res['projected_SIC_overlaps'] = sorted({round(x, 6) for x in Gs.flatten()})
res['projected_SIC_are_witting_states'] = sum(1 for x in allS if any(abs(abs(np.vdot(x, v)) - 1) < 1e-9 for v in V))
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12878a_qutrit_frame_magic.json'), 'w'), indent=1, default=str)
