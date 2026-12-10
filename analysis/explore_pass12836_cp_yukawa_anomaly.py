r"""Pass 12836 -- (1) Delta(54)-type residual symmetries with generalised CP vs NuFIT 6.0;
(2) Delta(54) Yukawa texture of the explicit model's three fixed-point families; (3) scheme-independent anomaly data.
(1) Charged leptons diagonal in the clock basis (Z3 < Delta(27), rows j = 0,1,2).  The Z2 = P (j -> -j) residual fixes the
    column (0,1/2,1/2) -> theta13 = 0 (excluded).  Generalised CP X = P: neutrino mass matrix with P m* P = m (mu-tau
    reflection).  Sample random such m, Takagi-diagonalise, extract angles and delta; compare with NuFIT 6.0.
(2) Delta(54)-invariant cubic: Y_iii = a, Y_ijk = b for {i,j,k} = {0,1,2}.  Mass matrix M(h) = a diag(h) + b E(h),
    E_ij = h_k (k != i,j), i != j.  Spectrum for aligned and generic family-vevs h.
(3) Trace-anomaly coefficients (log-running Weyl^2 and Euler couplings, regulator independent) of the explicit model's
    light spectrum: chiral multiplet (a,c) = (1/48,1/24), vector multiplet (3/16,1/8).
"""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rng = np.random.default_rng(5)
P = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=complex)
def takagi(m):
    H = m.conj().T @ m
    ev, U = np.linalg.eigh(H)
    D = U.T @ m @ U
    ph = np.exp(-0.5j * np.angle(np.diag(D)))
    return U @ np.diag(ph)
def angles(U):
    s13 = abs(U[0, 2]); c13 = np.sqrt(1 - s13 ** 2)
    s12 = abs(U[0, 1]) / c13; s23 = abs(U[1, 2]) / c13
    c12, c23 = np.sqrt(1 - s12 ** 2), np.sqrt(1 - s23 ** 2)
    J = np.imag(U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0]))
    sd = J / (c12 * s12 * c23 * s23 * c13 ** 2 * s13) if s13 > 1e-9 else 0.0
    return s12 ** 2, s13 ** 2, s23 ** 2, float(np.clip(sd, -1, 1))
rows = []
for _ in range(4000):
    A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); A = A + A.T
    m = 0.5 * (A + P @ A.conj() @ P)                 # impose P m* P = m
    U = takagi(m)
    # all row orderings with e = clock row 0 kept? allow e to be any row; mu-tau reflection acts on rows 1,2
    for perm in itertools.permutations(range(3)):
        Up = U[:, list(perm)]
        rows.append(angles(Up))
arr = np.array(rows)
res = {}
res["mu_tau_reflection"] = dict(s23sq_values=[float(arr[:, 2].min()), float(arr[:, 2].max())],
                                abs_sin_delta_when_s13_gt_0_01=[float(np.abs(arr[arr[:, 1] > 0.01, 3]).min()), float(np.abs(arr[arr[:, 1] > 0.01, 3]).max())])
def chi2_mutau(d):
    s23, e23, dlt, edl = d
    return ((0.5 - s23) / e23) ** 2 + min(((270 - dlt) / edl) ** 2, ((90 - dlt) / edl) ** 2)
res["mu_tau_vs_data"] = {"NuFIT6_noSK": dict(s23_pull=(0.5 - 0.561) / 0.0135, delta_pull_270=(270 - 177) / 19.5),
                        "NuFIT6_SK": dict(s23_pull=(0.5 - 0.470) / 0.017, delta_pull_270=(270 - 212) / 26)}
# (2) Yukawa texture
def M(h, a, b):
    E = np.zeros((3, 3))
    for i, j in itertools.permutations(range(3), 2):
        k = 3 - i - j; E[i, j] = h[k]
    return a * np.diag(h) + b * E
tex = {}
for name, h in (("h=(1,0,0)", np.array([1., 0, 0])), ("h=(1,1,1)", np.ones(3))):
    tex[name] = np.round(np.sort(np.abs(np.linalg.eigvalsh(M(h, 1.0, 0.1)))), 4).tolist()
gen = []
for _ in range(2000):
    h = rng.normal(size=3); a = 1.0; b = 10 ** rng.uniform(-3, 0)
    ev = np.sort(np.abs(np.linalg.eigvalsh(M(h, a, b))))
    gen.append(ev / ev[-1])
gen = np.array(gen)
tex["generic_h_min_ratio_m1_over_m3_median"] = float(np.median(gen[:, 0]))
tex["generic_h_fraction_with_m1<1e-3_m3"] = float(np.mean(gen[:, 0] < 1e-3))
res["yukawa_texture"] = tex
# (3) trace anomaly
nchi, nvec = 405, 64
a_ = nchi / 48 + nvec * 3 / 16; c_ = nchi / 24 + nvec / 8
res["trace_anomaly"] = dict(a=a_, c=c_, a_over_c=a_ / c_, hofman_maldacena_N1_window=[0.5, 1.5])
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12836_cp_yukawa_anomaly.json"), "w"), indent=1)

# ---- hierarchical family vev h = (1, eps, eps^2) with instanton-suppressed b
hier = {}
for eps in (0.2, 0.1, 0.05):
    for b in (1e-1, 1e-2, 1e-3):
        ev = np.sort(np.abs(np.linalg.eigvalsh(M(np.array([1, eps, eps ** 2]), 1.0, b))))
        hier[f"eps={eps},b={b}"] = [float(ev[0] / ev[2]), float(ev[1] / ev[2])]
res["yukawa_texture"]["hierarchical_vev_mass_ratios"] = hier
print(json.dumps(hier, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12836_cp_yukawa_anomaly.json"), "w"), indent=1)
