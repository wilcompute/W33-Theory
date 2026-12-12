"""Pass 12912 (Claude track): B' stress test, haloscope coverage of A, B' tests before 2032.
 (1) B's second dark-matter component. Minimal mesogenesis makes Omega_psi/Omega_DM = (m_psi/m_p)/5.36 = 0.19-0.47 for the allowed
     m_psi in [0.94, 2.5] GeV (Belle 2026), so >= 53% of the DM must come from elsewhere. B's own candidate (Passes 12740-12744) is a geometric
     ultralight ALP (5e-21 eV < m < 0.02 eV) with Omega h^2 = 0.1 (f/1e17 GeV)^2 (m/1e-22 eV)^(1/2) theta^2 (Hui et al. 2017 scaling).
     Its DM factor by the ledger recipe (prior density of Omega at the required value, relative to the SM's flat 1/0.3): log priors
     f in [1e14, 1e18] GeV, m in [5e-21, 0.02] eV, theta uniform; plus the generic free-axion value 0.155 (Pass 12907) as a bracket.
     The ledger had this component at factor 1 ("generic"), while A pays 0.082 for its axion.
 (2) Prior-range sensitivity of B's other factors: the 0.34 (lambda in [1e-4, 2.3e-3] of a log prior on [1e-4, 1]) for priors starting at
     1e-6 or 1e-3; the baryogenesis density for A_CP priors from 1e-4 or 1e-2.
 (3) Haloscope coverage of A's 230 ueV axion (g = 0.4-1.7 g_KSVZ): ALPHA projected to ~200 ueV (Phase I 40-80 ueV, arXiv:2608.10292),
     MADMAX 50-100 ueV (review 2203.14923; early design 40-400 ueV), BREAD from ~1 meV: P(covered by ~2035) taken as 0-0.3 (vs 0.6 in Pass 12728).
 (4) B's coupled ULA component predicts f sigma_8 2-3% and the CMB-lensing amplitude 1.5-3.5% low (Passes 12744-12747): significance for
     assumed precisions (fsigma8: 3% DESI DR2-era full shape, 1.5% DESI final, 1% DESI + Euclid; lensing: 2.3% ACT DR6, 1% Simons Observatory).
usage: py -3 analysis/toe_pass12912_round.py   (<10 s)"""
import json, math, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
rng = np.random.default_rng(12912); n = 4_000_000
OM = 0.12
mpsi = rng.uniform(0.94, 2.5, n); share = (mpsi / 0.938) / 5.36
need = OM * (1 - share)
f = 10 ** rng.uniform(14, 18, n); m = 10 ** rng.uniform(math.log10(5e-21), math.log10(0.02), n); th = rng.uniform(0, math.pi, n)
Om = 0.1 * (f / 1e17) ** 2 * (m / 1e-22) ** 0.5 * th ** 2
w = 0.1
dens = float(np.mean(np.abs(np.log10(Om / need)) < w) / (2 * w)) / (np.mean(need) * math.log(10))      # density in Omega at the required value
dm_ula = dens / (1 / 0.3)
print(f"(1) psi share of DM {share.min():.2f}-{share.max():.2f}; ULA must supply {need.min():.3f}-{need.max():.3f}; "
      f"ULA DM factor (relative to 1/0.3) = {dm_ula:.3f}; generic free axion (Pass 12907) 0.155; A's axion 0.082")
res["second_dm"] = dict(psi_share=[float(share.min()), float(share.max())], dm_factor_ULA=dm_ula, dm_factor_generic_axion=0.155)
# (2)
lam = {"[1e-4,1] (ledger)": math.log10(23) / 4, "[1e-6,1]": math.log10(23) / 6, "[1e-3,1] (MVV original 1e-3..1e-1)": math.log10(2.3) / 3}
print("(2) B' range factor under other priors: " + "; ".join(f"{k}: {v:.2f}" for k, v in lam.items()))
bd = {}
for lo in (-4, -3, -2):
    acp = 10 ** rng.uniform(lo, 0, n); br = 10 ** rng.uniform(-9, -5, n); TR = 10 ** rng.uniform(math.log10(6), math.log10(17), n); r = 10 ** rng.uniform(-1, 0, n)
    ly = np.log10(br / 1.3e-8 * acp * TR / 60 * r)
    bd[f"A_CP >= 1e{lo}"] = float(np.mean(np.abs(ly) < 0.1) / 0.2 / 0.1)
print("(2) B' baryogenesis factor vs the A_CP prior: " + "; ".join(f"{k}: {v:.2f}" for k, v in bd.items()))
res["prior_sensitivity"] = dict(range_factor=lam, baryogenesis_factor=bd)
# (3)
res["haloscope"] = dict(P_cover_2035=[0.0, 0.3], previous=0.60, note="no projected experiment reaches 230 ueV at KSVZ: ALPHA <~200 ueV, MADMAX 50-100 ueV, BREAD >~1 meV")
print("(3) haloscope coverage of 230 ueV by ~2035: 0-0.3 (was 0.6): A sits in a gap between ALPHA/MADMAX and BREAD")
# (4)
sig = {}
for lab, s in (("fsigma8 3% (DESI DR2-era)", 0.03), ("fsigma8 1.5% (DESI final)", 0.015), ("fsigma8 1% (DESI + Euclid)", 0.01)):
    sig[lab] = [0.02 / s, 0.03 / s]
for lab, s in (("CMB lensing 2.3% (ACT DR6)", 0.023), ("CMB lensing 1% (SO)", 0.01)):
    sig[lab] = [0.015 / s, 0.035 / s]
for k, v in sig.items(): print(f"(4) {k:28s}: B' signal {v[0]:.1f}-{v[1]:.1f} sigma")
res["early_tests"] = sig
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12912_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12912_round.json")
