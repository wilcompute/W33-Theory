r"""Pass 12874a.
(1) What extra resource lets an equivariant Pauli embedding exist mod 3?  Same setting as pass 12873a (triality module C^perp
    with det -> W + W*, W = wedge^2 F_3^3).  Relax (a) equivariance up to the sign character, T_g F = sgn(g) F S_g, and (b) the
    symplectic condition up to the multiplier -1 (anti-symplectic, omega(Fx, Fy) = -det(x, y)).  Note: F_3 has no non-trivial
    cube root of unity, so a C3 phase twist (the complex Z6 character of the parallel construction) is unavailable over F_3.
(2) Tian-Yau family selection rules at the Fermat point: deformation representatives x_i x_j x_k (4), y_i y_j y_k (4),
    x_i y_j (16) minus h (1) = 23; symmetry group (Z3)^4 of diagonal cube-root rescalings preserving both Fermat cubics and h
    (a_0 + b_0 = a_1 + b_1 = a_2 + b_3 = a_3 + b_2 = 0), plus the free Z3.  Characters of the 9 free-Z3-invariant
    deformations (the families of the quotient) and the fraction of family triples allowed by the (Z3)^4 selection rule.
(3) Robust joint test: per-sector Monte Carlo percentiles p_s of the observed c_u, c_d, 27 c_l; T = sum Phi^-1(p_s)^2 is
    chi^2_3 under the model; p-values for the all-generic and the structured model (up generic, down/leptons S3-doublet).
(4) Recorded: H_u and H_d are generation singlets, so under any S3 acting on generations they couple through the same
    representations; the up/down difference cannot be a representation-theory effect of the generation S3."""
import json, os, itertools
import numpy as np
from scipy.stats import norm, chi2
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
# (1)
pairs = [(0, 1), (0, 2), (1, 2)]
def wedge_action(M):
    W2 = np.zeros((3, 3), int)
    for c, (i, j) in enumerate(pairs):
        for r, (k, l) in enumerate(pairs):
            W2[r, c] = (M[k, i] * M[l, j] - M[l, i] * M[k, j]) % 3
    return W2
def inv3(M):
    for cand in itertools.product(range(3), repeat=9):
        X = np.array(cand).reshape(3, 3)
        if np.array_equal((X @ M) % 3, np.eye(3, dtype=int)): return X
Bp = np.array([[1, 0], [2, 1], [0, 2]])
def restrict(g):
    img_ = (g @ Bp) % 3; sol = []
    for col in img_.T:
        for a, b in itertools.product(range(3), repeat=2):
            if np.array_equal((a * Bp[:, 0] + b * Bp[:, 1]) % 3, col): sol.append([a, b]); break
    return np.array(sol).T
perms = [np.eye(3, dtype=int)[list(p)] for p in itertools.permutations(range(3))]
sgn = [int(round(np.linalg.det(P))) % 3 for P in perms]          # 1 or 2 (= -1)
Om = np.zeros((6, 6), int); Om[:3, 3:] = np.eye(3, dtype=int); Om[3:, :3] = -np.eye(3, dtype=int)
Jp = np.array([[0, 1], [-1, 0]])
acts = []
for g, s_ in zip(perms, sgn):
    Wg = wedge_action(g); Wi = inv3(Wg)
    T = np.zeros((6, 6), int); T[:3, :3] = Wg; T[3:, 3:] = Wi.T % 3
    acts.append((T, restrict(g), s_))
cnt = {'plain_equiv': 0, 'plain_symp': 0, 'plain_antisymp': 0, 'sign_equiv': 0, 'sign_symp': 0, 'sign_antisymp': 0}
for entries in itertools.product(range(3), repeat=12):
    F = np.array(entries).reshape(6, 2)
    pe = all(np.array_equal((T @ F) % 3, (F @ S) % 3) for T, S, _ in acts)
    se = all(np.array_equal((T @ F) % 3, (s_ * F @ S) % 3) for T, S, s_ in acts)
    G_ = (F.T @ Om @ F) % 3
    sy = np.array_equal(G_, Jp % 3); an = np.array_equal(G_, (-Jp) % 3)
    if pe: cnt['plain_equiv'] += 1; cnt['plain_symp'] += sy; cnt['plain_antisymp'] += an
    if se: cnt['sign_equiv'] += 1; cnt['sign_symp'] += sy; cnt['sign_antisymp'] += an
res['mod3_embedding_counts'] = {k: int(v) for k, v in cnt.items()}
res['cube_roots_of_unity_in_F3'] = [x for x in (1, 2) if (x ** 3) % 3 == 1]
# (2) Tian-Yau selection rules
ax = [0, 0, 1, 2]; ay = [0, 0, 2, 1]
defs = []
for c in itertools.combinations(range(4), 3): defs.append(('x', c))
for c in itertools.combinations(range(4), 3): defs.append(('y', c))
hm = [(0, 0), (1, 1), (2, 3), (3, 2)]
for i in range(4):
    for j in range(4): defs.append(('xy', (i, j)))
defs = [d for d in defs if not (d[0] == 'xy' and d[1] == (0, 0))]     # remove one h-monomial for the rescaling of h
res['TY_deformation_representatives'] = len(defs)
free = lambda d: (sum(ax[i] for i in d[1]) % 3 if d[0] == 'x' else sum(ay[i] for i in d[1]) % 3 if d[0] == 'y' else (ax[d[1][0]] + ay[d[1][1]]) % 3)
inv9 = [d for d in defs if free(d) == 0]
res['free_Z3_invariant_deformations'] = len(inv9)
# (Z3)^4 symmetry: a in Z3^4 on x; b_i fixed by h-invariance: b_0 = -a_0, b_1 = -a_1, b_3 = -a_2, b_2 = -a_3
def ychar(a):
    b = [0] * 4; b[0] = -a[0]; b[1] = -a[1]; b[3] = -a[2]; b[2] = -a[3]; return b
def char(d, a):
    b = ychar(a)
    if d[0] == 'x': return sum(a[i] for i in d[1]) % 3
    if d[0] == 'y': return sum(b[i] for i in d[1]) % 3
    return (a[d[1][0]] + b[d[1][1]]) % 3
A4 = list(itertools.product(range(3), repeat=4))
# the deformation of the superpotential is a deformation of the equations: the Yukawa triple must be invariant up to the
# character of the holomorphic 3-form; equations f, g, h are invariant up to characters a.a3 (sum 3a_i = 0), similarly g, and
# h invariant.  Use the plain rule: allowed iff total character 0 for all a.
vec = {d: tuple(char(d, a) for a in A4) for d in inv9}
trip_all = list(itertools.combinations_with_replacement(range(len(inv9)), 3))
allowed = [t for t in trip_all if all((vec[inv9[t[0]]][k] + vec[inv9[t[1]]][k] + vec[inv9[t[2]]][k]) % 3 == 0 for k in range(len(A4)))]
res['family_triples_total'] = len(trip_all); res['family_triples_allowed_at_Fermat_point'] = len(allowed)
res['allowed_examples'] = [[str(inv9[i]) for i in t] for t in allowed[:6]]
res['invariant_deformations'] = [str(d) for d in inv9]
# (3) robust joint test
rng = np.random.default_rng(128741)
cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
D1, D2 = np.diag([1, -1, 0]) / np.sqrt(2), np.diag([1, 1, -2]) / np.sqrt(6)
O = lambda a, b, c: np.array([[0, c, b], [c, 0, a], [b, a, 0]], float)
O1, O2 = O(1, -1, 0) / 2, O(1, 1, -2) / np.sqrt(12)
u = np.ones(3) / np.sqrt(3)
def cdist(kind, n=20000, eps=0.2):
    out = []
    for _ in range(n):
        A_ = sum(x * M for x, M in zip(cg(4) / np.sqrt(2), (D1, D2, O1, O2))) if kind == 'doublet' else cg(3, 3) / np.sqrt(2)
        Y = np.outer(u, u) + eps * A_ + eps ** 2 * cg(3, 3) / np.sqrt(2)
        s = np.linalg.svd(Y, compute_uv=False); out.append(s[2] * s[0] / s[1] ** 2)
    return np.log10(out)
G_ = cdist('generic'); Dd = cdist('doublet')
obs = {'c_u': 0.569, 'c_d': 2.771, '27c_l': 27 * 0.0806}
def ptest(spec):
    ps = {k: float(np.clip(np.mean(spec[k] < np.log10(v)), 1e-4, 1 - 1e-4)) for k, v in obs.items()}
    T = sum(norm.ppf(p) ** 2 for p in ps.values())
    return dict(percentiles={k: round(v, 3) for k, v in ps.items()}, T=round(float(T), 3), p_value=round(float(chi2.sf(T, 3)), 4))
res['robust_joint'] = {'all_generic': ptest({'c_u': G_, 'c_d': G_, '27c_l': G_}),
                       'up_generic_down_lepton_doublet_GJ': ptest({'c_u': G_, 'c_d': Dd, '27c_l': Dd}),
                       'all_doublet_GJ': ptest({'c_u': Dd, 'c_d': Dd, '27c_l': Dd})}
res['higgs_note'] = 'H_u, H_d are generation singlets: same S3 representations in both sectors; up/down difference must come from vev alignment, not generation-S3 representation theory'
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12874a_twisted_selection_robust.json'), 'w'), indent=1)
