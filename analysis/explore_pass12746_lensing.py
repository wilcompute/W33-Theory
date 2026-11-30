"""Pass 12746 (1): B' against the real ACT DR6 + Planck PR4 CMB-lensing likelihood (act_dr6_lenslike v1.2, variant actplanck_baseline).
LCDM theory from CAMB at the CMB-anchored LCDM point; B' = LCDM C_L^kk x R(L), with R(L) the Limber ratio from the coupled growth
(anchored as in Pass 12745).  Also an amplitude scan A x C_L^kk for reference.
usage: PASS12745_DATA=<dir> py -3 analysis/explore_pass12746_lensing.py"""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12745_round.py"), encoding="utf-8").read().split("base, bL = anchored(")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12745_round.py"), "__name__": "x"}
exec(src, G)
camb, anchored = G["camb"], G["anchored"]
import act_dr6_lenslike as alike

base, bL = anchored(1e-6, 0.0, 0.0, growth=True)
h = base["h"]
p = camb.set_params(H0=100 * h, ombh2=G["ombh2"], omch2=G["omch2"], mnu=G["mnu"], tau=0.0544, As=2.1e-9, ns=0.9649, lmax=4000,
                    lens_potential_accuracy=4)
R = camb.get_results(p)
cl = R.get_cmb_power_spectra(p, CMB_unit="muK", raw_cl=True)
L = np.arange(cl["lens_potential"].shape[0]); clpp = cl["lens_potential"][:, 0]  # raw C_L^phiphi (raw_cl=True)
clkk_L = (L * (L + 1.0)) ** 2 * clpp / 4.0  # kappa = L(L+1)/2 phi
tot = cl["total"]; ell = np.arange(tot.shape[0])
d = alike.load_data("actplanck_baseline")
def lnlike(clkk):
    return alike.generic_lnlike(d, L, clkk, ell, tot[:, 0], tot[:, 1], tot[:, 3], tot[:, 2])
lnL0 = lnlike(clkk_L)
fk = d["fiducial_cl_kk"]; ft = d["fiducial_cl_tt"]
print(f"sanity: C_kk(L=100) ours {clkk_L[100]:.3e} vs fiducial {fk[100]:.3e}; C_tt(l=1000) ours {tot[1000,0]:.3e} vs fiducial {ft[1000]:.3e}; "
      f"LCDM chi2 {-2*lnL0:.2f} for {len(d['data_binned_clkk'])} bandpowers", flush=True)


def growth_fn(b):
    g = b["m"]["g"]; Q = b["m"]["Q"]
    def dm(N):
        d1, dd1, d2, dd2, db, ddb = g.sol(N); H2, rb, r1, r2, *_ = Q(N); t = r1 + r2 + rb
        return (r1 * d1 + r2 * d2 + rb * db) / t, t
    return dm
def limber(b, Lval):
    dm = growth_fn(b); hh = G["c_km"] / b["DH0"] / 100
    zg = np.linspace(0.02, 10, 500); out = []
    chistar = b["DMstar"]
    for z in zg:
        chi = b["DM"](z); N = -math.log(1 + z); dd, rho = dm(N); a = 1 / (1 + z)
        W = (chistar - chi) / (chistar * chi); src = rho * hh ** 2 * a ** 2 * dd
        k = Lval / chi
        Pshape = (k / 0.02) / (1 + (k / 0.02) ** 2) ** 1.4  # crude turnover shape near k_eq; ratio only
        out.append(W ** 2 * src ** 2 * Pshape / (b["E"](z) * hh))
    return np.trapezoid(out, zg)
rows = []
Ls = np.array([20, 40, 80, 150, 300, 500, 763, 1200])
for lam, beta, f in ((0.9, 0.10, 0.5), (0.9, 0.06, 0.8), (0.5, 0.08, 0.5), (0.5, 0.06, 0.5)):
    r, b = anchored(lam, beta, f, growth=True)
    ratio = np.array([limber(b, Lv) / limber(bL, Lv) for Lv in Ls])
    Rfull = np.interp(L, Ls, ratio, left=ratio[0], right=ratio[-1])
    lnL = lnlike(clkk_L * Rfull)
    rows.append(dict(lam=lam, beta=beta, f=f, ratio_at_L=dict(zip(Ls.tolist(), ratio.tolist())), dchi2_lensing=-2 * (lnL - lnL0),
                     dchi2_bao_sn=r["chi2"] - base["chi2"]))
    print(f"(1) B' ({lam}, {beta}, {f}): C_kk ratio L=40 {ratio[1]:.4f}, L=150 {ratio[3]:.4f}, L=500 {ratio[5]:.4f}; "
          f"d chi2 lensing {rows[-1]['dchi2_lensing']:+.2f}; d chi2 BAO+SN {rows[-1]['dchi2_bao_sn']:+.2f}; sum {rows[-1]['dchi2_lensing']+rows[-1]['dchi2_bao_sn']:+.2f}",
          flush=True)
amp = []
for A in (0.94, 0.96, 0.98, 1.0, 1.02, 1.04):
    amp.append(dict(A=A, dchi2=-2 * (lnlike(clkk_L * A) - lnL0)))
print("(1) amplitude scan (LCDM x A): " + ", ".join(f"{a['A']}: {a['dchi2']:+.2f}" for a in amp))
json.dump(dict(lcdm=dict(h=h, lnL=lnL0), rows=rows, amplitude_scan=amp, variant="actplanck_baseline v1.2"),
          open(os.path.join(ROOT, "data", "explore_pass12746_lensing.json"), "w"), indent=1, default=float)
