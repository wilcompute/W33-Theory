"""Pass 12746 (2)+(4): fast likelihood + MCMC for LCDM vs B'.
Likelihood: Planck 2018 distance priors (Chen-Huang-Wang 1808.05724: R = 1.7502 +- 0.0046, l_A = 301.471 +- 0.0895, omega_b = 0.02236 +-
0.00015; correlations R-lA 0.46, R-wb -0.66, lA-wb -0.33; n_s marginalised by dropping its row) + DESI DR2 BAO (mean + cov) + Pantheon+
(STAT+SYS, M marginalised).  Parametrisation by early physical densities: omega_b, omega_c (early), v0 (vacuum term, h derived from
flatness), plus f, beta, lambda for B'.  r_s(z*), r_d from Hu-Sugiyama / Eisenstein-Hu fits, calibrated to CAMB at the fiducial point.
B' field: phi(N = -7.5) = 0, phi' = 0 (radiation included in the ODE).  emcee posteriors, best fits, AIC/BIC and a Laplace evidence ratio.
usage: PASS12745_DATA=<dir> py -3 analysis/explore_pass12746_mcmc.py"""
import json, math, os, time
import numpy as np
import emcee, camb
from scipy.integrate import solve_ivp, quad
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); DD = os.environ["PASS12745_DATA"]
c_km = 299792.458; og = 2.469e-5; onu_r = og * 0.2271 * 2.046; mnu = 0.06; omnu = mnu / 93.14
# --- data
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


# --- sound horizons (fits) calibrated to CAMB
def zstar_fit(wb, wm):
    g1 = 0.0783 * wb ** -0.238 / (1 + 39.5 * wb ** 0.763); g2 = 0.560 / (1 + 21.1 * wb ** 1.81)
    return 1048 * (1 + 0.00124 * wb ** -0.738) * (1 + g1 * wm ** g2)
def zdrag_fit(wb, wm):
    b1 = 0.313 * wm ** -0.419 * (1 + 0.607 * wm ** 0.674); b2 = 0.238 * wm ** 0.223
    return 1291 * wm ** 0.251 / (1 + 0.659 * wm ** 0.828) * (1 + b1 * wb ** b2)
def rs_int(z, wb, wm):
    Rb = 3 * wb / (4 * og)
    f = lambda a: c_km / math.sqrt(3 * (1 + Rb * a)) / (a * a * 100 * math.sqrt(wm / a ** 3 + (og + onu_r) / a ** 4))
    return quad(f, 1e-8, 1 / (1 + z), limit=200)[0]
p = camb.set_params(H0=67.4, ombh2=0.02237, omch2=0.1200, mnu=mnu, tau=0.054, As=2.1e-9, ns=0.965)
der = camb.get_results(p).get_derived_params()
wm_f = 0.02237 + 0.1200 + omnu
k_rd = der["rdrag"] / rs_int(zdrag_fit(0.02237, wm_f), 0.02237, wm_f)
k_rs = der["rstar"] / rs_int(zstar_fit(0.02237, wm_f), 0.02237, wm_f)
print(f"calibration: r_d x{k_rd:.4f}, r_s* x{k_rs:.4f} (CAMB r_d {der['rdrag']:.2f}, r_s* {der['rstar']:.2f})", flush=True)

zgrid = np.concatenate([np.linspace(0, 3, 301), np.geomspace(3.01, 1800, 400)])
Ngrid = -np.log1p(zgrid)
def background(wb, wc, v0, f=0.0, beta=0.0, lam=0.0):
    wm_b = wb + omnu; wr = og + onu_r
    if beta == 0 and lam == 0:
        H2 = (wm_b + wc) * np.exp(-3 * Ngrid) + wr * np.exp(-4 * Ngrid) + v0
    else:
        def rhs(N, y):
            phi, dphi = y
            rb = 3 * wm_b * math.exp(-3 * N); r1 = 3 * f * wc * math.exp(-3 * N) * math.exp(beta * phi); r2 = 3 * (1 - f) * wc * math.exp(-3 * N)
            rr = 3 * wr * math.exp(-4 * N); V = 3 * v0 * math.exp(-lam * phi)
            H2 = (rb + r1 + r2 + rr + V) / (3 - dphi * dphi / 2)
            dlnH = -(rb + r1 + r2 + 4 / 3 * rr + H2 * dphi * dphi) / (2 * H2)
            return [dphi, -(3 + dlnH) * dphi - (-lam * V + beta * r1) / H2]
        s = solve_ivp(rhs, (-7.6, 0.0), [0.0, 0.0], rtol=1e-7, atol=1e-10, dense_output=True)
        phi, dphi = s.sol(Ngrid)
        rb = 3 * wm_b * np.exp(-3 * Ngrid); r1 = 3 * f * wc * np.exp(-3 * Ngrid + beta * phi); r2 = 3 * (1 - f) * wc * np.exp(-3 * Ngrid)
        rr = 3 * wr * np.exp(-4 * Ngrid); V = 3 * v0 * np.exp(-lam * phi)
        H2 = (rb + r1 + r2 + rr + V) / (3 - dphi ** 2 / 2) / 3 * 3 / 3  # = sum/3 /(1 - dphi^2/6)
        H2 = (rb + r1 + r2 + rr + V) / 3 / (1 - dphi ** 2 / 6)
    E = 100 * np.sqrt(H2)   # km/s/Mpc
    h = E[0] / 100
    inv = c_km / E; cum = np.concatenate([[0], np.cumsum(0.5 * (inv[1:] + inv[:-1]) * np.diff(zgrid))])
    return h, E, cum


def chi2_all(th, model="LCDM"):
    if model == "LCDM":
        wb, wc, v0 = th; f = beta = lam = 0.0
    else:
        wb, wc, v0, f, beta, lam = th
    try:
        h, E, cum = background(wb, wc, v0, f, beta, lam)
    except Exception:
        return np.inf, None
    if not np.all(np.isfinite(E)):
        return np.inf, None
    wm = wb + wc + omnu
    zs = zstar_fit(wb, wm); zd = zdrag_fit(wb, wm)
    rs = k_rs * rs_int(zs, wb, wm); rd = k_rd * rs_int(zd, wb, wm)
    # D_M(z*): grid to 1800 then analytic tail back to z*: z* < 1800 so interpolate
    DMs = np.interp(zs, zgrid, cum)
    R = math.sqrt(wm) * 100 * DMs / c_km; lA = math.pi * DMs / rs
    dv = np.array([R, lA, wb]) - dp_mean; c_cmb = float(dv @ dp_Ci @ dv)
    DM = np.interp(bz, zgrid, cum); DH = c_km / np.interp(bz, zgrid, E)
    pred = np.where(np.array(bk) == "DV_over_rs", (bz * DM ** 2 * DH) ** (1 / 3), np.where(np.array(bk) == "DM_over_rs", DM, DH)) / rd
    r = pred - bv; c_bao = float(r @ Cbi @ r)
    mu = 5 * np.log10((1 + zhel) * np.interp(zhd, zgrid, cum) * 1e5)
    rr = mb - mu; a = rr @ Csi @ rr; bb = Csi_sum @ rr; c_sn = float(a - bb * bb / e_sn)
    return c_cmb + c_bao + c_sn, dict(h=h, Om_today=None, cmb=c_cmb, bao=c_bao, sn=c_sn, rd=rd)


bounds = {"LCDM": [(0.020, 0.025), (0.10, 0.14), (0.2, 0.5)], "B'": [(0.020, 0.025), (0.10, 0.14), (0.2, 0.5), (0.2, 1.0), (0.0, 0.3), (0.0, 2.0)]}
def lnp(th, model):
    for x, (lo, hi) in zip(th, bounds[model]):
        if not lo <= x <= hi:
            return -np.inf
    c, _ = chi2_all(th, model)
    return -0.5 * c if np.isfinite(c) else -np.inf

t0 = time.time(); c_test, info = chi2_all([0.02237, 0.1200, 0.31], "LCDM")
print(f"test LCDM: chi2 {c_test:.2f} {info} ({time.time()-t0:.3f} s)", flush=True)
t0 = time.time(); c_test, info = chi2_all([0.02237, 0.1200, 0.31, 0.5, 0.10, 0.9], "B'")
print(f"test B': chi2 {c_test:.2f} ({time.time()-t0:.3f} s)", flush=True)

out = {}
rng = np.random.default_rng(12746)
for model, start, nw, ns in (("LCDM", [0.02237, 0.1195, 0.31], 16, 700), ("B'", [0.02237, 0.1195, 0.31, 0.6, 0.08, 0.9], 24, 1100)):
    # best fit first
    res = minimize(lambda t: -2 * lnp(t, model), start, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-6, fatol=1e-4))
    best = res.x; cbest, info = chi2_all(best, model)
    p0 = best + 1e-4 * rng.normal(size=(nw, len(best))) * np.array([1, 10, 10, 100, 100, 100][:len(best)])
    p0 = np.array([np.clip(q, [b[0] + 1e-6 for b in bounds[model]], [b[1] - 1e-6 for b in bounds[model]]) for q in p0])
    S = emcee.EnsembleSampler(nw, len(best), lnp, args=(model,))
    S.run_mcmc(p0, ns, progress=False)
    ch = S.get_chain(discard=ns // 3, thin=5, flat=True); lp = S.get_log_prob(discard=ns // 3, thin=5, flat=True)
    if lp.max() > -0.5 * cbest:
        best = ch[lp.argmax()]; cbest, info = chi2_all(best, model)
    Sig = np.cov(ch.T)
    entry = dict(best=best.tolist(), chi2=cbest, parts=info, mean=ch.mean(0).tolist(), std=ch.std(0).tolist(), acc=float(np.mean(S.acceptance_fraction)),
                 logdet_cov=float(np.linalg.slogdet(2 * math.pi * Sig)[1]), n=len(ch))
    if model == "B'":
        fb = ch[:, 3] * ch[:, 4]; b2f = ch[:, 4] ** 2 * ch[:, 3]
        entry["f_beta"] = dict(mean=float(fb.mean()), lo=float(np.percentile(fb, 2.5)), hi=float(np.percentile(fb, 97.5)))
        entry["beta2_f"] = dict(mean=float(b2f.mean()), hi95=float(np.percentile(b2f, 95)))
        entry["beta_hist"] = np.histogram(ch[:, 4], bins=12, range=(0, 0.3))[0].tolist()
        entry["P_beta_gt_0p02"] = float(np.mean(ch[:, 4] > 0.02))
    out[model] = entry
    print(f"{model}: best chi2 {cbest:.2f} parts {info}; mean {np.round(ch.mean(0), 4)}, std {np.round(ch.std(0), 4)}; acc {entry['acc']:.2f}", flush=True)
    if model == "B'":
        print(f"  f*beta 95%: [{entry['f_beta']['lo']:.3f}, {entry['f_beta']['hi']:.3f}], beta^2 f 95% upper {entry['beta2_f']['hi95']:.4f}, P(beta > 0.02) {entry['P_beta_gt_0p02']:.3f}", flush=True)
d = out["LCDM"]["chi2"] - out["B'"]["chi2"]
Ntot = 3 + len(bv) + int(mask.sum())
aic = d - 2 * 3; bic = d - 3 * math.log(Ntot)
vol = 0.8 * 0.3 * 2.0
lnB = 0.5 * d + 0.5 * (out["B'"]["logdet_cov"] - out["LCDM"]["logdet_cov"]) - math.log(vol)
out["comparison"] = dict(dchi2=d, dAIC=aic, dBIC=bic, ln_bayes_laplace=lnB, prior_volume_extra=vol,
                         note="Laplace evidence from MCMC covariance; posteriors are non-Gaussian (f-beta-lambda degeneracy), treat as rough")
print(f"comparison: Delta chi2 = {d:.2f}, Delta AIC (pos favours B') = {aic:.2f}, Delta BIC = {bic:.2f}, ln B (Laplace) = {lnB:.2f}")
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12746_mcmc.json"), "w"), indent=1, default=float)
