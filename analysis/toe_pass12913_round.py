"""Pass 12913 (Claude track).
 (1) B's ULA dark-matter factor with the mass windows that survive current limits (Pass 12744: Lyman-alpha floor 5e-21 eV, ultra-faint dwarf
     heating m > 3e-19 eV, stellar black-hole superradiance excluding 6e-13-2e-11 eV): surviving 3e-19-6e-13 and 2e-11-0.02 eV. Same recipe and
     priors as Pass 12912 (log f in [1e14, 1e18] GeV, log m over the full [5e-21, 0.02] eV prior, excluded masses carry zero weight).
 (2) What a haloscope must reach for A's axion at 230 ueV (55.6 GHz): g_KSVZ(m) = 3.92e-16 GeV^-1 (m/ueV) (|E/N - 1.92| = 1.92);
     A predicts g = 0.4-1.7 g_KSVZ with a DM fraction 1 (pre-inflation, theta_i tuned) or 0.19 (post-inflation, Pass 12725). The effective
     coupling a search must exclude is g sqrt(f_DM). Compared with CADEx's projected 1.5e-13 GeV^-1 at 370 ueV in 3 months (arXiv:2206.02980):
     the gain needed in g, and in integration time (g_limit ~ t^-1/4 at fixed noise).
 (3) The quartic-zero scale mu0 with PDG 2025 alpha_s = 0.1180(9) and FLAG 2024 0.1183(7) (combined 0.1181(7)), M_t = 172.80(26)
     toponium-corrected and 172.56(31) direct (PDG): mu0 and d log10 mu0 / d alpha_s from the Pass 12685/12703 machinery.
usage: py -3 analysis/toe_pass12913_round.py   (~30 s)"""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
# (1)
rng = np.random.default_rng(12913); n = 4_000_000; OM = 0.12
mpsi = rng.uniform(0.94, 2.5, n); need = OM * (1 - (mpsi / 0.938) / 5.36)
f = 10 ** rng.uniform(14, 18, n); lm = rng.uniform(math.log10(5e-21), math.log10(0.02), n); m = 10 ** lm; th = rng.uniform(0, math.pi, n)
ok = ((m > 3e-19) & (m < 6e-13)) | ((m > 2e-11) & (m < 0.02))
Om = 0.1 * (f / 1e17) ** 2 * (m / 1e-22) ** 0.5 * th ** 2
hit = (np.abs(np.log10(Om / need)) < 0.1)
dens_all = float(np.mean(hit) / 0.2) / (np.mean(need) * math.log(10)) * 0.3
dens_win = float(np.mean(hit & ok) / 0.2) / (np.mean(need) * math.log(10)) * 0.3
print(f"(1) ULA DM factor: full mass prior {dens_all:.3f} (Pass 12912: 0.109); surviving windows only {dens_win:.3f} "
      f"(windows hold {ok.mean():.0%} of the log-mass prior)")
res["ula"] = dict(factor_full=dens_all, factor_windows=dens_win, window_prior_share=float(ok.mean()))
# (2)
gK = lambda mu: 3.92e-16 * mu
g230 = gK(230.0)
need_g = {"pre-inflation (f_DM = 1)": [0.4 * g230, 1.7 * g230], "post-inflation (f_DM = 0.19)": [0.4 * g230 * math.sqrt(0.19), 1.7 * g230 * math.sqrt(0.19)]}
cadex = 1.5e-13
print(f"(2) g_KSVZ(230 ueV) = {g230:.2e} GeV^-1 (CADEx projects 1.5e-13 at 370 ueV, where g_KSVZ = {gK(370):.2e})")
hal = {}
for k, (lo, hi) in need_g.items():
    fac = cadex / lo; hal[k] = dict(g_needed=[lo, hi], gain_in_g=fac, time_factor=fac ** 4)
    print(f"(2) {k}: must exclude down to {lo:.1e} GeV^-1 to cover all of A: x{fac:.1f} below CADEx's projection (x{fac ** 4:.0f} in time at fixed noise)")
res["haloscope_requirement"] = dict(g_KSVZ_230=g230, A=hal, cadex_projection=cadex)
# (3)
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
exec(src, G3)
mu0 = G3["mu0"]
import inspect
sig = str(inspect.signature(mu0))
grid = {}
for Mt in (172.56, 172.80):
    for a_s in (0.1180, 0.1181, 0.1183):
        v = mu0(Mt, a3=a_s); grid[f"{Mt}|{a_s}"] = v
        print(f"(3) M_t = {Mt}, alpha_s = {a_s}: mu0 = {v:.3e} GeV")
dls = (math.log10(grid["172.8|0.1183"]) - math.log10(grid["172.8|0.118"])) / 0.0003
print(f"(3) d log10 mu0 / d alpha_s = {dls:.0f} (Pass 12707: 565); PDG 0.1180 -> FLAG 0.1183 moves mu0 by x{grid['172.8|0.1183'] / grid['172.8|0.118']:.2f}; "
      f"direct M_t 172.56 vs toponium 172.80: x{grid['172.56|0.118'] / grid['172.8|0.118']:.2f}")
res["mu0"] = dict(grid=grid, dlog10_das=dls)
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12913_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12913_round.json")


# (4) A's axion mass is tied to mu0 (f_a ~ mu0, m_a = 230 ueV at mu0 = 2.48e10): propagate M_t = 172.80 +- 0.26 and alpha_s = 0.1181 +- 0.0007
d_mt = abs(json.load(open(os.path.join(ROOT, "data", "toe_pass12909_round.json")))["A_audit"]["dlog10mu0_dMt"])
s_log = math.hypot(d_mt * 0.26, dls * 0.0007)
c_log = math.log10(grid["172.8|0.1181"])
rng2 = np.random.default_rng(1); lmu = rng2.normal(c_log, s_log, 1_000_000); ma = 230.0 * 2.476e10 / 10 ** lmu
cover = {"ALPHA (20-200 ueV, near KSVZ)": (ma >= 20) & (ma <= 200), "CADEx (330-460 ueV, ~KSVZ)": (ma >= 330) & (ma <= 460),
         "BREAD (>= 1 meV)": ma >= 1000, "gap 200-330 ueV": (ma > 200) & (ma < 330)}
anyc = cover["ALPHA (20-200 ueV, near KSVZ)"] | cover["CADEx (330-460 ueV, ~KSVZ)"] | cover["BREAD (>= 1 meV)"]
print(f"(4) A's m_a: median {np.median(ma):.0f} ueV, 68% {np.percentile(ma, 16):.0f}-{np.percentile(ma, 84):.0f} ueV (sigma log10 mu0 = {s_log:.2f}); "
      + "; ".join(f"{k}: {v.mean():.0%}" for k, v in cover.items()) + f"; any planned search: {anyc.mean():.0%}")
res["A_axion_mass"] = dict(median=float(np.median(ma)), p16=float(np.percentile(ma, 16)), p84=float(np.percentile(ma, 84)), sigma_log10_mu0=s_log,
                           coverage={k: float(v.mean()) for k, v in cover.items()}, any_planned=float(anyc.mean()))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12913_round.json"), "w"), indent=1, default=float)
print("rewrote data/toe_pass12913_round.json")
