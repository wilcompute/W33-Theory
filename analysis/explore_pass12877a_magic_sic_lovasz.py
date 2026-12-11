r"""Pass 12877a -- three new ideas.
(I) Magic: read C^4 = C^2 x C^2 (computational basis); second stabiliser Renyi entropy M2 = -log(sum_P <P>^4 / 4) over the 16
    two-qubit Paulis for each Witting state; compare with the two-qubit maximum log(16/7) (Liu-Low-Yin, arXiv:2502.17550); and
    concurrence of each state.
(II) Hesse SIC: fix a state p; project its 27 non-orthogonal partners onto p^perp = C^3; count distinct rays; pairwise squared
    overlaps; is it the 9-state Hesse SIC (overlaps 1/4) taken three times, or 27 states with other overlaps?  (Stacey,
    arXiv:1911.05809: Hessian polyhedron <-> Hesse SIC <-> 27 lines.)
(III) Contextuality at the Lovasz bound: orthogonality graph G of the 40 states; classical (non-contextual) bound = independence
    number alpha(G) = 7 (pass 12875a); Lovasz theta(G) = -n lambda_min / (k - lambda_min) for the vertex-transitive SRG;
    quantum value sum_v |<v|psi>|^2 for random psi (= N/d by the 2-design property, state-independent)."""
import json, os, io, contextlib, itertools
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
# (I)
I2 = np.eye(2); X = np.array([[0, 1], [1, 0]]); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1, -1])
P16 = [np.kron(a, b) for a in (I2, X, Y, Z) for b in (I2, X, Y, Z)]
def M2(psi): return float(-np.log(sum(abs(np.vdot(psi, P @ psi)) ** 4 for P in P16) / 4))
def conc(psi):
    yy = np.kron(Y, Y); return float(abs(np.vdot(psi, yy @ psi.conj())))
m2 = [round(M2(v), 6) for v in V]
res['M2_values'] = sorted(set(m2))
res['M2_counts'] = {str(k): m2.count(k) for k in sorted(set(m2))}
res['two_qubit_max_log16_7'] = round(float(np.log(16 / 7)), 6)
res['states_at_max_magic'] = sum(1 for x in m2 if abs(x - np.log(16 / 7)) < 1e-6)
cc = [round(conc(v), 6) for v in V]
res['concurrence_counts'] = {str(k): cc.count(k) for k in sorted(set(cc))}
# (II) Hesse SIC
p = 0
nb = [a for a in range(40) if a != p and not orth[p, a]]
Pp = np.eye(4) - np.outer(V[p], V[p].conj())
proj = [Pp @ V[a] for a in nb]
proj = [x / np.linalg.norm(x) for x in proj]
raysP = []
for x in proj:
    if not any(abs(abs(np.vdot(x, y)) - 1) < 1e-9 for y in raysP): raysP.append(x)
res['projected_distinct_rays'] = len(raysP)
ov = sorted({round(abs(np.vdot(a, b)) ** 2, 6) for a, b in itertools.combinations(raysP, 2)})
res['projected_pairwise_sq_overlaps'] = ov
res['is_qutrit_SIC'] = len(raysP) == 9 and ov == [0.25]
# multiplicity: how many of the 27 neighbours project onto each ray
mult = [sum(1 for x in proj if abs(abs(np.vdot(x, r)) - 1) < 1e-9) for r in raysP]
res['neighbours_per_projected_ray'] = sorted(set(mult))
# the three partners over each SIC ray: line relations (meet <=> orthogonal or |arg Delta(p,a,b)| = 90 deg; pass 12876a)
groups = [[nb[i] for i, x in enumerate(proj) if abs(abs(np.vdot(x, r)) - 1) < 1e-9] for r in raysP]
def meets(a, b):
    if orth[a, b]: return True
    D = G[p, a] * G[a, b] * G[b, p]
    return abs(abs(np.degrees(np.angle(D))) - 90) < 1
rel = [[meets(a, b) for a, b in itertools.combinations(gr, 2)] for gr in groups]
res['partners_over_each_SIC_ray_pairwise_meet'] = sorted({tuple(r) for r in rel})
res['SIC_fibres_are_tritangent_planes'] = all(all(r) for r in rel)
res['SIC_fibres_pairwise_orthogonal'] = all(orth[a, b] for gr in groups for a, b in itertools.combinations(gr, 2))
# (III) Lovasz
A = orth.astype(float); np.fill_diagonal(A, 0)
ev = np.linalg.eigvalsh(A); k = ev.max(); lmin = ev.min()
res['theta_lovasz'] = round(float(-40 * lmin / (k - lmin)), 6)
res['alpha_classical'] = 7
rng = np.random.default_rng(128771)
vals = []
for _ in range(200):
    psi = rng.normal(size=4) + 1j * rng.normal(size=4); psi /= np.linalg.norm(psi)
    vals.append(sum(abs(np.vdot(v, psi)) ** 2 for v in V))
res['quantum_value_range'] = [round(float(min(vals)), 9), round(float(max(vals)), 9)]
res['state_independent_violation_at_lovasz_bound'] = abs(min(vals) - res['theta_lovasz']) < 1e-9 and abs(max(vals) - res['theta_lovasz']) < 1e-9
print(json.dumps(res, indent=1, default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o)))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12877a_magic_sic_lovasz.json"), "w"), indent=1, default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o))
