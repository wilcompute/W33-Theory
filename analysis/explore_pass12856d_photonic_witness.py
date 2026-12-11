r"""Pass 12856d -- a photonic proposal for the real-dimension witness: a single photon in 4 path modes (a ququart) prepared
in Witting states and measured in the 10 bases of a W(3,3) spread (pass 12855e), i.e. one 4-mode interferometer per context.
(i) circuit cost: each basis unitary U_b (columns = the 4 basis rays) decomposed into 2-mode Givens rotations (Reck/Clements
    style); count rotations with nontrivial mixing (|sin| > 1e-9) per basis.
(ii) systematic robustness: miscalibrated interferometers U -> exp(i eps H) U with random Hermitian H (|H| ~ 1).  Static
    miscalibration (one fixed interferometer per basis): ANY such experiment is still complex QT in d = 4, so sigma_17 = 0 exactly (built-in check of
    the ququart assumption) while sigma_16 > 0; drifting calibration (fresh error per context) breaks the
    bound and makes sigma_17 a drift monitor; is the real-dimension witness (real QT with d <= 5 forces rank <= 15).
(iii) loss: path-independent loss rescales the transition matrix (normalise per context) -- the test assumes fair sampling,
    a semi-device-independent (dimension-bounded) test, unlike the network test of Renou et al. (Nature 600, 625 (2021)),
    which excludes real QT of any dimension but needs two independent entangled sources and a Bell-state measurement."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
exec(src)
rng = np.random.default_rng(128564)
Bl = [sorted(b) for b in bases]
spread = None
for combo in itertools.combinations(range(40), 10):
    if len({r for i in combo for r in Bl[i]}) == 40: spread = combo; break
SB = [Bl[i] for i in spread]
def unitary_of(b): return np.array([rays[r] / np.linalg.norm(rays[r]) for r in b]).T
res = {'spread_bases': SB}
# (i) Givens decomposition: null out lower triangle with rotations acting on adjacent modes (Reck), count nontrivial ones
def givens_count(U):
    U = U.copy(); n = U.shape[0]; cnt = 0
    for col in range(n - 1):
        for row in range(n - 1, col, -1):
            a, b = U[row - 1, col], U[row, col]
            if abs(b) < 1e-12: continue
            r = np.hypot(abs(a), abs(b)); c, s = a / r, b / r
            G = np.eye(n, dtype=complex); G[row - 1, row - 1] = np.conj(c); G[row - 1, row] = np.conj(s)
            G[row, row - 1] = -s; G[row, row] = c
            U = G @ U
            if abs(a) > 1e-12: cnt += 1          # genuine beam splitter (not a swap)
            else: cnt += 0
    assert np.allclose(np.abs(np.diag(U)), 1)
    return cnt
Us = [unitary_of(b) for b in SB]
res['unitarity_ok'] = all(np.allclose(U.conj().T @ U, np.eye(4)) for U in Us)
res['beam_splitters_per_basis'] = [givens_count(U) for U in Us]
res['max_beam_splitters_general_4mode'] = 6
res['nonzero_entries_per_basis'] = [int((np.abs(U) > 1e-9).sum()) for U in Us]
# (ii) systematic errors
effects = [r for b in SB for r in b]
states = list(range(40))
def rand_u(eps):
    H = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); H = (H + H.conj().T) / 2
    w_, V_ = np.linalg.eigh(H); return V_ @ np.diag(np.exp(1j * eps * w_)) @ V_.conj().T
def T_static(eps):
    Ub = [rand_u(eps) @ unitary_of(b) for b in SB]           # one fixed (miscalibrated) interferometer per basis
    T = np.zeros((40, 40))
    for si in states:
        psi = rand_u(eps) @ (rays[si] / np.linalg.norm(rays[si]))
        for bi, U in enumerate(Ub): T[si, 4 * bi:4 * bi + 4] = np.abs(U.conj().T @ psi) ** 2
    return T
def T_matrix(eps):
    T = np.zeros((40, 40))
    for si in states:
        psi = rays[si] / np.linalg.norm(rays[si])
        if eps:
            H = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); H = (H + H.conj().T) / 2
            w_, V_ = np.linalg.eigh(H); psi = V_ @ np.diag(np.exp(1j * eps * w_)) @ V_.conj().T @ psi
        for bi, b in enumerate(SB):
            U = unitary_of(b)
            if eps:
                H = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); H = (H + H.conj().T) / 2
                w_, V_ = np.linalg.eigh(H); U = V_ @ np.diag(np.exp(1j * eps * w_)) @ V_.conj().T @ U
            p = np.abs(U.conj().T @ psi) ** 2
            T[si, 4 * bi:4 * bi + 4] = p
    return T
rows = []
for eps in (0.0, 0.01, 0.03, 0.1, 0.2):
    s = np.linalg.svd(T_matrix(eps), compute_uv=False)
    ne = 1600
    rows.append(dict(eps=eps, sigma_16=round(float(s[15]), 4), sigma_17=float(f"{s[16]:.2e}"),
                     shots_per_context_5sigma=int(np.ceil((5 * np.sqrt(ne) / (2 * s[15])) ** 2))))
res['systematics_drifting_per_context'] = rows
rows = []
for eps in (0.01, 0.03, 0.1, 0.2):
    s_ = np.linalg.svd(T_static(eps), compute_uv=False)
    rows.append(dict(eps=eps, sigma_16=round(float(s_[15]), 4), sigma_17=float(f"{s_[16]:.2e}")))
res['systematics_static_miscalibration'] = rows
# (iii) shot-noise simulation at eps = 0.03: estimated sigma_16 vs real-QT bound (sigma_16 = 0 for any real d<=5 model)
Tt = T_static(0.03); sim = []
for N in (300, 1000, 3000):
    s16, s17 = [], []
    for _ in range(20):
        That = np.zeros_like(Tt)
        for si in range(40):
            for bi in range(10):
                p = Tt[si, 4 * bi:4 * bi + 4]; p = p / p.sum()
                That[si, 4 * bi:4 * bi + 4] = rng.multinomial(N, p) / N
        s = np.linalg.svd(That, compute_uv=False); s16.append(s[15]); s17.append(s[16])
    sim.append(dict(shots_per_context=N, sigma16_mean=round(float(np.mean(s16)), 4), sigma17_mean=round(float(np.mean(s17)), 4),
                    sigma17_max=round(float(np.max(s17)), 4), gap_ratio=round(float(np.mean(s16) / np.max(s17)), 2)))
res['shot_noise_simulation_static_eps0.03'] = sim
res['total_photons_at_1000_per_context'] = 400 * 1000
res['logic'] = ('complex QT d=4: rank<=16 (sigma_17 ~ 0, tests the ququart model); real QT d<=5: rank<=15 (sigma_16 = 0). '
                'Witness: sigma_16 well above the noise floor set by sigma_17.  Assumptions: dimension bound on the '
                'interferometer modes and fair sampling.')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12856d_photonic_witness.json'), 'w'), indent=1)
