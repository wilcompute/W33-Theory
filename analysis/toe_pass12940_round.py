"""Pass 12940 (Claude track): the quartic-zero string corner (Passes 12932-12939) priced and stress-tested.
 (1) Ledger row "A-LVS": A's factors, the 1/8 coincidence replaced by the derived structure (tan beta = 1 SUSY at mu0 + GS axion, f_a ~ mu0/(g_A q)),
     with costs: structural prior (Pass 12936), sequestering, stop mixing (Pass 12934), and a low-scale inflaton (§2).
 (2) Inflation requirement from the volume modulus alone (sequestered, m_V ~ mu0 = 3.3e10, T_d ~ 1.7e5 GeV): displacement (H/m_V)^2 M_P,
     fraction at decay must stay < 0.05; Kahler-moduli / volume inflation in the same compactification has H ~ m_soft (sequestered scaling).
 (3) Instanton Yukawas: S_f = -ln y_f at mu0 (approximate running factors) and the best common unit S0 with integer charges (Froggatt-Nielsen
     form, known prior art) - a pattern check, not a derivation.
 (4) NNLO calibration: Buttazzo et al. 1307.3536 Eq. (67) fits Lambda_V (barrier), with Lambda_lambda ~ 2 Lambda_V (MSbar zero); stability
     condition Eq. (64) evaluated at our inputs vs our M_crit.
 (5) Neutrino mass: Affleck-Dine (Pass 12939) puts m_nu1 ~ 0, Sum = 0.0588 eV (NO minimum) vs DESI DR2: < 0.0642 (LCDM, 95%), FC 0.053;
     w0wa: < 0.163 (2503.14744).
usage: py -3 analysis/toe_pass12940_round.py"""
import io, contextlib, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
MP = 2.435e18; mu0 = 3.33e10

# ---- (2)
mV, Td = mu0, 1.7e5
Tosc = (90 / (math.pi ** 2 * 228.75)) ** 0.25 * math.sqrt(mV * MP)
dmax = math.sqrt(3 * 0.05 * Td / Tosc)
Hmax = math.sqrt(dmax) * mV
res["inflation"] = dict(H_max_from_modulus=Hmax, H_max_from_axion_isocurvature=[3.5e6, 7.8e6], H_KMI_seq_estimate=mu0 / math.sqrt(3))
print(f"(2) modulus alone needs H_inf <= {Hmax:.1e} GeV (displacement <= {dmax:.1e} M_P); A's isocurvature needs <= 3.5-7.8e6; Kahler-moduli "
      f"inflation in sequestered LVS has H ~ m_soft/sqrt3 ~ {mu0 / math.sqrt(3):.1e}: excluded by both -> the inflaton must be a separate low-scale field")

# ---- (3) instanton Yukawa pattern (Yukawas at ~1e10 GeV, rough SM running factors)
y = dict(t=0.52, b=0.0095, tau=0.0100, c=0.0026, s=1.8e-4, mu=6.0e-4, u=5.5e-6, d=1.2e-5, e=2.9e-6)
S = {k: -math.log(v) for k, v in y.items()}
best = None
for S0 in [0.5 + 0.01 * i for i in range(300)]:
    err = sum((S[k] - S0 * round(S[k] / S0)) ** 2 for k in S if k != "t")
    if best is None or err < best[1]:
        best = (S0, err)
ctrl = []
import random
random.seed(1)
for _ in range(200):
    Sr = {k: random.uniform(2, 13) for k in S if k != "t"}
    ctrl.append(min(sum((Sr[k] - s0 * round(Sr[k] / s0)) ** 2 for k in Sr) for s0 in [0.5 + 0.01 * i for i in range(300)]))
pval = sum(c <= best[1] for c in ctrl) / len(ctrl)
# robustness (vary the sample): +-20% (lognormal 0.18) perturbations of the rough Yukawa inputs
grid = [0.5 + 0.01 * i for i in range(300)]
fitS = lambda SS: min(sum((v - s0 * round(v / s0)) ** 2 for v in SS.values()) for s0 in grid)
random.seed(7); ctrl2 = sorted(fitS({k: random.uniform(2, 13) for k in S if k != "t"}) for _ in range(400)); ps = []
for _ in range(60):
    yp = {k: v * math.exp(random.gauss(0, 0.18)) for k, v in y.items() if k != "t"}
    r = fitS({k: -math.log(v) for k, v in yp.items()}); ps.append(sum(c <= r for c in ctrl2) / len(ctrl2))
ps.sort()
res["instanton"] = dict(S=S, best_S0=best[0], residual=best[1], random_control_p=pval, eps=math.exp(-best[0]),
                        robustness=dict(median_p=ps[30], p10=ps[6], p90=ps[54], frac_p_below_0p05=sum(p < 0.05 for p in ps) / 60),
                        verdict="artefact: p = 0.01 on the nominal inputs, median 0.52 under +-20% input perturbations; no instanton/FN regularity beyond chance")
print(f"(3) robustness: median p {ps[30]:.2f} (10-90%: {ps[6]:.2f}-{ps[54]:.2f}), fraction p<0.05 {sum(p < 0.05 for p in ps) / 60:.2f} -> ARTEFACT")
print(f"(3) S_f = -ln y: " + ", ".join(f"{k} {v:.1f}" for k, v in S.items()) + f"; best common unit S0 = {best[0]:.2f} (eps = {math.exp(-best[0]):.2f}), "
      f"residual {best[1]:.3f}; random-S control p = {pval:.2f}")

# ---- (4) calibration
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G3)
mu0f = G3["mu0"]
LV = 10 ** 9.5
ours = mu0f(173.34, a3=0.1184)
Mt_stab_B = 173.34 + (125.2 - 129.6 + 0.5 * ((0.1180 - 0.1184) / 0.0007)) / 2.0
res["calibration"] = dict(our_mu0_over_LambdaV_ref=ours / LV, buttazzo_Lambda_lambda_over_LambdaV=2.0, Mt_crit_buttazzo_at_our_inputs=Mt_stab_B, Mt_crit_ours=170.98)
print(f"(4) at the fit reference our mu0 / Lambda_V = {ours / LV:.2f} (paper: Lambda_lambda ~ 2 Lambda_V); stability M_t from their Eq. (64) at "
      f"M_h 125.2, alpha_s 0.1180: {Mt_stab_B:.2f} vs ours 170.98 -> our running agrees with NNLO")

# ---- (5) neutrino
res["neutrino"] = dict(sum_NO_min=0.0588, DESI_LCDM_95=0.0642, DESI_FC=0.053, DESI_w0wa_95=0.163,
                       verdict="the package predicts the NO minimum - the least-tension NO point; in LCDM it sits inside the Bayesian 95% bound but above the FC "
                               "bound; with w0wa (evolving DE) no tension")
print("(5) Sum m_nu = 0.0588 eV (NO, m1 ~ 0): inside DESI LCDM 95% (0.0642), above FC 0.053; w0wa bound 0.163 removes the tension")

# ---- (1) ledger row A-LVS
r09 = json.load(open(os.path.join(ROOT, "data", "toe_pass12909_round.json")))
r10 = json.load(open(os.path.join(ROOT, "data", "toe_pass12910_round.json")))
r36 = json.load(open(os.path.join(ROOT, "data", "toe_pass12936_round.json")))
W = 15.0
fac = [("m_t sensitivity (as A)", W * 0.25 * abs(r09["A_audit"]["dlog10mu0_dMt"]), "Pass 12909"),
       ("axion DM, pre-inflation misalignment (as A)", 0.082, "Pass 12733"),
       ("overclosure risk (as A)", (0.53, 0.77), "Pass 12744"),
       ("neutrino ordering (as A)", (0.843, 0.916), "Pass 12903"),
       ("baryogenesis (as A; thermal leptogenesis window restored, Pass 12939)", r10["baryogenesis"]["factors"]["A"], "Pass 12910"),
       ("structural prior: tan beta = 1 SUSY among lambda=0 mechanisms x GS route among f_a ties", tuple(r36["structural_prior"]["factor"]), "Pass 12936"),
       ("sequestering (vs unsequestered LVS)", 0.5, "Pass 12940"),
       ("stop mixing |X_t| <~ 0.5 M_SS keeps f_a ~ mu0", (0.25, 1.0), "Pass 12934"),
       ("a separate low-scale inflaton H <~ 1e7 with n_s ~ 0.97 (tuned inflection, 0912.2324)", (0.1, 0.5), "Pass 12940")]
lo = hi = 1.0
for _, f, _ in fac:
    a_, b_ = (f, f) if isinstance(f, (int, float)) else f
    lo *= a_; hi *= b_
res["ledger_factors"] = [dict(name=a, value=b, source=c) for a, b, c in fac]; res["ledger_evidence"] = [lo, hi]
print(f"(1) A-LVS evidence vs SM: {lo:.5f}-{hi:.4f} (A 0.026-0.041: the derived coincidence does not pay for its structure)")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12940_round.json"), "w"), indent=1)
print("wrote data/toe_pass12940_round.json")
