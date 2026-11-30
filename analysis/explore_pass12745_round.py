"""Pass 12745 (Claude track).
 (1) Real DESI DR2 BAO (Cobaya bao_data: published mean + full covariance) + Pantheon+ (1701 SNe, STAT+SYS covariance, z_HD > 0.01,
     calibrators removed, absolute magnitude marginalised analytically), CMB-anchored as in Pass 12744 (CAMB r_d, r_s*, z*, theta*;
     early omega_m fixed).  LCDM, uncoupled thawing and B' grid.
 (2) CMB-lensing amplitude proxy: Limber C_L^phiphi ratio vs LCDM (same P(k) shape, n_eff = -1.5) from the coupled growth.
 (3) fsigma8(z) and mu_eff predictions for DESI Y5 / Euclid at the best B' points.
 (4) Pre-inflation A: theta_i for 100% DM at f_a = mu0, isocurvature bound on H_I, Higgs-inflection-at-mu0 toy.
 (5) Ternary FEC system case: what 0.9 dB buys on a GDDR7-class link (power or rate), stated assumptions.
Data files are read from the session scratchpad path given by env PASS12745_DATA (downloaded with curl from GitHub).
usage: PASS12745_DATA=<dir> py -3 analysis/explore_pass12745_round.py"""
import json, math, os, sys
import numpy as np
import camb
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve, brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
DD = os.environ["PASS12745_DATA"]
res = {}
c_km = 299792.458
ombh2, omch2, mnu = 0.02237, 0.1200, 0.06
omnu = mnu / 93.14; om_early = ombh2 + omch2 + omnu
omr_h2 = 2.469e-5 * (1 + 0.2271 * 2.046)

pars = camb.set_params(H0=67.4, ombh2=ombh2, omch2=omch2, mnu=mnu, omk=0, tau=0.054, As=2.1e-9, ns=0.965)
der = camb.get_results(pars).get_derived_params()
rd, rstar, zstar, thetastar = der["rdrag"], der["rstar"], der["zstar"], der["thetastar"] / 100
DMstar_target = rstar / thetastar

# --- data
bz, bv, bk = [], [], []
for line in open(os.path.join(DD, "desi_mean.txt")):
    if line.startswith("#") or not line.strip():
        continue
    z, v, k = line.split(); bz.append(float(z)); bv.append(float(v)); bk.append(k)
bv = np.array(bv); Cb = np.loadtxt(os.path.join(DD, "desi_cov.txt")); Cbi = np.linalg.inv(Cb)
cols = open(os.path.join(DD, "pp.dat")).readline().split()
raw = np.genfromtxt(os.path.join(DD, "pp.dat"), skip_header=1, usecols=(cols.index("zHD"), cols.index("zHEL"), cols.index("m_b_corr"),
                                                                        cols.index("IS_CALIBRATOR")))
covf = np.loadtxt(os.path.join(DD, "pp.cov"), skiprows=1)
n = int(round(math.sqrt(covf.size))); Cs = covf.reshape(n, n)
mask = (raw[:, 0] > 0.01) & (raw[:, 3] == 0)
zhd, zhel, mb = raw[mask, 0], raw[mask, 1], raw[mask, 2]
Csi = np.linalg.inv(Cs[np.ix_(mask, mask)]); e_sn = Csi.sum()
print(f"data: DESI DR2 {len(bv)} BAO numbers; Pantheon+ {mask.sum()} SNe (z > 0.01, no calibrators)")


def solve_model(lam, beta, f, Ob, Om, growth=False):
    def H2of(N, phi, dphi, V0, A):
        rb = 3 * Ob * math.exp(-3 * N); r1 = f * A * math.exp(-3 * N) * math.exp(beta * phi); r2 = (1 - f) * A * math.exp(-3 * N)
        V = V0 * math.exp(-lam * phi); return (rb + r1 + r2 + V) / (3 - dphi ** 2 / 2), rb, r1, r2, V
    def run(V0, A):
        def rhs(N, y):
            phi, dphi = y; H2, rb, r1, r2, V = H2of(N, phi, dphi, V0, A)
            dlnH = -0.5 * (rb + r1 + r2 + H2 * dphi ** 2) / H2
            return [dphi, -(3 + dlnH) * dphi - (-lam * V + beta * r1) / H2]
        return solve_ivp(rhs, (-7.2, 0.0), [0.0, 0.0], rtol=1e-9, atol=1e-11, dense_output=True)
    def eqs(p):
        V0, A = abs(p[0]), abs(p[1]); sol = run(V0, A); phi, dphi = sol.sol(0.0); H2, rb, r1, r2, _ = H2of(0.0, phi, dphi, V0, A)
        return [H2 - 1, (rb + r1 + r2) / (3 * H2) - Om]
    sp, info, ier, msg = fsolve(eqs, [3 * (1 - Om), 3 * (Om - Ob)], xtol=1e-12, full_output=True)
    if max(abs(x) for x in info["fvec"]) > 1e-7:
        raise RuntimeError("inner solve failed")
    V0, A = abs(sp[0]), abs(sp[1]); sol = run(V0, A)
    def Q(N):
        N = max(N, -7.2); phi, dphi = sol.sol(N); H2, rb, r1, r2, V = H2of(N, phi, dphi, V0, A)
        return H2, rb, r1, r2, -0.5 * (rb + r1 + r2 + H2 * dphi ** 2) / H2, dphi
    out = dict(A=A, Q=Q)
    if growth:
        def grhs(N, y):
            d1, dd1, d2, dd2, db, ddb = y; H2, rb, r1, r2, dlnH, dphi = Q(N); o1, o2, ob = r1 / (3 * H2), r2 / (3 * H2), rb / (3 * H2)
            src = o1 * d1 + o2 * d2 + ob * db
            return [dd1, -(2 + dlnH - beta * dphi) * dd1 + 1.5 * (src + 2 * beta ** 2 * o1 * d1), dd2, -(2 + dlnH) * dd2 + 1.5 * src,
                    ddb, -(2 + dlnH) * ddb + 1.5 * src]
        a0 = math.exp(-7.2)
        out["g"] = solve_ivp(grhs, (-7.2, 0.0), [a0] * 6, rtol=1e-9, atol=1e-14, dense_output=True)
    return out


def background(lam, beta, f, h, Om, growth=False):
    Ob = (ombh2 + omnu) / h ** 2; m = solve_model(lam, beta, f, Ob, Om, growth); A, Q = m["A"], m["Q"]
    Or = omr_h2 / h ** 2
    def E(z):
        N = -math.log(1 + z)
        return math.sqrt((Q(N)[0] if N >= -7.2 else (Ob + A / 3) * (1 + z) ** 3) + Or * (1 + z) ** 4)
    DH0 = c_km / (100 * h)
    zs = np.concatenate([np.linspace(0, 3, 601), np.geomspace(3.01, zstar, 800)])
    inv = np.array([1 / E(z) for z in zs]); cum = np.concatenate([[0], np.cumsum(0.5 * (inv[1:] + inv[:-1]) * np.diff(zs))])
    return dict(early_om=h ** 2 * (Ob + A / 3), DMstar=DH0 * cum[-1], DM=lambda z: DH0 * np.interp(z, zs, cum), DH=lambda z: DH0 / E(z),
                E=E, m=m, DH0=DH0, zs=zs, cum=cum)


def chi2s(b):
    pred = []
    for z, k in zip(bz, bk):
        if k == "DV_over_rs":
            pred.append((z * b["DM"](z) ** 2 * b["DH"](z)) ** (1 / 3) / rd)
        elif k == "DM_over_rs":
            pred.append(b["DM"](z) / rd)
        else:
            pred.append(b["DH"](z) / rd)
    r = np.array(pred) - bv; cb = float(r @ Cbi @ r)
    mu = 5 * np.log10((1 + zhel) * b["DM"](zhd) * 1e6 / 10)
    rr = mb - mu; a = rr @ Csi @ rr; bb = (Csi @ rr).sum(); cs = float(a - bb ** 2 / e_sn)
    return cb, cs


def anchored(lam, beta, f, growth=False):
    def resid(p):
        b = background(lam, beta, f, p[0], p[1]); return [b["early_om"] / om_early - 1, b["DMstar"] / DMstar_target - 1]
    (h, Om), info, ier, msg = fsolve(resid, [0.674, 0.315], xtol=1e-10, full_output=True)
    if max(abs(x) for x in info["fvec"]) > 1e-6:
        raise RuntimeError("anchor failed")
    b = background(lam, beta, f, h, Om, growth); cb, cs = chi2s(b)
    return dict(h=h, Om=Om, chi2_bao=cb, chi2_sn=cs, chi2=cb + cs), b


base, bL = anchored(1e-6, 0.0, 0.0, growth=True)
print(f"(1) LCDM: h {base['h']:.4f}, Om {base['Om']:.4f}, chi2 BAO {base['chi2_bao']:.2f} (13), SN {base['chi2_sn']:.1f} ({mask.sum()})")
rows = [dict(model="LCDM", lam=0, beta=0, f=0, **base)]
grid = [(l, 0.0, 0.0) for l in (0.5, 0.9)] + [(l, b, f) for f in (0.5, 0.8) for b in (0.04, 0.06, 0.08, 0.10) for l in (0.5, 0.9, 1.3)]
for lam, beta, f in grid:
    try:
        r, _ = anchored(lam, beta, f)
    except Exception as e:
        rows.append(dict(model="failed", lam=lam, beta=beta, f=f)); continue
    rows.append(dict(model="thawing" if beta == 0 else "B'", lam=lam, beta=beta, f=f, f_beta=f * beta, b2f=beta * beta * f, **r))
    print(f"(1) {rows[-1]['model']:8s} lam {lam} beta {beta} f {f}: h {r['h']:.4f} Om {r['Om']:.4f} | dBAO {r['chi2_bao']-base['chi2_bao']:+.2f} "
          f"dSN {r['chi2_sn']-base['chi2_sn']:+.2f} dTot {r['chi2']-base['chi2']:+.2f}", flush=True)
ok = [r for r in rows if r["model"] in ("B'", "thawing")]
best = min((r for r in ok if r["model"] == "B'"), key=lambda r: r["chi2"])
res["anchored_real"] = dict(rows=rows, best=best, data="DESI DR2 BAO mean+cov (Cobaya bao_data); Pantheon+ STAT+SYS",
                            camb=dict(rd=rd, rstar=rstar, zstar=zstar, thetastar=thetastar))
print(f"(1) best B': lam {best['lam']} beta {best['beta']} f {best['f']}: dBAO {best['chi2_bao']-base['chi2_bao']:+.2f}, "
      f"dSN {best['chi2_sn']-base['chi2_sn']:+.2f}, total {best['chi2']-base['chi2']:+.2f}")

# --- (2)(3) growth observables at the best point (and two neighbours)
def growth_obs(b, beta, f):
    g = b["m"]["g"]; Q = b["m"]["Q"]
    def dm(N):
        d1, dd1, d2, dd2, db, ddb = g.sol(N); H2, rb, r1, r2, *_ = Q(N); t = r1 + r2 + rb
        return (r1 * d1 + r2 * d2 + rb * db) / t, (r1 * dd1 + r2 * dd2 + rb * ddb) / t, t, r1 / t
    return dm
dmL = growth_obs(bL, 0, 0)
def lensing_ratio(b, dm, L=150):
    chis = b["DH0"]  # unit
    zg = np.linspace(0.01, 8, 400)
    def integrand(bb, d, z):
        chi = bb["DM"](z); chistar = bb["DMstar"]; N = -math.log(1 + z); dd, _, rho, _ = d(N); a = 1 / (1 + z)
        W = (chistar - chi) / (chistar * chi); src = rho * a ** 2 * dd * (100 * bb_h(bb)) ** 2  # rho in 3H0^2 units of each model
        return W ** 2 * src ** 2 * (L / chi) ** -1.5 / (bb["E"](z) * 100 * bb_h(bb))  # dchi = c dz / H
    I = lambda bb, d: np.trapezoid([integrand(bb, d, z) for z in zg], zg)
    return I(b, dm) / I(bL, dmL)
def bb_h(bb):
    return c_km / bb["DH0"] / 100
pred = []
for cand in sorted((r for r in ok if r["model"] == "B'"), key=lambda r: r["chi2"])[:3]:
    _, b = anchored(cand["lam"], cand["beta"], cand["f"], growth=True); dm = growth_obs(b, cand["beta"], cand["f"])
    d0, _, _, _ = dm(0.0); r0, _, _, _ = dmL(0.0)
    fs = []
    for z in (0.3, 0.5, 0.7, 0.9, 1.2, 1.5, 1.8):
        N = -math.log(1 + z); d, dd, _, x1 = dm(N); dr, ddr, _, _ = dmL(N)
        fs.append(dict(z=z, fs8_ratio=(dd * bb_h(b) ** 0) / ddr, mu_eff=1 + 2 * cand["beta"] ** 2 * x1 ** 2))
    sig = math.sqrt(sum(((x["fs8_ratio"] - 1) / 0.01) ** 2 for x in fs))
    lr = lensing_ratio(b, dm)
    pred.append(dict(lam=cand["lam"], beta=cand["beta"], f=cand["f"], dchi2=cand["chi2"] - base["chi2"], sigma8_ratio=d0 / r0, fs8=fs,
                     lensing_amp_ratio=lr, mu0=fs[0]["mu_eff"], significance_1pct_per_bin=sig))
    print(f"(2/3) B' lam {cand['lam']} beta {cand['beta']} f {cand['f']}: sigma8 x{d0/r0:.4f}, C_L^phiphi x{lr:.4f}, mu_eff(z=0.3) {fs[0]['mu_eff']:.4f}; "
          "fs8 ratios " + ", ".join(f"{x['z']}: {x['fs8_ratio']:.4f}" for x in fs) + f"; 1%/bin significance {sig:.1f} sigma", flush=True)
res["growth_predictions"] = dict(rows=pred, act_dr6_lensing="A_lens ~ 1.01 +- 0.02 (ACT DR6 + Planck lensing, approximate)",
                                 note="fsigma8 ratio at fixed early amplitude; Sigma = 1 (light sees standard Poisson); no DESI DR2 galaxy full-shape fsigma8 yet "
                                      "(DR2 Lya full-shape excluded fsigma8, 2607.27411)")

# --- (4) pre-inflation A
fa = 2.48e10
def F_anh(th): return math.log(math.e / (1 - th ** 2 / math.pi ** 2)) ** 1.167
def om(th): return 0.12 * (fa / 9e11) ** 1.165 * th ** 2 * F_anh(th)
th100 = brentq(lambda t: om(t) - 0.12, 0.5, math.pi - 1e-14)
Ps_max = 0.038 / 0.962 * 2.1e-9
HI_max = math.pi * th100 * fa * math.sqrt(Ps_max)
r_tensor = 2 * HI_max ** 2 / (math.pi ** 2 * (2.435e18) ** 2 * 2.1e-9)
lam_eff = 1e-5; V = lam_eff * fa ** 4 / 4; H_hig = math.sqrt(V / 3) / 2.435e18; eps_need = V / (24 * math.pi ** 2 * 2.1e-9 * 2.435e18 ** 4)
res["pre_inflation_A"] = dict(theta_100=th100, theta_over_pi=th100 / math.pi, tuning=(math.pi - th100) / math.pi, H_I_max_GeV=HI_max, r_tensor=r_tensor,
                              higgs_inflection=dict(lambda_eff=lam_eff, H_I_GeV=H_hig, epsilon_needed=eps_need),
                              verdict="pre-inflation A at 100% needs theta_i = 0.99 pi (tuning ~1e-2) and H_I < ~2e6 GeV (r ~ 1e-17); an inflection of the "
                                      "Higgs potential at mu0 would give H_I ~ 0.1 GeV but needs epsilon ~ 1e-32 -- no natural link; A's best escape costs ~1e-2")
print(f"(4) pre-inflation A: theta_i = {th100/math.pi:.4f} pi for 100%; H_I < {HI_max:.1e} GeV (r = {r_tensor:.0e}); Higgs inflection at mu0: H_I = {H_hig:.2f} GeV, "
      f"needs epsilon = {eps_need:.0e}")

# --- (5) ternary FEC system case (assumptions explicit)
pj_bit = 6.0; tx_frac = 0.3; bw_TBps = 1.5; gain_dB = 0.9
saving = 1 - 10 ** (-gain_dB / 10)
P_io = pj_bit * 1e-12 * bw_TBps * 8e12
rate_gain = 0.15 / 2.7
res["ternary_fec_case"] = dict(assumptions=dict(pJ_per_bit=pj_bit, driver_fraction=tx_frac, bandwidth_TBps=bw_TBps), io_power_W=P_io,
                               driver_power_saving_frac=saving, io_saving_W=P_io * tx_frac * saving, alt_rate_gain=rate_gain,
                               verdict="0.9 dB = 19% less launch power; on a 1.5 TB/s GDDR7-class GPU (~72 W I/O at 6 pJ/b, ~30% driver) that is ~4 W, before "
                                       "the costlier non-binary decoder; or ~5-6% more bandwidth at fixed power. Real but modest: not a product by itself")
print(f"(5) I/O {P_io:.0f} W; 0.9 dB saves {saving*100:.0f}% of launch power -> ~{P_io*tx_frac*saving:.1f} W, or ~{rate_gain*100:.1f}% more rate")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12745_round.json"), "w"), indent=1, default=float)
