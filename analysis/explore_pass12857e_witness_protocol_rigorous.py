r"""Pass 12857e -- experiment-ready version of the single-photon real-dimension witness (pass 12856d).
(i) preparation cost: beam splitters to prepare each of the 40 Witting states from one input mode (= nonzero amplitudes - 1).
(ii) rigorous test: H0 = some real model with d <= 5, so rank T <= 15 and sigma_16(T) = 0.  Weyl: sigma_16(T_hat) <= ||E||_2,
     E = T_hat - T a sum of independent zero-mean shot matrices X (one per photon, ||X|| <= sqrt2/N).  Matrix Bernstein:
     P(||E|| >= x) <= (m1 + m2) exp(-(x^2/2) / (v + L x / 3)), v = max(||sum E XX^T||, ||sum E X^T X||) (computed exactly for the
     actual T).  p-value bound for an observed sigma_16 ~ 1.8 (static eps = 0.03); shots per context for 5 sigma (p < 2.87e-7).
(iii) clock time: 400 contexts, detected photon rate R, reconfiguration time t_r per context; 24 h significance."""
import json, os, itertools
import numpy as np
from math import log, sqrt, erfc
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
exec(src)
prev = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12856d_photonic_witness.json')))
SB = prev['spread_bases']
res = {}
amps = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
res['prep_beam_splitters_hist'] = {int(k): int(v) for k, v in zip(*np.unique([int((np.abs(a) > 1e-9).sum()) - 1 for a in amps], return_counts=True))}
U = [np.array([amps[r] for r in b]).T for b in SB]
T = np.array([[abs(np.vdot(U[bi][:, j], amps[s])) ** 2 for bi in range(10) for j in range(4)] for s in range(40)])
sv = np.linalg.svd(T, compute_uv=False)
res['sigma16_ideal'] = round(float(sv[15]), 6)
def bernstein(N, x):
    # v1 = ||sum E X X^T|| : diagonal, row s: sum_b (1 - sum_j p_j^2)/N
    v1 = max(sum(1 - (T[s, 4 * b:4 * b + 4] ** 2).sum() for b in range(10)) for s in range(40)) / N
    # v2 = ||sum E X^T X||: block diagonal over bases, block b = sum_s (diag p - p p^T)/N
    v2 = max(np.linalg.eigvalsh(sum(np.diag(T[s, 4 * b:4 * b + 4]) - np.outer(T[s, 4 * b:4 * b + 4], T[s, 4 * b:4 * b + 4]) for s in range(40))).max() for b in range(10)) / N
    v = max(v1, v2); L = sqrt(2) / N
    return 80 * np.exp(-(x * x / 2) / (v + L * x / 3)), v
p5 = 2.87e-7
obs = 1.80                       # observed sigma_16 with static eps = 0.03 (pass 12856d)
Ns = None
for N in range(100, 100000, 50):
    if bernstein(N, obs)[0] < p5: Ns = N; break
res['shots_per_context_5sigma_rigorous'] = Ns
res['total_photons_5sigma'] = 400 * Ns
tab = []
for N in (1000, 3000, 10000):
    pb, v = bernstein(N, obs)
    tab.append(dict(N=N, variance_proxy=float(f"{v:.3e}"), log10_p_bound=round(float(np.log10(max(pb, 1e-300))), 1)))
res['bernstein_table_sigma16_obs_1.8'] = tab
# empirical check of the bound: simulated ||E||_2 at N = 1000 vs the Bernstein 1e-3 quantile
rng = np.random.default_rng(1285)
N = 1000; norms = []
for _ in range(200):
    E = np.zeros_like(T)
    for s in range(40):
        for b in range(10):
            p = T[s, 4 * b:4 * b + 4]; E[s, 4 * b:4 * b + 4] = rng.multinomial(N, p / p.sum()) / N - p
    norms.append(np.linalg.norm(E, 2))
x3 = next(x for x in np.linspace(0.01, 2, 2000) if bernstein(N, x)[0] < 1e-3)
res['simulated_max_||E||_N1000'] = round(float(max(norms)), 4)
res['bernstein_1e-3_threshold_N1000'] = round(float(x3), 4)
res['bound_conservative'] = bool(max(norms) < x3)
# ququart-model check: accept only if sigma_17(T_hat) <= Bernstein threshold at the same confidence
res['decision_rule'] = 'reject real d<=5 if sigma16(T_hat) > x(alpha); accept ququart/static-calibration model if sigma17(T_hat) <= x(alpha)'
# clock time
clock = []
for R, tr in ((1e3, 0.01), (1e4, 0.01), (1e5, 0.001)):
    t5 = 400 * (Ns / R + tr)
    N24 = int((86400 / 400 - tr) * R)
    pb, _ = bernstein(N24, obs)
    clock.append(dict(detected_rate_Hz=R, reconfig_s=tr, seconds_to_5sigma=round(t5, 1), photons_per_context_24h=N24,
                      log10_p_bound_24h=round(float(np.log10(max(pb, 1e-300))), 0)))
res['clock'] = clock
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12857e_witness_protocol_rigorous.json'), 'w'), indent=1)
