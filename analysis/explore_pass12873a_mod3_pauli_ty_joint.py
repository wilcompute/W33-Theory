r"""Pass 12873a.
(1) Mod-3 Pauli embedding, the direct analogue of the parallel mod-2 search: source P = C^perp (sum-zero plane of F_3^3, the
    triality module) with symplectic form det; target W + W*, W = wedge^2 F_3^3, standard symplectic pairing; group acts on the
    target by (wedge^2 g, (wedge^2 g)^{-T}).  Count linear equivariant maps f: P -> W + W* (3^12 candidates) and those with
    omega(f x, f y) = det(x, y) (symplectic, i.e. Pauli commutation preserved).  For the split S3 and for its C3.
(2) Tian-Yau cover: complex-structure deformations of (sum x^3, sum y^3, x0y0 + 2x1y1 + 3x2y3 + 4x3y2) counted as polynomial
    deformations (20 + 20 + 16) minus GL4 x GL4 action and equation rescalings, with the Z3 generator
    x -> diag(1,1,w,w^2) x, y -> diag(1,1,w^2,w) y (exponents a = (0,0,1,2), paired via perm (0,1,3,2)); character
    multiplicities, to compare with h21 characters [9,7,7] (parallel commit 1a8949053).
(4) Any S3 acting on three generations by permutations gives the same decomposition (triv + doublet), so re-labelling the
    generations by the parallel family-partition triality cannot change the c statistics (recorded).
(5) Joint fit of all nine charged-fermion masses: per sector the pair (log m2/m3, log c); models (a) all-generic corrections,
    (b) up generic, down and leptons S3-doublet with a Georgi-Jarlskog factor 3 on the lepton first-order term; one common eps
    scanned; Gaussian-KDE likelihood of the observed points; best log-likelihood per model."""
import json, os, itertools
import numpy as np
from scipy.stats import gaussian_kde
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
cyc = [P for P in perms if round(np.linalg.det(P)) == 1]
Om = np.zeros((6, 6), int); Om[:3, 3:] = np.eye(3, dtype=int); Om[3:, :3] = -np.eye(3, dtype=int)
Jp = np.array([[0, 1], [-1, 0]])
def count(group):
    acts = []
    for g in group:
        Wg = wedge_action(g); Wi = inv3(Wg)
        T = np.zeros((6, 6), int); T[:3, :3] = Wg; T[3:, 3:] = Wi.T % 3
        acts.append((T, restrict(g)))
    eq, sym = 0, 0
    for entries in itertools.product(range(3), repeat=12):
        F = np.array(entries).reshape(6, 2)
        if all(np.array_equal((T @ F) % 3, (F @ S) % 3) for T, S in acts):
            eq += 1
            if np.array_equal((F.T @ Om @ F) % 3, Jp % 3): sym += 1
    return eq, sym
res['source_det_sign_under_transposition'] = int(round(np.linalg.det(restrict(perms[1])))) % 3
for name, grp in (('S3', perms), ('C3', cyc)):
    e, s_ = count(grp)
    res[f'{name}_equivariant_maps'] = e; res[f'{name}_symplectic_equivariant_maps'] = s_
# (2) Tian-Yau deformations
w_ = lambda k: k % 3
ax = [0, 0, 1, 2]; ay = [0, 0, 2, 1]                     # y exponents chosen so that x0y0, x1y1, x2y3, x3y2 are invariant
def char_x(m): return sum(ax[i] for i in m) % 3
def char_y(m): return sum(ay[i] for i in m) % 3
cub = list(itertools.combinations_with_replacement(range(4), 3))
mult = np.zeros(3, int)
for m in cub: mult[char_x(m)] += 1                       # deformations of f
for m in cub: mult[char_y(m)] += 1                       # deformations of g
for i in range(4):
    for j in range(4): mult[(ax[i] + ay[j]) % 3] += 1    # deformations of h
gl = np.zeros(3, int)
for i in range(4):
    for j in range(4): gl[(ax[i] - ax[j]) % 3] += 1; gl[(ay[i] - ay[j]) % 3] += 1
eqscale = np.array([3, 0, 0])                            # rescalings of f, g, h (invariant)
overlap = np.array([2, 0, 0])                            # the two overall scalars of GL4 x GL4 act trivially (shared with rescalings)
h21 = mult - gl - eqscale + overlap
res['TY_deformation_characters'] = dict(polynomial=mult.tolist(), GL4xGL4=gl.tolist(), h21_cover_by_character=h21.tolist(), total=int(h21.sum()))
res['TY_matches_parallel_h21_[9,7,7]'] = sorted(h21.tolist()) == [7, 7, 9] and int(h21.sum()) == 23
res['TY_invariant_h21_equals_quotient_h21_9'] = int(h21[0]) == 9
# (4)
res['relabelling_generations_by_parallel_S3'] = 'same permutation representation (triv + doublet) -> identical c statistics'
# (5) joint fit
rng = np.random.default_rng(128731)
cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
D1, D2 = np.diag([1, -1, 0]) / np.sqrt(2), np.diag([1, 1, -2]) / np.sqrt(6)
O = lambda a, b, c: np.array([[0, c, b], [c, 0, a], [b, a, 0]], float)
O1, O2 = O(1, -1, 0) / 2, O(1, 1, -2) / np.sqrt(12)
u = np.ones(3) / np.sqrt(3)
doublet = lambda: sum(x * M for x, M in zip(cg(4) / np.sqrt(2), (D1, D2, O1, O2)))
generic = lambda: cg(3, 3) / np.sqrt(2)
def feats(Y):
    s = np.linalg.svd(Y, compute_uv=False); return np.log10(s[1] / s[0]), np.log10(s[2] * s[0] / s[1] ** 2)
obs = {'up': (np.log10(0.619 / 171.7), np.log10(0.569)), 'down': (np.log10(0.055 / 2.89), np.log10(2.771)),
       'lepton': (np.log10(0.1027 / 1.746), np.log10(0.0806))}
def sector_kde(kind, eps, k=1.0, n=3000):
    pts = []
    for _ in range(n):
        A_ = doublet() if kind == 'doublet' else generic()
        pts.append(feats(np.outer(u, u) + k * eps * A_ + eps ** 2 * generic()))
    return gaussian_kde(np.array(pts).T)
models = {'all_generic': {'up': ('generic', 1), 'down': ('generic', 1), 'lepton': ('generic', 1)},
          'up_generic_down_lepton_doublet_GJ': {'up': ('generic', 1), 'down': ('doublet', 1), 'lepton': ('doublet', 3)}}
fit = {}
for mname, spec in models.items():
    best = None
    for eps in (0.01, 0.02, 0.04, 0.07, 0.1, 0.15, 0.2):
        ll = 0.0; per = {}
        for sec, (kind, k) in spec.items():
            kd = sector_kde(kind, eps, k)
            v = float(np.log(max(kd(np.array(obs[sec]))[0], 1e-300))); per[sec] = round(v, 2); ll += v
        if best is None or ll > best[0]: best = (ll, eps, per)
    fit[mname] = dict(best_logL=round(best[0], 2), eps=best[1], per_sector=best[2])
res['joint_fit_common_eps'] = fit
res['common_eps_excluded'] = all(f['best_logL'] < -100 for f in fit.values())
# per-sector eps (the m2/m3 spread is then absorbed; the comparison tests the structure)
grid = (0.003, 0.006, 0.01, 0.02, 0.04, 0.07, 0.1, 0.15, 0.2, 0.3)
fit2 = {}
for mname, spec in models.items():
    tot, per = 0.0, {}
    for sec, (kind, k) in spec.items():
        bestv, beste = -1e9, None
        for eps in grid:
            v = float(np.log(max(sector_kde(kind, eps, k)(np.array(obs[sec]))[0], 1e-300)))
            if v > bestv: bestv, beste = v, eps
        per[sec] = dict(logL=round(bestv, 2), eps=beste); tot += bestv
    fit2[mname] = dict(logL=round(tot, 2), per_sector=per)
res['joint_fit_sector_eps'] = fit2
res['delta_logL_structured_minus_generic'] = round(fit2['up_generic_down_lepton_doublet_GJ']['logL'] - fit2['all_generic']['logL'], 2)
res['kde_tail_noise_same_up_model'] = round(abs(fit2['up_generic_down_lepton_doublet_GJ']['per_sector']['up']['logL'] - fit2['all_generic']['per_sector']['up']['logL']), 2)
res['joint_likelihood_reliable'] = res['kde_tail_noise_same_up_model'] < 2.0
res['note'] = 'identical up-sector models differ by the kde tail noise; the joint KDE likelihood is not a reliable discriminator -- use the per-sector percentile tests'
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12873a_mod3_pauli_ty_joint.json'), 'w'), indent=1)
