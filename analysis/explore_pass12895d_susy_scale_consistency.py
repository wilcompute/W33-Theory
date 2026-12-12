r"""Pass 12895d (novel idea N1) -- closing the SUSY-scale loop.
The hidden E7 condensation (12886g) suggests m_3/2 ~ 1e7-1e8 GeV, but the threshold fit (12893b/12894c) used SM running up to mu_*.
Here: SM below m_S, MSSM content above (b = 33/5, 1, -3 in GUT normalisation); heavy states: coset vectors as N=1 massive vector
multiplets (Delta b = -2 T = -18 for each coupling, from the non-SUSY -3.5 T = -31.5), three doublet pairs as chiral superfields
(Delta b1 = 3/5, Delta b2 = 1 each).  One loop.  Solve the three link conditions (alpha_Y^-1 = 20 pi, alpha_2^-1 = 44.71,
alpha_3^-1 = 45.31 at mu_*) for (mu_*, M_V, M_H) as a function of m_S; physical if M_H, M_V < mu_* and M_H > m_S.
Also: the hidden E7 one-loop condensation scale with alpha_G at the solution, as a self-consistency test of m_3/2 ~ m_S."""
import json, os
import numpy as np
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MZ = 91.1876; aem, s2, as_ = 1 / 127.95, 0.2312, 0.118
inv0 = np.array([(1 - s2) / aem * 3 / 5, s2 / aem, 1 / as_])        # GUT-normalised alpha_1^-1
bSM = np.array([41 / 10, -19 / 6, -7.0]); bMSSM = np.array([33 / 5, 1.0, -3.0])
dbV = np.full(3, -18.0); dbH = 3 * np.array([3 / 5, 1.0, 0.0])
targets = np.array([20 * np.pi * 3 / 5, 44.71, 45.31])
def inv_at(mu, MV, MH, mS):
    inv = inv0 - bSM / (2 * np.pi) * np.log(min(mu, mS) / MZ)
    if mu > mS: inv = inv - (bMSSM - bSM) * 0 - bMSSM / (2 * np.pi) * np.log(mu / mS)
    if mu > MH: inv = inv - dbH / (2 * np.pi) * np.log(mu / MH)
    if mu > MV: inv = inv - dbV / (2 * np.pi) * np.log(mu / MV)
    return inv
rows = []
for lmS in (3, 4, 5, 6, 7, 8, 9, 10, 10.5, 11, 11.5, 12, 13, 14):
    mS = 10.0 ** lmS; best = None
    for x0 in ([16.0, 0.8, 2.0], [16.5, 0.5, 3.0], [15.5, 0.9, 1.0], [17.0, 0.3, 4.0]):
        f = lambda p: inv_at(10 ** p[0], p[1] * 10 ** p[0], 10 ** (p[0] - p[2]), mS) - targets
        ls = least_squares(f, x0, bounds=([13.0, 0.01, 0.0], [19.0, 1.0, 12.0]), diff_step=1e-4)
        if best is None or ls.cost < best.cost: best = ls
    p = best.x; r = np.abs(inv_at(10 ** p[0], p[1] * 10 ** p[0], 10 ** (p[0] - p[2]), mS) - targets).max()
    mu = 10 ** p[0]; MH = 10 ** (p[0] - p[2])
    rows.append(dict(log10_mS=lmS, solved=bool(r < 1e-6), residual=float(r), log10_mu=round(float(p[0]), 3), MV_over_mu=round(float(p[1]), 3),
                     log10_MH=round(float(p[0] - p[2]), 2), physical=bool(r < 1e-6 and MH > mS and MH <= mu)))
res = dict(scan=rows, consistent_mS_window=[r['log10_mS'] for r in rows if r['physical']])
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12895d_susy_scale_consistency.json'), 'w'), indent=1)
# ---- what the hidden sector must do: m_3/2 >= m_S,min via E7 condensation ----
MP = 2.4e18
mS_min = 10 ** min(res['consistent_mS_window'])
Lam_needed = (mS_min * MP ** 2) ** (1 / 3)
sol = next(r for r in rows if r['log10_mS'] == min(res['consistent_mS_window']))
mu = 10 ** sol['log10_mu']
need = {}
for b in (54, 48, 42):
    need[str(b)] = round(float(b / (2 * np.pi) * np.log(mu / Lam_needed)), 2)
res['hidden_requirement'] = dict(mS_min_GeV=mS_min, Lambda_needed_GeV=float(f'{Lam_needed:.3g}'), mu_star_GeV=float(f'{mu:.3g}'),
                                 alpha_hidden_inv_needed_by_b=need, alpha_visible_inv=44.7,
                                 reading=('the hidden E7 must be roughly twice as strongly coupled as the visible sector at mu_*; '
                                          'natural in strongly coupled heterotic (Horava-Witten) compactifications where the hidden '
                                          'wall coupling exceeds the visible one'))
print(json.dumps(res['hidden_requirement'], indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12895d_susy_scale_consistency.json'), 'w'), indent=1)
