"""Pass 12745 add-on: let the early omega_m float with a Planck prior (0.1430 +- 0.0011), recomputing r_d, r_s*, z* with CAMB, for LCDM and
the two best B' points; plus growth Delta chi^2 (RSD compilation, KiDS-Legacy, DES Y6 wCDM S8, CMB lensing amplitude ~1.01 +- 0.02) from
the main pass's growth predictions.
usage: PASS12745_DATA=<dir> py -3 analysis/explore_pass12745_floatwm.py"""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12745_round.py"), encoding="utf-8").read().split("base, bL = anchored(")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12745_round.py"), "__name__": "x"}
exec(src, G)
camb = G["camb"]
out = {}
def run_with(wm, lam, beta, f):
    ombh2, mnu = G["ombh2"], G["mnu"]; omc = wm - ombh2 - mnu / 93.14
    p = camb.set_params(H0=67.4, ombh2=ombh2, omch2=omc, mnu=mnu, omk=0, tau=0.054, As=2.1e-9, ns=0.965)
    d = camb.get_results(p).get_derived_params()
    G["rd"], G["zstar"] = d["rdrag"], d["zstar"]; G["DMstar_target"] = d["rstar"] / (d["thetastar"] / 100); G["om_early"] = wm
    r, _ = G["anchored"](lam, beta, f)
    return r["chi2"] + ((wm - 0.1430) / 0.0011) ** 2, r
for name, (lam, beta, f) in {"LCDM": (1e-6, 0.0, 0.0), "B' (0.9, 0.10, 0.5)": (0.9, 0.10, 0.5), "B' (0.9, 0.06, 0.8)": (0.9, 0.06, 0.8)}.items():
    pts = []
    for wm in (0.1408, 0.1419, 0.1430, 0.1441):
        c, r = run_with(wm, lam, beta, f); pts.append((wm, c, r["h"], r["Om"]))
        print(f"{name}: omega_m {wm}: chi2 + prior {c:.2f} (h {r['h']:.4f}, Om {r['Om']:.4f})", flush=True)
    w = np.array([p[0] for p in pts]); c = np.array([p[1] for p in pts]); a, b, cc = np.polyfit(w, c, 2)
    wbest = -b / (2 * a); cmin = cc - b * b / (4 * a)
    out[name] = dict(points=pts, omega_m_best=wbest, chi2_min=cmin)
    print(f"{name}: profiled omega_m = {wbest:.5f}, chi2_min = {cmin:.2f}", flush=True)
base = out["LCDM"]["chi2_min"]
for k in out:
    out[k]["dchi2_vs_LCDM"] = out[k]["chi2_min"] - base
    print(f"{k}: d chi2 (omega_m profiled) = {out[k]['dchi2_vs_LCDM']:+.2f}")
# growth Delta chi^2 from the main pass
M = json.load(open(os.path.join(ROOT, "data", "explore_pass12745_round.json")))
rsd = [(0.067, 0.423, 0.055), (0.38, 0.497, 0.045), (0.51, 0.458, 0.038), (0.61, 0.436, 0.034), (0.70, 0.473, 0.041), (0.85, 0.315, 0.095), (1.48, 0.462, 0.045)]
def lcdm_fs8(z, Om=0.3137, s8=0.811):
    from scipy.integrate import solve_ivp
    def rhs(N, y):
        a = math.exp(N); E2 = Om / a ** 3 + 1 - Om; om = Om / a ** 3 / E2; dlnH = -1.5 * om
        return [y[1], -(2 + dlnH) * y[1] + 1.5 * om * y[0]]
    s = solve_ivp(rhs, (-7, 0), [math.exp(-7)] * 2, dense_output=True, rtol=1e-9)
    D0 = s.sol(0)[0]; N = -math.log(1 + z); return s8 * s.sol(N)[1] / D0
anchors = M["anchored_real"]["rows"]
lc = [r for r in anchors if r["model"] == "LCDM"][0]
gro = []
for p in M["growth_predictions"]["rows"]:
    ratios = {x["z"]: x["fs8_ratio"] for x in p["fs8"]}
    zz = sorted(ratios); rr = [ratios[z] for z in zz]
    d_rsd = 0.0
    for z, v, e in rsd:
        base_fs = lcdm_fs8(z); mod = base_fs * np.interp(z, zz, rr, left=rr[0])
        d_rsd += ((mod - v) ** 2 - (base_fs - v) ** 2) / e ** 2
    Om_m = [r for r in anchors if r.get("lam") == p["lam"] and r.get("beta") == p["beta"] and r.get("f") == p["f"]][0]["Om"]
    S8l = 0.832; S8m = S8l * p["sigma8_ratio"] * math.sqrt(Om_m / lc["Om"])
    kids = lambda S: ((S - 0.815) / (0.016 if S > 0.815 else 0.021)) ** 2
    des = lambda S: ((S - 0.782) / (0.021 if S > 0.782 else 0.020)) ** 2
    lens = lambda A: ((A - 1.01) / 0.02) ** 2
    row = dict(lam=p["lam"], beta=p["beta"], f=p["f"], S8=S8m, d_rsd=d_rsd, d_kids=kids(S8m) - kids(S8l), d_des=des(S8m) - des(S8l),
               d_lens=lens(p["lensing_amp_ratio"]) - lens(1.0))
    row["d_growth_total"] = row["d_rsd"] + row["d_kids"] + row["d_des"] + row["d_lens"]
    gro.append(row)
    print(f"growth B' ({p['lam']}, {p['beta']}, {p['f']}): S8 {S8m:.3f}; dRSD {d_rsd:+.2f}, dKiDS {row['d_kids']:+.2f}, dDES {row['d_des']:+.2f}, "
          f"dLens {row['d_lens']:+.2f} -> {row['d_growth_total']:+.2f}")
json.dump(dict(profiled=out, growth=gro), open(os.path.join(ROOT, "data", "explore_pass12745_floatwm.json"), "w"), indent=1, default=float)
