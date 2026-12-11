r"""Pass 12875a -- three outside-the-box tests.
(I) Koide from the democratic Hankel point.  At eps = 1 the Delta(27) texture Y_gh = v_{-(g+h)} c(g,h) is exactly Hankel, Y_gh =
    f(g+h) with f(s) = v_{-s}; its singular values are |f_hat(k)| = |sum_s f(s) w^{ks}| (DFT magnitudes).  If the Yukawa gives
    sqrt(m) (masses quadratic in the Hankel eigenvalues, e.g. an effective operator with two Higgs insertions or a seesaw-type
    square), then sqrt(m_k) = |f_hat(k)| and Koide Q = 2/3 <=> |f_0|^2 = |f_1|^2 + |f_2|^2 for f = (a, b, b*) ... in general
    Q = (sum |f_hat|^2) / (sum |f_hat|)^2 = 3|f|^2/(sum|f_hat|)^2.  Test: from the measured sqrt(m) of each sector reconstruct f
    (DFT inverse, real-positive branch), measure the trivial-vs-doublet norm split r = |f_0|^2/(|f_1|^2+|f_2|^2) and the
    Brannen phase delta = arg f_1.  Koide <=> r = 1 (equipartition).
(II) E8 from Witting: the 40 rays times the 6 sixth roots of unity, scaled to norm sqrt2 and realified in R^8, are the 240 E8
    roots.  Real inner products from the Bargmann phases; the triangle law in E8 language: for three pairwise non-orthogonal
    states, count E8 sign patterns (Re<a,b> in +-1/2 multiples) whose product reproduces the chirality.
(III) Quantum colouring: orthogonality graph of the 40 Witting rays = collinearity graph of W(3,3), SRG(40,12,2,4).  Clique number
    4 (bases), orthogonal rank 4, rank-1 quantum chromatic number 4 (KS set containing a basis, arXiv:1106.0712); classical
    chromatic number?  Maximum coclique (partial ovoid) size and chromatic number by exact search."""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
w = np.exp(2j * np.pi / 3)
# (I) Koide
masses = {'lepton': (0.51099895e-3, 0.1056583755, 1.77686), 'up_MZ': (1.27e-3, 0.619, 171.7), 'down_MZ': (2.90e-3, 0.055, 2.89)}
def koide(m): return sum(m) / sum(np.sqrt(m)) ** 2
out = {}
for name, m in masses.items():
    sq = np.sqrt(np.array(m))
    best = None
    # assign sqrt-masses to Fourier modes k = 0,1,2 in all orders and signs (Hankel singular values = |f_hat|, sign/phase free)
    for perm in itertools.permutations(range(3)):
        for sg in itertools.product((1, -1), repeat=3):
            fh = np.array([sg[i] * sq[perm[i]] for i in range(3)], complex)
            f = np.array([sum(fh[k] * w ** (-k * s) for k in range(3)) / 3 for s in range(3)])
            # real Koide form requires f_hat real: f = (a, b, b*) in the Fourier dual sense; use the DFT of fh itself
            g = np.fft.fft(fh) / 3                      # components of sqrt(m) along the Z3 characters
            r = abs(g[0]) ** 2 / (abs(g[1]) ** 2 + abs(g[2]) ** 2)
            if best is None or abs(np.log(r)) < abs(np.log(best[0])): best = (r, np.angle(g[1]), perm, sg)
    # Brannen parametrisation: sqrt(m_k) = mu (1 + sqrt2 eta cos(delta + 2 pi k/3)); r = 1/(eta^2) * ... with eta^2 = 1/(2r)
    out[name] = dict(Koide_Q=round(koide(m), 6), equipartition_ratio_r=round(float(best[0]), 6), eta2=round(float(1 / (2 * best[0])), 6))
# Brannen delta for leptons from the standard fit: sqrt(m_k) = mu(1 + sqrt2 cos(delta + 2 pi k /3))
ml = np.sqrt(np.array(masses['lepton']))
mu = ml.sum() / 3
cands = []
for delta in np.linspace(0, 2 * np.pi, 200001):
    pred = mu * (1 + np.sqrt(2) * np.cos(delta + 2 * np.pi * np.arange(3) / 3))
    cands.append((np.sum((np.sort(pred) - np.sort(ml)) ** 2), delta))
d = min(cands)[1]
res['koide'] = out
res['lepton_brannen_delta_mod_2pi_over_3'] = round(float(d % (2 * np.pi / 3)), 6)
res['two_ninths'] = round(2 / 9, 6)
res['identity'] = 'Q = 2/3 <=> |trivial component|^2 = |doublet component|^2 of sqrt(m) under Z3 (r = 1)'
# check the identity algebraically on random vectors
rng = np.random.default_rng(128751)
ok = True
for _ in range(1000):
    x = rng.uniform(0.01, 3, size=3); g = np.fft.fft(x) / 3
    Q = (x ** 2).sum() / x.sum() ** 2; r = abs(g[0]) ** 2 / (abs(g[1]) ** 2 + abs(g[2]) ** 2)
    ok &= abs(Q - (1 + 1 / r) / 3) < 1e-9
res['identity_Q = (1 + 1/r)/3 verified'] = bool(ok)
# (II) E8
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
_s = dict(res)
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = _s
Vr = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
# Eisenstein gauge: choose a phase per ray so that every non-zero overlap has phase in 30 + 60k degrees
Gm0 = np.array([[np.vdot(Vr[a], Vr[b]) for b in range(40)] for a in range(40)])
nz = np.abs(Gm0) > 1e-9
phase = {0: 0.0}; queue = [0]
while queue:
    a = queue.pop(0)
    for b in range(40):
        if b in phase or not nz[a, b]: continue
        ang = np.angle(Gm0[a, b]) - phase[a]               # <a e^{i pa} | b e^{i pb}> = e^{i(pb - pa)} <a|b>
        phase[b] = (np.pi / 2 - (np.angle(Gm0[a, b]))) + phase[a]
        queue.append(b)
Vr = [np.exp(1j * phase[k]) * Vr[k] for k in range(40)]
Gg = np.array([[np.vdot(Vr[a], Vr[b]) for b in range(40)] for a in range(40)])
angs = {int(round(np.degrees(np.angle(Gg[a, b])))) % 360 for a in range(40) for b in range(40) if a != b and abs(Gg[a, b]) > 1e-9}
res['eisenstein_gauge_overlap_phases'] = sorted(angs)
z6 = [np.exp(1j * np.pi * k / 3) for k in range(6)]
vecs = [np.sqrt(2) * z * v for v in Vr for z in z6]
scale = np.sqrt(3 / 2)   # E8 normalisation: Re-inner products of the lifts in units making the generated lattice unimodular

R8 = np.array([np.concatenate([x.real, x.imag]) for x in vecs])
G = R8 @ R8.T
vals = sorted(set(np.round(G.flatten(), 6)))
res['E8_real_gram_values'] = [float(v) for v in vals]
res['E8_240_distinct'] = len({tuple(np.round(r, 6)) for r in R8}) == 240
res['E8_norms_2'] = bool(np.allclose(np.diag(G), 2))
# root-system certificate: integral Gram, norm 2, closed under all reflections, rank 8 -> simply laced, 240 roots -> E8
Rset = {tuple(np.round(r, 6)) for r in R8}
closed = all(tuple(np.round(b_ - (a_ @ b_) * a_ / 1.0, 6)) in Rset for a_ in R8[::7] for b_ in R8)
res['E8_reflection_closed_sampled'] = bool(closed)
res['E8_rank'] = int(np.linalg.matrix_rank(R8, tol=1e-8))
res['E8_identified'] = bool(closed and res['E8_rank'] == 8 and len(Rset) == 240 and set(np.round(G.flatten(), 6)) <= {-2.0, -1.0, 0.0, 1.0, 2.0})
# triangle law in E8 language: for pairwise non-orthogonal rays a,b,c the six-phase lifts give hexagons; the sum of the
# three Hermitian phases is the Bargmann phase; Re<a,b> in {+-1/2} (norm-1 scaling) <-> E8 angles 60/120 deg.
Gm = np.array([[np.vdot(Vr[a], Vr[b]) for b in range(40)] for a in range(40)])
orth = np.abs(Gm) < 1e-9
# each non-orthogonal pair (a,b): among the 6x6 lifts, how many E8 root pairs at 60 degrees (inner product 1)?
cnt60 = []
for a, b in itertools.combinations(range(40), 2):
    if orth[a, b]: continue
    k = sum(1 for i in range(6) for j in range(6) if abs(np.real(np.vdot(np.sqrt(2) * z6[i] * Vr[a], np.sqrt(2) * z6[j] * Vr[b])) - 1) < 1e-9)
    cnt60.append(k)
res['E8_60deg_lift_pairs_per_nonorth_ray_pair'] = sorted(set(cnt60))
res['E8_orthogonal_ray_pairs_give_orthogonal_hexagons'] = all(abs(np.real(np.vdot(z6[i] * Vr[a], z6[j] * Vr[b]))) < 1e-9 for a, b in itertools.combinations(range(40), 2) if orth[a, b] for i in range(6) for j in range(6))
# (III) colouring
adj = orth.copy(); np.fill_diagonal(adj, False)
n = 40
nb = [set(np.nonzero(adj[i])[0]) for i in range(n)]
def max_coclique():
    best = []
    def rec(cands, cur):
        nonlocal best
        if len(cur) + len(cands) <= len(best): return
        if not cands:
            if len(cur) > len(best): best = list(cur)
            return
        v = cands[0]
        rec([u for u in cands[1:] if u not in nb[v]], cur + [v])
        rec(cands[1:], cur)
    rec(list(range(n)), [])
    return best
mc = max_coclique()
res['max_coclique_partial_ovoid'] = len(mc)
res['chromatic_lower_bound'] = int(np.ceil(n / len(mc)))
def colorable(k):
    order = sorted(range(n), key=lambda v: -len(nb[v]))
    col = {}
    def rec(i):
        if i == n: return True
        v = order[i]
        used = {col[u] for u in nb[v] if u in col}
        for c in range(k):
            if c in used: continue
            if c > max(col.values(), default=-1) + 1: break        # symmetry breaking
            col[v] = c
            if rec(i + 1): return True
            del col[v]
        return False
    return rec(0)
chi = None
for k in range(res['chromatic_lower_bound'], 12):
    if colorable(k): chi = k; break
res['chromatic_number'] = chi
res['clique_number'] = 4; res['orthogonal_rank'] = 4; res['rank1_quantum_chromatic_number'] = 'not certified for complex rays (theorem 1106.0712 is stated for real KS sets)'
res['quantum_coloring_gap'] = None if chi is None else chi - 4
# explicit rank-1 quantum 4-colouring of the form psi_{v,c} = M^c v needs an orthonormal basis unbiased to all 40 rays
from scipy.optimize import minimize
from scipy.linalg import expm
def unb_cost(x):
    H = x[:16].reshape(4, 4) + 1j * x[16:].reshape(4, 4); H = (H + H.conj().T) / 2
    U = expm(1j * H)
    P = np.abs(U.conj().T @ np.array(Vr).T) ** 2
    return float(np.sum((P - 0.25) ** 2))
best = min((minimize(unb_cost, rng.normal(size=32), method='BFGS') for _ in range(20)), key=lambda r: r.fun)
res['basis_unbiased_to_all_40_rays_residual'] = float(f'{best.fun:.3e}')
res['Mc_construction_exists'] = best.fun < 1e-8
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12875a_koide_e8_coloring.json'), 'w'), indent=1)
