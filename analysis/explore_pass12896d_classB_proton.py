r"""Pass 12896d (step 4) -- proton decay in class B: gauge + exotic-triplet exchange, with the high SUSY scale of 12895d/12896c.
Amplitudes relative to the gauge channel (g^2/M_V^2):
  scalar D exchange (dim 6):        R6 = lambda_QQD lambda_QLDc M_V^2 / (g^2 M_D^2)
  triplino exchange (dim 5, dressed by gauginos at m_S, loop factor 1/16 pi^2):  R5 ~ (lambda^2 / 16 pi^2) * M_V^2 / (M_D m_S) * (alpha_3/alpha_G)
Class-B holomorphic couplings all have equal magnitude (Levi-Civita frame), so lambda_QQD ~ lambda_QLDc ~ lambda ~ y_t(mu_*) ~ 0.4-0.6
(Kaehler factors O(1) assumed).  tau = tau_gauge / (1 + R6 + R5)^2 (coherent upper estimate) with tau_gauge from 12893c."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
tg = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12893c_proton_lifetime.json')))
tau_g = tg['tau_central_yr']; mu = 10 ** 15.89; MV = 0.88 * mu; g2 = 4 * np.pi / 45.0
rows = []
for lam, rD, lmS in itertools.product((0.4, 0.5, 0.6), (0.5, 1.0, 2.0), (13, 14, 15)):
    MD = rD * mu; mS = 10.0 ** lmS
    R6 = lam ** 2 * MV ** 2 / (g2 * MD ** 2)
    R5 = (lam ** 2 / (16 * np.pi ** 2)) * MV ** 2 / (MD * mS) * (0.03 / (1 / 45.0))
    tau = tau_g / (1 + R6 + R5) ** 2
    rows.append(dict(lam=lam, MD_over_mu=rD, log10_mS=lmS, R6=round(float(R6), 3), R5=round(float(R5), 3), tau_yr=float(f'{tau:.3g}'), above_superK=bool(tau > 2.4e34)))
res = dict(rows=rows, fraction_above_superK=sum(r['above_superK'] for r in rows) / len(rows),
           min_tau=min(r['tau_yr'] for r in rows), max_tau=max(r['tau_yr'] for r in rows),
           needs_MD_ge_mu=all(r['above_superK'] for r in rows if r['MD_over_mu'] >= 1.0),
           reading='class B: D exchange is comparable to the gauge channel for M_D ~ mu_*; Super-K requires M_D >~ mu_* (or smaller lambda)')
print(json.dumps({k: v for k, v in res.items() if k != 'rows'}, indent=1))
for r in rows:
    if r['lam'] == 0.5: print(r)
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12896d_classB_proton.json'), 'w'), indent=1)
