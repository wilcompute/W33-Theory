r"""Pass 12893b (step 1, audit) -- independent reproduction of the archive's self-consistent threshold solution.
Conditions at mu_*: alpha_Y^-1 = 20 pi (SM normalisation, the W(3,3) rotor), alpha_2^-1 = 44.71, alpha_3^-1 = 45.31 (27/26-carrier links).
Inputs at M_Z: alpha_em^-1 = 127.95, sin^2 = 0.2312, alpha_s = 0.118.  One-loop SM b = (41/6, -19/6, -7) [Y in SM normalisation].
Heavy states: E6/SU(3)^3 coset vectors, Delta b1 = Delta b2 = Delta b3 = -31.5 in GUT normalisation (equal; archive), present above M_V;
three vector-like doublet pairs from the 27s present above M_H (tested as Weyl fermions and as complex scalars).
Unknowns (mu_*, M_V, M_H); solve the three conditions; compare with the archive (10^15.89, 0.88 mu_*, mu_*/88)."""
import json, os
import numpy as np
from scipy.optimize import fsolve
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MZ = 91.1876; aem, s2, a3 = 1 / 127.95, 0.2312, 0.118
inv0 = np.array([(1 - s2) / aem, s2 / aem, 1 / a3])                 # alpha_Y^-1 (SM norm), alpha_2^-1, alpha_3^-1
bSM = np.array([41 / 6, -19 / 6, -7.0])
dbV = np.array([-31.5 * 5 / 3, -31.5, -31.5])                        # GUT-normalised equal -> SM norm for Y: b_Y = (5/3) b_1
targets = np.array([20 * np.pi, 44.71, 45.31])
def run(params, dbH):
    lmu, rV, lH = params                                             # log10 mu_*, M_V / mu_*, log10(mu_*/M_H)
    mu = 10 ** lmu; MV = rV * mu; MH = mu / 10 ** lH
    t = np.log(mu / MZ)
    inv = inv0 - bSM / (2 * np.pi) * t
    if MH < mu: inv = inv - dbH / (2 * np.pi) * np.log(mu / MH)
    if MV < mu: inv = inv - dbV / (2 * np.pi) * np.log(mu / MV)
    return inv
res = {}
for name, dbH in (('weyl_fermion_pairs', 3 * np.array([2 / 3, 2 / 3, 0])), ('complex_scalar_pairs', 3 * np.array([1 / 3, 1 / 3, 0]))):
    sol, info, ier, msg = fsolve(lambda p: run(p, dbH) - targets, [15.9, 0.9, 1.9], full_output=True)
    r = run(sol, dbH) - targets
    res[name] = dict(converged=bool(ier == 1 and np.abs(r).max() < 1e-8), log10_mu=round(float(sol[0]), 4), MV_over_mu=round(float(sol[1]), 4),
                     mu_over_MH=round(float(10 ** sol[2]), 2), MV_GeV=float(f'{10 ** sol[0] * sol[1]:.3g}'), MH_GeV=float(f'{10 ** sol[0] / 10 ** sol[2]:.3g}'))
res['archive'] = dict(log10_mu=15.89, MV_over_mu=0.88, mu_over_MH=88)
res['note'] = ('three heavy masses absorb the three coupling conditions: the couplings are reproduced, and the outputs are M_V (proton decay) '
               'and M_H (seesaw scale); the no-threshold values sin^2 = 0.2257, alpha_s = 0.1135 are not by themselves predictions')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12893b_threshold_audit.json'), 'w'), indent=1)
