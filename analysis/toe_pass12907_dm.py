"""Pass 12907 (Claude track): the hybrid's dark matter beyond tuned bino freeze-in (its x0.0076 evidence penalty, Pass 12733).
 Ledger convention (Pass 12733): the DM factor is the prior density of Omega at the observed 0.12, relative to the SM's flat 1/0.3.
 Bino freeze-in: Omega ~ e^-x with x ~ 24, log T_RH flat over 6 decades -> 1/(6 ln10 x Omega_obs) / (1/0.3) = 0.0076.
 (1) Gravitino (goldstino) dark matter by scattering with superpartners above T_RH: Benakli-Chen-Dudas-Mambrini (arXiv:1701.06574, eq. 16,
     written for exactly this quartic-zero high-scale SUSY): Omega h^2 = 0.11 (100 GeV/m32)^3 (T_RH/5.4e7 GeV)^7.
     Hybrid constraints: m32 >= 2.3e6 GeV (soft masses 1e10 with M_mess >= sqrt F, Pass 12741); T_RH below M_SS = 8.4e9; the Boltzmann tail of
     the 1e10 superpartners (yield ~ e^-x, x = M_SS/T_RH) converts into gravitinos with weight m32/M_SS and must stay subdominant: with
     bino freeze-in giving Omega ~ 0.12 at x ~ 24 (Pass 12731), the converted share is ~ 0.12 (m32/M_SS) e^-(x-24).
 (2) Axion dark matter with the bino made negligible (x >~ 26, a bound not a tuning): Omega_a h^2 = 0.12 (f_a/9e11 GeV)^1.165 <theta^2>
     (post-inflation: <theta^2> = pi^2/3 times an O(1) string factor, not modelled), f_a log-flat over 6 decades [1e9, 1e15] (as T_RH for the
     bino); pre-inflation: theta uniform on (0, pi) as well. Densities from Monte Carlo. A PQ sector costs x1/4 (Pass 12740 convention).
     T_RH must lie below M_SS/26 ~ 3e8 GeV: probability 0.58 under the 6-decade T_RH prior [1e5, 1e11].
 Evidence: hybrid = W x 0.05 (m_t) x DM factor x F, W = 15, F = 0.67-0.68 (kappa = 0 + orbifold, Pass 12906).
usage: py -3 analysis/toe_pass12907_dm.py   (<10 s)"""
import json, math, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
OM, MSS = 0.12, 8.4e9
dm_bino = (1 / (6 * math.log(10) * 24 * OM)) / (1 / 0.3)
print(f"bino freeze-in DM factor (Pass 12733 recipe): {dm_bino:.4f}")
# (1) gravitino window
Om32 = lambda m, T: 0.11 * (100 / m) ** 3 * (T / 5.4e7) ** 7
T_for = lambda m: 5.4e7 * (OM / 0.11) ** (1 / 7) * (m / 100) ** (3 / 7)
rows = []
for m in (2.3e6, 1e7, 1e8, 1e9):
    T = T_for(m); x = MSS / T; tail = 0.12 * (m / MSS) * math.exp(-(x - 24))
    rows.append(dict(m32=m, T_RH=T, x=x, tail_Omega=tail, T_below_MSS=T < MSS, tail_subdominant=tail < 0.1 * OM))
    print(f"(1) m32 = {m:.1e} GeV: T_RH for Omega = 0.12 is {T:.2e} GeV (x = M_SS/T = {x:.2f}); superpartner-tail share ~ {tail:.1e}"
          f" -> {'viable' if (T < MSS and tail < 0.1 * OM) else 'NOT viable'}")
# largest T_RH with a subdominant tail: x such that 0.12 (m/M_SS) e^-(x-24) < 0.012
win = []
for m in np.logspace(math.log10(2.3e6), math.log10(MSS), 400):
    xmin = 24 + math.log(10 * m / MSS); Tmax = MSS / max(xmin, 1.0)
    if Om32(m, Tmax) >= OM: win.append(m)
print(f"(1) gravitino masses (>= 2.3e6, < M_SS) where scattering can reach Omega = 0.12 with a subdominant superpartner tail: {len(win)} of 400")
res["gravitino"] = dict(rows=rows, n_window=len(win), formula="Omega h^2 = 0.11 (100 GeV/m32)^3 (T_RH/5.4e7 GeV)^7 (arXiv:1701.06574 eq. 16)")
# (2) axion
rng = np.random.default_rng(12907); n = 2_000_000
lf = rng.uniform(9, 15, n); th = rng.uniform(0, math.pi, n)
Om_post = OM * (10 ** lf / 9e11) ** 1.165 * (math.pi ** 2 / 3)
Om_pre = OM * (10 ** lf / 9e11) ** 1.165 * th ** 2
def dens(Om):
    lo, hi = OM / 1.1, OM * 1.1
    return float(np.mean((Om > lo) & (Om < hi)) / (hi - lo))
d_post, d_pre = dens(Om_post), dens(Om_pre)
dm_ax = {"post-inflation": d_post / (1 / 0.3), "pre-inflation": d_pre / (1 / 0.3)}
print(f"(2) axion DM factor (density at Omega = 0.12 relative to 1/0.3): post-inflation {dm_ax['post-inflation']:.3f}, pre-inflation {dm_ax['pre-inflation']:.3f} "
      f"(bino {dm_bino:.4f}: x{dm_ax['post-inflation'] / dm_bino:.0f} / x{dm_ax['pre-inflation'] / dm_bino:.0f})")
PQ, TRH = 0.25, 3.5 / 6
ev = {}
for lab, d in [("bino freeze-in", dm_bino)] + [(f"axion, {k}", v * PQ * TRH) for k, v in dm_ax.items()]:
    ev[lab] = [15 * 0.05 * d * 0.67, 15 * 0.05 * d * 0.68]
    print(f"(2) hybrid (kappa = 0 + orbifold) with {lab}: DM factor {d:.4f} -> evidence {ev[lab][0]:.4f}-{ev[lab][1]:.4f}")
res["axion"] = dict(dm_factor=dm_ax, PQ_cost=PQ, T_RH_bound_prob=TRH, evidence=ev, dm_bino=dm_bino,
                    caveats="the hybrid's axion overlaps completion A's dark matter; isocurvature bounds H_I in the pre-inflation case; "
                            "thermal leptogenesis needs T_RH >~ 1e9 > M_SS/26, so baryogenesis must be non-thermal (as already for bino freeze-in at x ~ 24)")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12907_dm.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12907_dm.json")
