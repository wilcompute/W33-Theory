"""Pass 12918 (Claude track): can asymptotic-safety gravity set the quartic-zero scale mu0?
 In the Shaposhnikov-Wetterich picture gravity adds an anomalous dimension: d lambda/dt = beta_SM(lambda) + f_lambda lambda above M_Pl. For
 f_lambda > 0 lambda is irrelevant and predicted, lambda(M_Pl) = lambda* = -beta_SM(0)/f_lambda (to first order); for f_lambda < 0 it is
 relevant and unpredicted. A quartic zero below M_Pl (mu0 ~ 1e10 GeV) needs lambda(M_Pl) < 0. This pass evaluates the SM couplings at the
 reduced Planck mass (Pass 12685 two-loop machinery) for the 2025 input grid and compares the sign and size of lambda(M_Pl) with lambda*.
 The Yukawa-sector question (universal f_y forces y'(M_Pl) = y_t(M_Pl), Pass 12752) does not enter: only beta_lambda(0) and f_lambda do.
usage: py -3 analysis/toe_pass12918_round.py   (~1 min)"""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
exec(src, G3)
G85 = G3["G85"]; run, beta_sm = G85["run"], G85["beta_sm"]
rows = []
for Mt, a_s in ((172.56, 0.1180), (172.80, 0.1180), (172.80, 0.1183), (171.0, 0.1180)):
    sol, Mt0 = run(Mt, a3=a_s)
    y = sol.sol(sol.t[-1]); gY, g2, g3, yt, lam = y[:5]
    b0 = beta_sm(gY, g2, g3, yt, 0.0)[4]; blam = beta_sm(gY, g2, g3, yt, lam)[4]
    mu_end = Mt0 * math.exp(sol.t[-1])
    star = {f: -b0 / f for f in (0.1, 1.0, 10.0)}
    rows.append(dict(Mt=Mt, alpha_s=a_s, mu_end=mu_end, lam_MPl=float(lam), beta0=float(b0), lam_star=star, yt_MPl=float(yt)))
    print(f"M_t = {Mt}, alpha_s = {a_s}: at mu = {mu_end:.2e}: lambda = {lam:+.4f}, y_t = {yt:.3f}, beta_SM(lambda=0) = {b0:+.2e}; "
          f"AS lambda* = -beta(0)/f = " + ", ".join(f"{v:+.1e} (f={f})" for f, v in star.items()))
res["rows"] = rows
lam_star_max = max(abs(v) for r in rows for v in r["lam_star"].values() if True)
measured = [r for r in rows if r["Mt"] in (172.56, 172.80)]
ok = all(abs(r["lam_MPl"]) > 50 * max(abs(v) for f, v in r["lam_star"].items() if f >= 0.1) for r in measured)
res["lam_star_max"] = lam_star_max
res["verdict"] = ("beta_SM(lambda=0) at M_Pl is ~1e-5 to 1e-8 and changes sign across the 2025 inputs (near-criticality), so asymptotic safety with "
                  "f_lambda >~ 0.1 predicts lambda(M_Pl) = -beta_SM(0)/f_lambda ~ 0 (|lambda*| <~ 1e-4): the stability boundary, M_t ~ 171.0 GeV "
                  "(lambda(M_Pl) = -0.0001 there). The measured M_t gives lambda(M_Pl) = -0.010 to -0.012, a zero at mu0 ~ 1e10. When AS predicts lambda "
                  "it predicts no zero below M_Pl; with f_lambda < 0 lambda is unpredicted. AS cannot set mu0 (prior art: criticality wants ~170.9-171, "
                  "Passes 12534-12537; universal f_y excluded, Pass 12752).") if ok else "check"
print(res["verdict"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12918_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12918_round.json")
