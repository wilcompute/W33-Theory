"""Pass 12929 (Claude track): does dark-energy data rule on how gravity regularises the SM?  (Follows Pass 12928.)
 The scale-invariant prescription (II, where conjecture C of Passes 12922-12924 vanishes) has one worked cosmology, Higgs-dilaton
 (1107.2163; Casas-Pauly-Rubio 1712.04956 Eqs. 39-42): thawing dark energy, 1+w(a) = (1+w0) F(Omega_DE(a))/F(Omega_DE0) >= 0, no phantom crossing,
 and its inflation sector forces 1+w0 <= 0.005-0.007 (Pass 12928). Fit against Planck 2018 distance priors (Chen-Huang-Wang 1808.05724),
 DESI DR2 BAO (13 points + cov, data/desi_dr2_13_*) and Pantheon+ (STAT+SYS, M marginalised, public release), same likelihood as Pass 12746.
 Models: LCDM; CPL (w0, wa) free; HD-thawing with 1+w0 free >= 0; HD with the inflation bound 1+w0 <= 0.007.
 Laplace evidences with flat priors w0 in [-2, 0], wa in [-3, 2] (CPL), 1+w0 in [0, 1] (HD free).
usage: PASS12745_DATA=<dir with desi_mean.txt, desi_cov.txt, pp.dat, pp.cov> py -3 analysis/toe_pass12929_hd_fit.py   (~5 min)"""
import json, math, os
import numpy as np
import camb
from scipy.integrate import quad, cumulative_trapezoid
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); DD = os.environ["PASS12745_DATA"]
c_km = 299792.458; og = 2.469e-5; onu_r = og * 0.2271 * 2.046; omnu = 0.06 / 93.14; wr = og + onu_r
bz, bv, bk = [], [], []
for line in open(os.path.join(DD, "desi_mean.txt")):
    if line.startswith("#") or not line.strip():
        continue
    z, v, k = line.split(); bz.append(float(z)); bv.append(float(v)); bk.append(k)
bz = np.array(bz); bv = np.array(bv); Cbi = np.linalg.inv(np.loadtxt(os.path.join(DD, "desi_cov.txt")))
cols = open(os.path.join(DD, "pp.dat")).readline().split()
raw = np.genfromtxt(os.path.join(DD, "pp.dat"), skip_header=1, usecols=(cols.index("zHD"), cols.index("zHEL"), cols.index("m_b_corr"), cols.index("IS_CALIBRATOR")))
covf = np.loadtxt(os.path.join(DD, "pp.cov"), skiprows=1); n = int(round(math.sqrt(covf.size))); Cs = covf.reshape(n, n)
mask = (raw[:, 0] > 0.01) & (raw[:, 3] == 0); zhd, zhel, mb = raw[mask, 0], raw[mask, 1], raw[mask, 2]
Csi = np.linalg.inv(Cs[np.ix_(mask, mask)]); e_sn = Csi.sum(); Csi_sum = Csi.sum(1)
dp_mean = np.array([1.7502, 301.471, 0.02236]); dp_sig = np.array([0.0046, 0.0895, 0.00015])
corr = np.array([[1, 0.46, -0.66], [0.46, 1, -0.33], [-0.66, -0.33, 1]]); dp_Ci = np.linalg.inv(corr * np.outer(dp_sig, dp_sig))

def zstar_fit(wb, wm):
    g1 = 0.0783 * wb ** -0.238 / (1 + 39.5 * wb ** 0.763); g2 = 0.560 / (1 + 21.1 * wb ** 1.81)
    return 1048 * (1 + 0.00124 * wb ** -0.738) * (1 + g1 * wm ** g2)
def zdrag_fit(wb, wm):
    b1 = 0.313 * wm ** -0.419 * (1 + 0.607 * wm ** 0.674); b2 = 0.238 * wm ** 0.223
    return 1291 * wm ** 0.251 / (1 + 0.659 * wm ** 0.828) * (1 + b1 * wb ** b2)
def rs_int(z, wb, wm):
    Rb = 3 * wb / (4 * og)
    f = lambda a: c_km / math.sqrt(3 * (1 + Rb * a)) / (a * a * 100 * math.sqrt(wm / a ** 3 + wr / a ** 4))
    return quad(f, 1e-8, 1 / (1 + z), limit=200)[0]
p = camb.set_params(H0=67.4, ombh2=0.02237, omch2=0.1200, mnu=0.06, tau=0.054, As=2.1e-9, ns=0.965)
der = camb.get_results(p).get_derived_params(); wm_f = 0.02237 + 0.1200 + omnu
k_rd = der["rdrag"] / rs_int(zdrag_fit(0.02237, wm_f), 0.02237, wm_f)
k_rs = der["rstar"] / rs_int(zstar_fit(0.02237, wm_f), 0.02237, wm_f)

zg = np.concatenate([np.linspace(0, 3, 601), np.geomspace(3.005, 1200, 500)])
ag = 1 / (1 + zg)
Fhd = lambda Om: (1 / np.sqrt(Om) - (1 - Om) / Om * np.arctanh(np.sqrt(Om))) ** 2

def de_factor(model, pars, Om0):
    if model == "lcdm":
        return np.ones_like(zg)
    if model == "cpl":
        w0, wa = pars
        return ag ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - ag))
    opw0 = pars[0]  # HD thawing: 1+w(a) = opw0 F(Om(a))/F(Om0), Om(a) = 1/(1 + Delta0 a^-3)
    D0 = (1 - Om0) / Om0
    Om = 1 / (1 + D0 * ag ** -3)
    opw = opw0 * Fhd(Om) / Fhd(Om0)
    integ = cumulative_trapezoid(3 * opw / ag * (-1), ag, initial=0)  # = int_a^1 3(1+w)/a' da' (ag runs 1 -> 0)
    return np.exp(integ)  # rho_DE(a)/rho_DE0; sign fixed after the non-phantom CPL control disagreed (first run had exp(-integ))

def chi2(model, th):
    wb, wc, h = th[:3]; pars = th[3:]
    if not (0.018 < wb < 0.027 and 0.08 < wc < 0.16 and 0.55 < h < 0.85):
        return 1e10
    if model == "cpl" and (pars[0] + pars[1] >= 0 or not (-2 < pars[0] < 0.5 and -3 < pars[1] < 2)):
        return 1e10
    if model == "hd" and not (0 <= pars[0] < 1):
        return 1e10
    wm = wb + wc + omnu; v0 = h * h - wm - wr
    if v0 <= 0:
        return 1e10
    f = de_factor(model, pars, v0 / (h * h))
    H = 100 * np.sqrt(wm * (1 + zg) ** 3 + wr * (1 + zg) ** 4 + v0 * f)
    DC = cumulative_trapezoid(c_km / H, zg, initial=0)
    zs = zstar_fit(wb, wm); zd = zdrag_fit(wb, wm)
    rs = k_rs * rs_int(zs, wb, wm); rd = k_rd * rs_int(zd, wb, wm)
    DMs = np.interp(zs, zg, DC)
    R = math.sqrt(wm) * 100 * DMs / c_km; lA = math.pi * DMs / rs
    d = np.array([R, lA, wb]) - dp_mean; c2 = d @ dp_Ci @ d
    DM = np.interp(bz, zg, DC); Hz = np.interp(bz, zg, H); DH = c_km / Hz; DV = (bz * DM * DM * DH) ** (1 / 3)
    th_b = np.array([DV[i] / rd if k == "DV_over_rs" else DM[i] / rd if k == "DM_over_rs" else DH[i] / rd for i, k in enumerate(bk)])
    db = th_b - bv; c2 += db @ Cbi @ db
    dl = (1 + zhel) * np.interp(zhd, zg, DC); mu = 5 * np.log10(dl) + 25; r = mb - mu
    c2 += r @ Csi @ r - (r @ Csi_sum) ** 2 / e_sn
    return c2

def fit(model, starts):
    best = None
    for s in starts:
        o = minimize(lambda t: chi2(model, t), s, method="Nelder-Mead", options=dict(maxiter=6000, xatol=1e-6, fatol=1e-4))
        if best is None or o.fun < best.fun:
            best = o
    return best

def laplace_logZ(model, th, prior_vol):
    k = len(th); h = np.array([2e-5, 2e-4, 5e-4] + [5e-3] * (k - 3)); Hm = np.zeros((k, k)); f0 = chi2(model, th)
    for i in range(k):
        for j in range(i, k):
            ei = np.eye(k)[i] * h[i]; ej = np.eye(k)[j] * h[j]
            v = (chi2(model, th + ei + ej) - chi2(model, th + ei - ej) - chi2(model, th - ei + ej) + chi2(model, th - ei - ej)) / (4 * h[i] * h[j])
            Hm[i, j] = Hm[j, i] = 0.5 * v
    sign, logdet = np.linalg.slogdet(Hm)
    return -0.5 * f0 + 0.5 * k * math.log(2 * math.pi) - 0.5 * logdet - math.log(prior_vol), sign

base = [0.02237, 0.120, 0.675]
res = {}
L = fit("lcdm", [base]); res["lcdm"] = dict(chi2=L.fun, theta=list(L.x))
C = fit("cpl", [base + [-0.8, -0.7], base + [-0.95, -0.2], base + [-0.7, -1.0]]); res["cpl"] = dict(chi2=C.fun, theta=list(C.x))
Hf = fit("hd", [base + [0.01], base + [0.1], base + [0.3]]); res["hd_free"] = dict(chi2=Hf.fun, theta=list(Hf.x))
# HD with the inflation bound 1+w0 <= 0.007 (Pass 12928): refit the other parameters at fixed 1+w0 on the bound interval
def fit_fixed(x):
    return minimize(lambda t: chi2("hd", list(t) + [x]), L.x, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-7, fatol=1e-5))
prof = {x: fit_fixed(x).fun for x in (0.0, 0.0035, 0.007)}
res["hd_bound"] = dict(chi2=min(prof.values()), profile={str(k): v for k, v in prof.items()})
res["hd_free"]["tension_with_inflation_bound_dchi2"] = res["hd_bound"]["chi2"] - res["hd_free"]["chi2"]
for k, v in res.items():
    print(f"{k:9s} chi2 = {v['chi2']:.2f}" + (f"  theta = {np.round(v['theta'], 4).tolist()}" if 'theta' in v else ""))
dC = res["lcdm"]["chi2"] - res["cpl"]["chi2"]; dH = res["lcdm"]["chi2"] - res["hd_free"]["chi2"]
from scipy.stats import chi2 as CH
sig = lambda d, k: math.sqrt(CH.isf(CH.sf(d, k), 1)) if d > 0 else 0.0
res["delta_chi2"] = dict(cpl_vs_lcdm=dC, hd_free_vs_lcdm=dH, cpl_vs_hd_bound=res["hd_bound"]["chi2"] - res["cpl"]["chi2"],
                         sigma_cpl_vs_lcdm=sig(dC, 2), sigma_hdfree_vs_lcdm=sig(dH, 1))
pv = 0.009 * 0.08 * 0.30
zL, _ = laplace_logZ("lcdm", np.array(L.x), pv)
zC, sC = laplace_logZ("cpl", np.array(C.x), pv * 2.0 * 5.0)
occam = (res["lcdm"]["chi2"] - res["cpl"]["chi2"]) / 2 - (zC - zL)
dB = res["hd_bound"]["chi2"] - res["cpl"]["chi2"]
res["log_bayes"] = dict(cpl_vs_lcdm=zC - zL, cpl_vs_hd_bound=dB / 2 - occam, occam_cpl=occam, hessian_sign_cpl=sC,
                        dchi2_needed_for_lnB_2p3_vs_hd_bound=2 * (2.3 + occam))
print(f"HD bounded chi2 {res['hd_bound']['chi2']:.2f}; ln B(CPL : HD-bounded) = {dB / 2 - occam:.2f}; Occam {occam:.2f}; "
      f"decisive (ln B = 2.3) needs Delta chi2 >= {2 * (2.3 + occam):.1f}")
print(f"Delta chi2: CPL {dC:.2f} ({res['delta_chi2']['sigma_cpl_vs_lcdm']:.1f} sigma), HD-free {dH:.2f} ({res['delta_chi2']['sigma_hdfree_vs_lcdm']:.1f} sigma); "
      f"ln B(CPL : LCDM ~ HD-bounded) = {zC - zL:.2f}")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12929_hd_fit.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12929_hd_fit.json")
