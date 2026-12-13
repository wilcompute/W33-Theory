"""Pass 12930 (Claude track): tests of exact scale invariance (prescription II, where conjecture C vanishes), Passes 12924/12928/12929.
 (1) Minimal Higgs-dilaton inflates with the Higgs (xi_h ~ 1e3-1e4, Garcia-Bellido-Rubio-Shaposhnikov-Zenhausern 1107.2163): the Einstein-frame
     plateau is lambda M_P^4/(4 xi_h^2), so it needs lambda > 0 at mu ~ M_P/sqrt(xi_h) ~ 1e16-1e17 GeV. Measured top mass vs that requirement
     (two-loop SM running, Pass 12685 machinery, as in 12918).  (2) Size of prescription-II corrections at the electroweak scale.
 (3) Asimov forecast for the dark-energy discriminant of Pass 12929 (truth = CPL best fit; BAO and SN covariances scaled).
 (4)/(5) analytic, see PASS12930_ROUND.md; (5) numbers for completion A's PQ sector under prescription I.
usage: PASS12745_DATA=<dir> py -3 analysis/toe_pass12930_scaleinv.py   (~15 min)"""
import io, contextlib, json, math, os, runpy
import numpy as np
from scipy.optimize import brentq, minimize

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G3)
run = G3["G85"]["run"]
MP = 2.435e18

def lam_at(Mt, mu, a_s=0.1180):
    sol, Mt0 = run(Mt, a3=a_s)
    t = math.log(mu / Mt0)
    return float(sol.sol(min(t, sol.t[-1]))[4])

# ---- (1) Higgs-dilaton inflaton
rows = {}
for xi in (1e3, 5e3):
    mu = MP / math.sqrt(xi)
    r = {}
    for Mt in (172.56, 172.80):
        r[str(Mt)] = lam_at(Mt, mu)
    Mt_max = brentq(lambda m: lam_at(m, mu), 170.0, 172.5, xtol=1e-3)
    r["Mt_max_for_lambda_positive"] = Mt_max
    r["pull_toponium"] = (172.80 - Mt_max) / 0.26; r["pull_direct"] = (172.56 - Mt_max) / 0.31
    rows[f"xi_h={xi:.0e}, mu={mu:.1e}"] = r
    print(f"(1) xi_h {xi:.0e}: lambda(M_P/sqrt xi = {mu:.1e}) = {r['172.56']:+.4f} (direct M_t), {r['172.8']:+.4f} (toponium); "
          f"needs M_t < {Mt_max:.2f}: excluded at {r['pull_toponium']:.1f} sigma (toponium), {r['pull_direct']:.1f} sigma (direct)")
res["higgs_dilaton_inflaton"] = rows

# ---- (2) prescription-II corrections at the EW scale ~ (v/M_P)^2 and (v/chi0)^2 with chi0 ~ M_P/sqrt(xi_chi)
res["prescription_II_EW_corrections"] = dict(v_over_MP_sq=(246.0 / MP) ** 2, note="all non-renormalisable terms of the scale-invariant SM are suppressed by v^2/chi0^2 ~ 1e-32: no collider test")
print(f"(2) prescription-II corrections at the weak scale ~ (v/M_P)^2 = {(246 / MP) ** 2:.0e}")

# ---- (5) completion A's PQ sector under prescription I: |delta m^2| ~ |xi| (4 n_Q m_Q^4 - m_rho^4)/(32 pi^2 M_P^2), xi = 1/6
fa = 2.5e10
for y in (0.3, 1.0):
    mQ = y * fa / math.sqrt(2); d = (1 / 6) * 4 * 1 * mQ ** 4 / (32 * math.pi ** 2 * MP ** 2)
    res[f"A_grav_shift_y{y}"] = dict(delta_m2_over_mh2=d / 125.2 ** 2, gauge_two_loop_over_mh2_order=1e10)
    print(f"(5) A, one KSVZ quark, y = {y}: gravitational shift {d / 125.2 ** 2:.1e} m_h^2 (vs ~1e10 m_h^2 from QCD/gauge loops): prescription irrelevant for A")

# ---- (3) Asimov forecast
DD = os.environ["PASS12745_DATA"]
with contextlib.redirect_stdout(io.StringIO()):
    H = runpy.run_path(os.path.join(HERE, "toe_pass12929_hd_fit.py"))
chi2 = H["chi2"]; g = chi2.__globals__
cpl_best = json.load(open(os.path.join(ROOT, "data", "toe_pass12929_hd_fit.json")))["cpl"]["theta"]

def predict(th):  # model predictions (BAO vector, SN mu up to the marginalised offset) at CPL parameters
    wb, wc, h, w0, wa = th
    wm = wb + wc + g["omnu"]; v0 = h * h - wm - g["wr"]; zg = g["zg"]
    f = g["de_factor"]("cpl", [w0, wa], v0 / (h * h))
    Hz_ = 100 * np.sqrt(wm * (1 + zg) ** 3 + g["wr"] * (1 + zg) ** 4 + v0 * f)
    DC = g["cumulative_trapezoid"](g["c_km"] / Hz_, zg, initial=0)
    rd = g["k_rd"] * g["rs_int"](g["zdrag_fit"](wb, wm), wb, wm)
    bz = g["bz"]; DM = np.interp(bz, zg, DC); DH = g["c_km"] / np.interp(bz, zg, Hz_); DV = (bz * DM * DM * DH) ** (1 / 3)
    thb = np.array([DV[i] / rd if k == "DV_over_rs" else DM[i] / rd if k == "DM_over_rs" else DH[i] / rd for i, k in enumerate(g["bk"])])
    dl = (1 + g["zhel"]) * np.interp(g["zhd"], zg, DC); mu = 5 * np.log10(dl) + 25
    return thb, mu

orig = {k: g[k] for k in ("bv", "Cbi", "mb", "Csi", "Csi_sum", "e_sn")}
thb, mu = predict(cpl_best)
fc = {}
for lab, sb, ss in (("today's errors (Asimov check)", 1.0, 1.0), ("DESI DR3-like BAO (cov x0.6)", 0.6, 1.0),
                    ("final DESI + next-gen SN (BAO x0.4, SN x0.5)", 0.4, 0.5)):
    g["bv"] = thb; g["Cbi"] = orig["Cbi"] / sb; g["mb"] = mu + 19.25
    g["Csi"] = orig["Csi"] / ss; g["Csi_sum"] = g["Csi"].sum(1); g["e_sn"] = g["Csi"].sum()
    c_true = chi2("cpl", np.array(cpl_best))
    L = minimize(lambda t: chi2("lcdm", t), cpl_best[:3], method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-7, fatol=1e-5))
    Hb = min((minimize(lambda t: chi2("hd", list(t) + [x]), L.x, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-7, fatol=1e-5)).fun for x in (0.0, 0.007)))
    occam = 5.64 + 0.5 * math.log(1 / (sb * ss))  # Laplace Occam grows as posterior width shrinks (two extra parameters)
    d = Hb - c_true
    fc[lab] = dict(dchi2_lcdm=L.fun - c_true, dchi2_hd_bound=d, lnB_cpl_vs_hd=d / 2 - occam)
    print(f"(3) {lab:48s}: Asimov Delta chi2 vs LCDM {L.fun - c_true:5.1f}, vs bounded HD {d:5.1f}; ln B(CPL : HD) ~ {d / 2 - occam:+.1f}")
for k, v in orig.items():
    g[k] = v
res["asimov_forecast"] = fc
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12930_scaleinv.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12930_scaleinv.json")
