"""Pass 12749 (1)+(2): joint MCMC (copy of Pass 12747) with a coupling that switches on late, beta(a) = beta S(a), S = logistic in ln a at z_t (width 0.15),
and an optional initial field velocity.  Original header follows.
Pass 12747 (1)-(3): joint MCMC with CMB lensing inside every step; LCDM vs w0wa vs B'; convergence diagnostics.
Likelihood = Planck 2018 distance priors (R, l_A, omega_b) + DESI DR2 BAO + Pantheon+ (Pass 12746 machinery) + ACT DR6 + Planck lensing
amplitude.  Lensing: the Pass 12746 amplitude scan of act_dr6_lenslike (actplanck_baseline) relative to CAMB at the reference LCDM
(h = 0.6752, omega_c = 0.12) is fitted by a parabola in A; for each sample A = I_Limber(model)/I_Limber(ref) x (omega_c/0.12)^p with
p calibrated against CAMB (theta*-fixed omega_c variations).  Growth ODE solved together with the background (coupled for B').
usage: PASS12745_DATA=<dir> py -3 analysis/explore_pass12747_joint.py <LCDM|w0wa|Bprime|Bsigned> <nsteps>"""
import json, math, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12746_mcmc.py"), encoding="utf-8").read().split("bounds = {")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12746_mcmc.py"), "__name__": "x"}
exec(src, G)
for k in ("np", "math", "camb", "emcee", "solve_ivp"):
    globals()[k] = G[k]
zgrid, Ngrid, c_km, og, onu_r, omnu = G["zgrid"], G["Ngrid"], G["c_km"], G["og"], G["onu_r"], G["omnu"]
MODEL = sys.argv[1]; NSTEP = int(sys.argv[2])

# lensing parabola from Pass 12746
L46 = json.load(open(os.path.join(ROOT, "data", "explore_pass12746_lensing.json")))
As_ = np.array([a["A"] for a in L46["amplitude_scan"]]); dc = np.array([a["dchi2"] for a in L46["amplitude_scan"]])
pc = np.polyfit(As_, dc, 2); A0 = -pc[1] / (2 * pc[0]); sigA = 1 / math.sqrt(pc[0]); cmin = np.polyval(pc, A0)
lens_chi2 = lambda A: ((A - A0) / sigA) ** 2
print(f"lensing amplitude likelihood: A0 = {A0:.4f} +- {sigA:.4f} (relative to CAMB reference)", flush=True)


def solve(wb, wc, v0, model, f=0.0, beta=0.0, lam=0.0, w0=-1.0, wa=0.0, zt=None, dphi0=0.0, width=0.15):
    lnat = -math.log(1 + zt) if zt is not None else None
    Sf = (lambda N: 1.0 / (1.0 + math.exp(max(-60.0, min(60.0, -(N - lnat) / width))))) if zt is not None else (lambda N: 1.0)
    wm_b = wb + omnu; wr = og + onu_r
    def dens(N, chi):
        a = math.exp(N)
        rb = 3 * wm_b / a ** 3; r1 = 3 * f * wc / a ** 3 * math.exp(chi); r2 = 3 * (1 - f) * wc / a ** 3; rr = 3 * wr / a ** 4
        if model == "w0wa":
            V = 3 * v0 * a ** (-3 * (1 + w0 + wa)) * math.exp(-3 * wa * (1 - a))
        else:
            V = 3 * v0 * math.exp(-lam * phi_now[0])
        return rb, r1, r2, rr, V
    phi_now = [0.0]
    def rhs(N, y):
        phi, dphi, chi, d1, dd1, d2, dd2 = y
        phi_now[0] = phi; bN = beta * Sf(N)
        rb, r1, r2, rr, V = dens(N, chi)
        if model == "w0wa":
            a = math.exp(N); w = w0 + wa * (1 - a); H2 = (rb + r1 + r2 + rr + V) / 3
            dlnH = -((rb + r1 + r2) + 4 / 3 * rr + (1 + w) * V) / (2 * H2)   # H2 = sum/3
            ddphi = 0.0
        else:
            H2 = (rb + r1 + r2 + rr + V) / (3 - dphi * dphi / 2)
            dlnH = -(rb + r1 + r2 + 4 / 3 * rr + H2 * dphi * dphi) / (2 * H2)
            ddphi = -(3 + dlnH) * dphi - (-lam * V + bN * r1) / H2
        Ht = (rb + r1 + r2 + rr + V) / (3 - dphi * dphi / 2) * 3 if model != "w0wa" else (rb + r1 + r2 + rr + V)
        o1, o2 = r1 / Ht, (r2 + rb) / Ht  # density fractions (3H^2 units)
        src = o1 * d1 + o2 * d2
        return [dphi, ddphi, bN * dphi, dd1, -(2 + dlnH - bN * dphi) * dd1 + 1.5 * (src + 2 * bN * bN * o1 * d1),
                dd2, -(2 + dlnH) * dd2 + 1.5 * src]
    a0 = math.exp(-7.6)
    s = solve_ivp(rhs, (-7.6, 0.0), [0, dphi0, 0, a0, a0, a0, a0], rtol=1e-7, atol=1e-12, dense_output=True)
    Y = s.sol(Ngrid); phi, dphi = Y[0], Y[1]
    a = np.exp(Ngrid)
    rb = 3 * wm_b / a ** 3; r1 = 3 * f * wc / a ** 3 * np.exp(Y[2]); r2 = 3 * (1 - f) * wc / a ** 3; rr = 3 * wr / a ** 4
    V = 3 * v0 * (a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a)) if model == "w0wa" else np.exp(-lam * phi))
    H2 = (rb + r1 + r2 + rr + V) / 3 / (1 - dphi ** 2 / 6)
    E = 100 * np.sqrt(H2)
    inv = c_km / E; cum = np.concatenate([[0], np.cumsum(0.5 * (inv[1:] + inv[:-1]) * np.diff(zgrid))])
    rho_m = rb + r1 + r2; dm = (r1 * Y[3] + (r2 + rb) * Y[5]) / rho_m
    return E, cum, rho_m, dm


def limber(E, cum, rho_m, dm, DMs, L=150.0):
    sel = (zgrid > 0.02) & (zgrid < 10)
    z = zgrid[sel]; chi = cum[sel]; a = 1 / (1 + z)
    W = (DMs - chi) / (DMs * chi); src = rho_m[sel] * a ** 2 * dm[sel]
    k = L / chi; P = (k / 0.02) / (1 + (k / 0.02) ** 2) ** 1.4
    return np.trapezoid(W ** 2 * src ** 2 * P / E[sel], z)


def distances_chi2(E, cum, wb, wc):
    wm = wb + wc + omnu
    zs = G["zstar_fit"](wb, wm); zd = G["zdrag_fit"](wb, wm)
    rs = G["k_rs"] * G["rs_int"](zs, wb, wm); rd = G["k_rd"] * G["rs_int"](zd, wb, wm)
    DMs = np.interp(zs, zgrid, cum)
    R = math.sqrt(wm) * 100 * DMs / c_km; lA = math.pi * DMs / rs
    dv = np.array([R, lA, wb]) - G["dp_mean"]; c_cmb = float(dv @ G["dp_Ci"] @ dv)
    bz, bk = G["bz"], np.array(G["bk"])
    DM = np.interp(bz, zgrid, cum); DH = c_km / np.interp(bz, zgrid, E)
    pred = np.where(bk == "DV_over_rs", (bz * DM ** 2 * DH) ** (1 / 3), np.where(bk == "DM_over_rs", DM, DH)) / rd
    r = pred - G["bv"]; c_bao = float(r @ G["Cbi"] @ r)
    mu = 5 * np.log10((1 + G["zhel"]) * np.interp(G["zhd"], zgrid, cum) * 1e5)
    rr = G["mb"] - mu; aa = rr @ G["Csi"] @ rr; bb = G["Csi_sum"] @ rr; c_sn = float(aa - bb * bb / G["e_sn"])
    return c_cmb, c_bao, c_sn, DMs


# reference and omega_c calibration of the Limber amplitude against CAMB
h_ref = 0.6752; wb_ref, wc_ref = 0.02237, 0.1200
v0_ref = h_ref ** 2 - (wb_ref + wc_ref + omnu) - (og + onu_r)
Er, cr, rr_, dr = solve(wb_ref, wc_ref, v0_ref, "LCDM"); _, _, _, DMr = distances_chi2(Er, cr, wb_ref, wc_ref); I_ref = limber(Er, cr, rr_, dr, DMr)
cal = []
for wc in (0.117, 0.120, 0.123):
    p = camb.set_params(cosmomc_theta=0.0104092, ombh2=wb_ref, omch2=wc, mnu=0.06, tau=0.0544, As=2.1e-9, ns=0.9649, lmax=1000, lens_potential_accuracy=1)
    Rr = camb.get_results(p); cl = Rr.get_lens_potential_cls(lmax=800, raw_cl=True)[:, 0]; Ls = np.arange(len(cl))
    kk = ((Ls * (Ls + 1.0)) ** 2 * cl / 4)[40:400].mean(); hh = p.H0 / 100
    v0 = hh ** 2 - (wb_ref + wc + omnu) - (og + onu_r)
    E_, c_, r_, d_ = solve(wb_ref, wc, v0, "LCDM"); _, _, _, DM_ = distances_chi2(E_, c_, wb_ref, wc)
    cal.append((wc, kk, limber(E_, c_, r_, d_, DM_)))
kk = np.array([c[1] for c in cal]); li = np.array([c[2] for c in cal]); wcs = np.array([c[0] for c in cal])
pcorr = np.polyfit(np.log(wcs / 0.12), np.log((kk / kk[1]) / (li / li[1])), 1)[0]
print(f"Limber-vs-CAMB omega_c correction exponent p = {pcorr:.2f} (CAMB C_kk ratio {kk[2]/kk[0]:.3f}, Limber {li[2]/li[0]:.3f} over omega_c 0.117-0.123)", flush=True)

bounds = {"LCDM": [(0.020, 0.025), (0.10, 0.14), (0.2, 0.5)],
          "w0wa": [(0.020, 0.025), (0.10, 0.14), (0.2, 0.5), (-1.5, -0.3), (-3.0, 1.5)],
          "Bprime": [(0.020, 0.025), (0.10, 0.14), (0.2, 0.5), (0.2, 1.0), (0.0, 0.3), (0.0, 2.0)],
          "Bsigned": [(0.020, 0.025), (0.10, 0.14), (0.2, 0.5), (0.2, 1.0), (-0.3, 0.3), (0.0, 2.0)],
          "Blate": [(0.020, 0.025), (0.10, 0.14), (0.2, 0.5), (0.2, 1.0), (0.0, 1.0), (0.0, 2.0), (0.3, 4.0)],
          "Blate2": [(0.020, 0.025), (0.10, 0.14), (0.2, 0.5), (0.2, 1.0), (0.0, 1.0), (0.0, 2.0), (0.1, 20.0), (0.05, 1.0)]}


def chi2_tot(th):
    for x, (lo, hi) in zip(th, bounds[MODEL]):
        if not lo <= x <= hi:
            return np.inf, None
    wb, wc, v0 = th[:3]
    kw = {}
    if MODEL == "w0wa":
        kw = dict(w0=th[3], wa=th[4])
        if th[3] + th[4] >= 0:
            return np.inf, None
    elif MODEL in ("Bprime", "Bsigned"):
        kw = dict(f=th[3], beta=th[4], lam=th[5])
    elif MODEL == "Blate":
        kw = dict(f=th[3], beta=th[4], lam=th[5], zt=th[6])
    elif MODEL == "Blate2":
        kw = dict(f=th[3], beta=th[4], lam=th[5], zt=th[6], width=th[7])
    try:
        E, cum, rho, dm = solve(wb, wc, v0, "w0wa" if MODEL == "w0wa" else "B", **kw)
    except Exception:
        return np.inf, None
    if not np.all(np.isfinite(E)) or not np.all(np.isfinite(dm)):
        return np.inf, None
    c_cmb, c_bao, c_sn, DMs = distances_chi2(E, cum, wb, wc)
    A = limber(E, cum, rho, dm, DMs) / I_ref * (wc / 0.12) ** pcorr
    c_l = lens_chi2(A)
    return c_cmb + c_bao + c_sn + c_l, dict(cmb=c_cmb, bao=c_bao, sn=c_sn, lens=c_l, A_lens=A, h=E[0] / 100)


def lnp(th):
    c, _ = chi2_tot(th)
    return -0.5 * c if np.isfinite(c) else -np.inf


start = {"LCDM": [0.02240, 0.1190, 0.33], "w0wa": [0.02240, 0.1195, 0.30, -0.8, -0.7], "Bprime": [0.02240, 0.1200, 0.27, 0.7, 0.06, 0.7],
         "Bsigned": [0.02240, 0.1195, 0.30, 0.7, -0.05, 0.7],
         "Blate": [0.02240, 0.1195, 0.30, 0.8, 0.3, 0.8, 1.0],
         "Blate2": [0.0225, 0.1191, 0.2923, 0.84, 0.37, 1.31, 4.0, 0.15]}[MODEL]
t0 = time.time(); c0, i0 = chi2_tot(start); print(f"{MODEL} start chi2 {c0:.2f} {i0} ({(time.time()-t0)*1e3:.1f} ms)", flush=True)
from scipy.optimize import minimize
best = start
for _ in range(2):
    r = minimize(lambda t: -2 * lnp(t), best, method="Nelder-Mead", options=dict(maxiter=3000, xatol=1e-7, fatol=1e-5))
    best = r.x
nd = len(best); nw = 32
rng = np.random.default_rng(12747)
scale = np.array([2e-4, 1e-3, 5e-3, 0.05, 0.1, 0.1, 0.5, 0.05][:nd]) if MODEL != "w0wa" else np.array([2e-4, 1e-3, 5e-3, 0.03, 0.1])
p0 = []
while len(p0) < nw:
    q = best + scale * rng.normal(size=nd) * 0.3
    if np.isfinite(lnp(q)):
        p0.append(q)
S = emcee.EnsembleSampler(nw, nd, lnp)
t0 = time.time(); S.run_mcmc(np.array(p0), NSTEP, progress=False)
tau = S.get_autocorr_time(tol=0)
burn = int(min(NSTEP // 3, 3 * np.max(tau))); ch = S.get_chain(discard=burn, flat=True); lp = S.get_log_prob(discard=burn, flat=True)
chains = S.get_chain(discard=burn)  # (steps, walkers, nd)
half = chains.shape[0] // 2
def rhat(x):  # split-R-hat over walkers x halves
    seqs = np.concatenate([x[:half], x[half:2 * half]], axis=1)  # (half, 2*nw)
    m = seqs.mean(0); v = seqs.var(0, ddof=1); n = seqs.shape[0]
    B = n * m.var(ddof=1); W = v.mean(); return float(math.sqrt(((n - 1) / n * W + B / n) / W))
rh = [rhat(chains[:, :, i]) for i in range(nd)]
ib = int(np.argmax(lp)); cb, info = chi2_tot(ch[ib])
if -2 * lnp(best) < cb:
    cb, info = chi2_tot(best); bp = best
else:
    bp = ch[ib]
out = dict(model=MODEL, nsteps=NSTEP, walkers=nw, tau=tau.tolist(), burn=burn, n_eff=float(len(ch) / np.max(tau)), rhat=rh,
           acceptance=float(np.mean(S.acceptance_fraction)), best=list(map(float, bp)), chi2_best=cb, parts=info,
           mean=ch.mean(0).tolist(), std=ch.std(0).tolist(), q025=np.percentile(ch, 2.5, axis=0).tolist(), q975=np.percentile(ch, 97.5, axis=0).tolist(),
           logdet_cov=float(np.linalg.slogdet(2 * math.pi * np.cov(ch.T))[1]), runtime_s=time.time() - t0, lens=dict(A0=A0, sigA=sigA, pcorr=pcorr))
if MODEL in ("Bprime", "Bsigned", "Blate", "Blate2"):
    out["P_beta_neg"] = float(np.mean(ch[:, 4] < 0))
    fb = ch[:, 3] * ch[:, 4]; b2f = ch[:, 4] ** 2 * ch[:, 3]
    out["f_beta"] = [float(np.percentile(fb, q)) for q in (2.5, 50, 97.5)]; out["beta2_f_95"] = float(np.percentile(b2f, 95))
    out["P_beta_gt_0p02"] = float(np.mean(ch[:, 4] > 0.02))
print(f"{MODEL}: best chi2 {cb:.2f} {info}; tau {np.round(tau, 1)}, burn {burn}, n_eff {out['n_eff']:.0f}, R-hat {np.round(rh, 3)}, acc {out['acceptance']:.2f}; "
      f"mean {np.round(ch.mean(0), 4)} std {np.round(ch.std(0), 4)} ({out['runtime_s']:.0f} s)", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", f"explore_pass12749_joint_{MODEL}.json"), "w"), indent=1, default=float)
