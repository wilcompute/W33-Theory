"""Pass 12938 (Claude track): the narrow string corner of Pass 12937, tested.
 (1) Dark radiation: volume-modulus decays to its axion vs to Higgs pairs through the Giudice-Masiero coupling Z (the tan beta = 1 shift-symmetric
     Kahler K = |H_u + H_d^dag|^2 fixes Z = 1). Delta N_eff = K_DR/(n_H Z^2) calibrated to 1208.3562's 1.56-1.74 at n_H = 2 (MSSM), Z = 1.
     Planck: N_eff = 2.99 +- 0.17.
 (2) Relics after the modulus decays (sequestered: m_V ~ mu0, T_d ~ 1.7e5 GeV; unsequestered: T_d ~ 0.07-2 GeV): LSP yield
     Y ~ (3/4)(T_d/m_V) B_LSP, QCD-axion oscillation temperature ~1 GeV for f_a ~ 3e10, non-thermal leptogenesis from Phi -> N N with Davidson-Ibarra.
 (4) FI = 0 at the sequestered singularity and the anomalous-U(1) coupling: alpha_i^-1 at M_s (two-loop MSSM from mu0); alpha_A^-1 = 2N alpha_N^-1
     for a U(N) stack (U(1) normalisation), vs the quality need alpha_A^-1 >~ 27 (Pass 12937).
 (5) Expected information from a CMB-S4-class Delta N_eff measurement (sigma 0.03).
usage: py -3 analysis/toe_pass12938_round.py"""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
MP = 2.435e18; mu0 = 3.33e10

# ---- (1)
K_lo, K_hi = 1.56 * 2, 1.74 * 2
dr = {}
for nH in (2, 4, 6, 10, 12):
    dr[str(nH)] = [K_lo / nH, K_hi / nH]
nH_needed = [K_lo / 0.3, K_hi / 0.3]
sig_min = (1.56 + 0.01) / 0.17
res["dark_radiation"] = dict(by_nH_Z1=dr, nH_needed_for_DNeff_0p3=nH_needed, sigma_excl_minimal=sig_min)
print(f"(1) Delta N_eff (Z = 1 fixed by the shift symmetry): " + ", ".join(f"n_H {k}: {v[0]:.2f}-{v[1]:.2f}" for k, v in dr.items()))
print(f"    Delta N_eff <= 0.3 needs n_H >= {nH_needed[0]:.0f}-{nH_needed[1]:.0f} shift-symmetric doublets; minimal (n_H = 2) excluded at ~{sig_min:.0f} sigma by Planck")

# ---- (2) relics
mV, Td = mu0, 1.7e5
dil = 0.75 * Td / mV
B_max = 4.38e-10 / (1e10 * dil)
eps_DI = lambda M1: 3 * M1 * 0.05e-9 / (8 * math.pi * 174 ** 2)
M1max = mV / 2
YB_max = dil * eps_DI(M1max) * (28 / 79)
res["modulus_relics"] = dict(T_over_m=dil, LSP_branching_max_for_mchi_1e10=B_max, YB_max_nonthermal=YB_max, YB_obs=8.7e-11,
                             axion_T_osc_GeV=1.0)
print(f"(2) sequestered: dilution (3/4) T_d/m_V = {dil:.1e}; an LSP of 1e10 GeV must have branching <= {B_max:.0e} (or m_LSP > m_V/2: decay closed)")
print(f"    non-thermal leptogenesis with M1 < m_V/2 = {M1max:.1e}: Y_B <= {YB_max:.1e} vs 8.7e-11 -> {'fails' if YB_max < 8.7e-11 else 'ok'}: Affleck-Dine needed")
print("    QCD axion oscillates at T ~ 1 GeV << T_d (sequestered): standard misalignment, A's band unaffected; unsequestered (T_d 0.07-2 GeV): partial dilution")

# ---- (4) couplings at M_s, two-loop MSSM from mu0 (no extra pairs on the GS route)
B_SM = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]]); b_SM = np.array([41 / 10, -19 / 6, -7])
B_MS = np.array([[199 / 25, 27 / 5, 88 / 5], [9 / 5, 25, 24], [11 / 5, 9, 14]]); b_MS = np.array([33 / 5, 1, -3])
rhs = lambda t, a, b, B: -b / (2 * np.pi) - (B @ (1 / a)) / (8 * np.pi ** 2)
s1 = solve_ivp(rhs, (math.log(91.19), math.log(mu0)), np.array([59.0, 29.6, 8.47]), args=(b_SM, B_SM), rtol=1e-8)
cpl = {}
for Ms in (2.7e15, 5.8e15, 1.3e16):
    s2 = solve_ivp(rhs, (math.log(mu0), math.log(Ms)), s1.y[:, -1], args=(b_MS, B_MS), rtol=1e-8)
    a = s2.y[:, -1]
    cpl[f"{Ms:.1e}"] = dict(alpha_inv=list(a), alphaA_inv_U3=6 * a[2], alphaA_inv_U2=4 * a[1], alphaA_inv_U1Y=a[0])
    print(f"(4) M_s {Ms:.1e}: alpha^-1 = ({a[0]:.1f}, {a[1]:.1f}, {a[2]:.1f}); anomalous U(1) of a U(3) stack alpha_A^-1 = {6 * a[2]:.0f}, "
          f"U(2) stack {4 * a[1]:.0f} (quality needs >~ 27)")
res["couplings_at_Ms"] = cpl

# ---- (5) information from CMB-S4 Delta N_eff (detect > 0.06 at sigma 0.03)
L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
mid = {k: sum(L[k]["evidence"]) / 2 for k in ("A", "B'", "C-DM (conjecture, Passes 12922-12928)")}
Z = sum(mid.values()); P = {k: v / Z for k, v in mid.items()}
# P(detect | model): A half string-embedded with extended Higgs (Delta N_eff 0.14-0.3 -> detect 0.95), half field theory (0.03); B' KK tower ~0.05; C-DM 0.03
pdet = {"A": 0.5 * 0.95 + 0.5 * 0.03, "B'": 0.05, "C-DM (conjecture, Passes 12922-12928)": 0.03}
H = lambda p: -sum(x * math.log2(x) for x in p if x > 0)
ps = sum(P[k] * pdet[k] for k in P)
bits = H([ps, 1 - ps]) - sum(P[k] * H([pdet[k], 1 - pdet[k]]) for k in P)
res["cmbs4_dneff_bits"] = bits
print(f"(5) CMB-S4 Delta N_eff (sigma 0.03): {bits:.2f} bits across A / B' / C-DM at current weights")
# (3) consistent ledger treatment: Pass 12937's quality charge reverted (read by toe_ledger.py)
res["A_quality_factor"] = [1.0, 1.0]
res["A_quality_note"] = ("Pass 12937's 0.3-1.0 charge reverted: axion quality matters only for strong CP, which the ledger does not credit (Pass 12733 "
                         "convention); in the sequestered corner the GS route has FI = 0 and alpha_A^-1 ~ 150-220 >> 27 anyway")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12938_round.json"), "w"), indent=1)
print("wrote data/toe_pass12938_round.json")
