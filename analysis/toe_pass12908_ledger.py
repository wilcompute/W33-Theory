"""Pass 12908 (Claude track): FCC-hh precision needed, B' ledger audit, A vs hybrid-with-axion discriminators, kappa = 0 from a bulk hypermultiplet.
 (1) FCC-hh: Pass 12752 found that y' comes from single production, sigma ~ kappa^2 ~ y'^2, so delta y' = (y'/2) delta_sigma/sigma, set by
     systematics (theory sigma, PDFs, BR). Here: the Bayes factor hybrid/B' (Pass 12907 machinery, M_t = 172.80, M_VL = 2.2 and 3 TeV, theory
     0.0036) as a function of the total single-production systematic, and the systematic needed for posterior odds 10:1 either way given
     the current priors.
 (2) B' audit: |dy'/dM_t| at M_t = 172.80 (Pass 12707 had 0.0427 at 172.57; M_VL = 1.74 TeV, R = 0.088 um, mesogenesis mediator on), and the
     Belle 2026 (arXiv:2601.07104) exclusion of minimal B-mesogenesis for m_psi > 2.5 GeV and 2.15-2.3 GeV, charged as the surviving share of
     the kinematic prior m_psi in [0.94, 4.34] GeV (flat: 0.41; log-flat: 0.60). Ledger: B' = W |dy'/dM_t| x 0.34 x 0.25 x (m_psi share).
 (3) A vs hybrid + axion: axion mass predictions (A: f_a = mu0, Pass 12725; hybrid: f_a free, post-inflation DM value without strings and
     the 2021-2025 string-simulation range) and the other discriminators.
 (4) kappa = 0 from 5D: a bulk hypermultiplet has no bulk superpotential (5D N = 1), so tr S^3 can only arise on a brane, where a bulk
     field's coupling carries (pi M_* R)^(-1/2) per leg: kappa_eff = c (pi Lambda R)^(-3/2); a brane-localised S instead sees the cutoff
     M_* = Lambda ~ 1e17 GeV and kappa_eff = 4 c s/M_* from tr S^4.
usage: py -3 analysis/toe_pass12908_ledger.py   (~1 min)"""
import json, math, os, time
import numpy as np
from scipy.stats import norm

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T0 = time.time(); res = {}
src = open(os.path.join(HERE, "toe_pass12907_fcc.py"), encoding="utf-8").read()
src = src[:src.index("# control")]
G = {"__file__": os.path.join(HERE, "toe_pass12907_fcc.py"), "__name__": "p12907fcc"}
exec(compile(src, "toe_pass12907_fcc_head", "exec"), G)
ypt, M5f, aG = G["ypt"], G["M5f"], G["aG"]

# ---- (2) B' m_t sensitivity at 172.80 (first, its numbers feed the priors)
yB = lambda Mt: ypt(M5f(0.088e-6), 1740.0, withY=True, Mt=Mt)
y_lo, y_hi = yB(172.70), yB(172.90); dyB = (y_hi - y_lo) / 0.2
yH = lambda Mt: ypt(math.sqrt(1740.0 * aG / 1.0), 1740.0, Mt=Mt)
dyH = (yH(172.90) - yH(172.70)) / 0.2
print(f"(2) |dy'/dM_t| at 172.80: B' {abs(dyB):.4f} (Pass 12707 at 172.57: 0.0427); hybrid {abs(dyH):.4f} (ledger used 0.05)")
share_flat = (2.5 - 0.94 - 0.15) / (4.34 - 0.94); share_log = (math.log(2.5 / 0.94) - math.log(2.3 / 2.15)) / math.log(4.34 / 0.94)
Bp = [15 * abs(dyB) * 0.34 * 0.25 * share_flat, 15 * abs(dyB) * 0.34 * 0.25 * share_log]
print(f"(2) Belle 2026 m_psi share {share_flat:.2f} (flat) / {share_log:.2f} (log): B' evidence at W = 15: {15 * abs(dyB) * 0.34 * 0.25:.4f} -> {Bp[0]:.4f}-{Bp[1]:.4f}")
res["Bprime_audit"] = dict(dy_dMt_172p80=dyB, dy_dMt_hybrid=dyH, m_psi_share=[share_flat, share_log], evidence_before_cut=15 * abs(dyB) * 0.34 * 0.25, evidence=Bp)
ledger = {"B'": Bp, "A": [0.025, 0.039], "hybrid (axion, |kappa| < 0.01)": [0.0114, 0.0115], "hybrid (bino)": [0.0027, 0.0041]}

# ---- (1) FCC-hh: Bayes factor vs systematics
rows = []
for mvl in (2200.0, 3000.0):
    cs = np.exp(np.linspace(math.log(0.3), math.log(3), 7)); Rs = np.exp(np.linspace(math.log(0.0088), math.log(0.2), 7))
    yHs = np.array([ypt(math.sqrt(mvl * aG / c), mvl) for c in cs]); yBs = np.array([ypt(M5f(R * 1e-6), mvl, withY=True) for R in Rs])
    for syst in (0.01, 0.02, 0.03, 0.05, 0.08, 0.10):
        for truth in ("hybrid", "B'"):
            yobs = float(np.median(yHs if truth == "hybrid" else yBs))
            sm = math.hypot(yobs / 2 * syst, 0.0036)
            BF = float(np.mean(norm.pdf(yobs, yHs, sm)) / np.mean(norm.pdf(yobs, yBs, sm)))
            rows.append(dict(M_VL=mvl, syst=syst, truth=truth, sigma_y=sm, BF=BF))
print("(1) Bayes factor hybrid/B' vs single-production systematic (M_VL = 2.2 TeV | 3 TeV):")
for syst in (0.01, 0.02, 0.03, 0.05, 0.08, 0.10):
    r = {(x["M_VL"], x["truth"]): x for x in rows if x["syst"] == syst}
    print(f"     {syst:4.0%}: sigma(y') = {r[(2200.0, 'hybrid')]['sigma_y']:.4f}; hybrid true BF {r[(2200.0, 'hybrid')]['BF']:.3g} | {r[(3000.0, 'hybrid')]['BF']:.3g};"
          f" B' true BF {r[(2200.0, chr(66) + chr(39))]['BF']:.3g} | {r[(3000.0, chr(66) + chr(39))]['BF']:.3g}")
# systematic needed for posterior 10:1 either way, given the priors
pr = {"axion": ledger["hybrid (axion, |kappa| < 0.01)"][0] / np.mean(Bp), "bino": np.mean(ledger["hybrid (bino)"]) / np.mean(Bp)}
need = {}
for lab, p in pr.items():
    for mvl in (2200.0, 3000.0):
        ok_h = [x["syst"] for x in rows if x["M_VL"] == mvl and x["truth"] == "hybrid" and p * x["BF"] >= 10]
        ok_b = [x["syst"] for x in rows if x["M_VL"] == mvl and x["truth"] == "B'" and p * x["BF"] <= 0.1]
        need[f"{lab}, M_VL = {mvl / 1e3:.1f} TeV"] = dict(prior_odds=float(p), max_syst_hybrid_true=max(ok_h) if ok_h else None, max_syst_Bprime_true=max(ok_b) if ok_b else None)
        print(f"(1) prior hybrid({lab}):B' = {p:.2f}, M_VL = {mvl / 1e3:.1f} TeV: 10:1 for a true hybrid needs systematics <= "
              f"{max(ok_h) if ok_h else 'none in grid'}; 10:1 for a true B' needs <= {max(ok_b) if ok_b else 'none in grid'}")
res["fcc"] = dict(rows=rows, needed=need, priors=pr, source="extends Pass 12752 (delta y' = y'/2 delta sigma/sigma)")

# ---- (3) A vs hybrid + axion
ma = lambda f: 5.7e-6 * 1e12 / f * 1e6                                       # micro-eV
f_post = 9e11 * (3 / math.pi ** 2) ** (1 / 1.165)
disc = {"A": dict(m_a_ueV=230.0, f_a=2.5e10, VLQ="none required", neutrinos="two-N seesaw, m_bb 1.4-3.7 meV (NO)", theta_i="0.992 pi (tuned)"),
        "hybrid + axion": dict(m_a_ueV_post_no_strings=ma(f_post), m_a_ueV_post_strings=[40.0, 180.0], m_a_pre="any (f_a free)",
                               VLQ="Q + U at ~2 TeV, y' 0.43-0.46", neutrinos="not fixed", theta_i="generic")}
print(f"(3) axion mass: A {disc['A']['m_a_ueV']} ueV (f_a = mu0); hybrid post-inflation {ma(f_post):.0f} ueV without strings, 40-180 ueV with "
      f"2021-2025 string simulations, any value pre-inflation. Decisive: a TeV vectorlike quark (absent in A) and y' (hybrid only).")
res["A_vs_hybrid_axion"] = disc

# ---- (4) kappa from a bulk hypermultiplet
k4 = {}
for LR in (10, 12, 14):
    k4[str(LR)] = dict(bulk_brane_cubic=(math.pi * LR) ** -1.5, brane_field_quartic=4 * 4.1e16 / 1e17, lambda_suppression=(math.pi * LR) ** -0.5)
    print(f"(4) Lambda R = {LR}: bulk 54 -> kappa_eff = {k4[str(LR)]['bulk_brane_cubic']:.4f} c (needs <= 0.01: c <= {0.01 / k4[str(LR)]['bulk_brane_cubic']:.1f}); "
          f"brane 54 -> kappa_eff from tr S^4/M_* = {k4[str(LR)]['brane_field_quartic']:.2f} c; lambda (brane Sigma, bulk S) ~ {k4[str(LR)]['lambda_suppression']:.2f} c'")
res["kappa_bulk"] = k4
ledger["B'"] = Bp
res["ledger_W15"] = ledger
print("(ledger, W = 15 GeV) " + "; ".join(f"{k} {v[0]:.4f}-{v[1]:.4f}" for k, v in ledger.items()))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12908_ledger.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12908_ledger.json ({time.time() - T0:.0f} s)")
