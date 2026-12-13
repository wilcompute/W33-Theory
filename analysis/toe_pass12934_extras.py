"""Pass 12934 extras (Claude track): (3) stop-mixing tolerance of M_SS = mu0 at tan beta = 1; (4) prescription BF across n_s data sets
 (McDonough-Ferreira 2512.05108 Tables 1-3), using Pass 12933's self-consistent construction.
usage: py -3 analysis/toe_pass12934_extras.py"""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
t = json.load(open(os.path.join(ROOT, "data", "toe_pass12933_round.json")))["threshold"]
yt, bl, mu0 = t["yt"], abs(t["beta_lambda"]), t["mu0"]
mix = {}
for X in (0.0, 0.3, 0.5, 1.0, 1.5, 2.0, 2.45):
    d = 3 * yt ** 4 / (8 * math.pi ** 2) * X * X * (1 - X * X / 12)
    r = math.exp(-d / bl)
    mix[str(X)] = dict(dlam=d, M_SS_over_mu0=r, dMt_equiv=-math.log10(r) / 1.395)
    print(f"(3) |X_t|/M_SS = {X}: dlambda = {d:.4f}, M_SS = {r:.2f} mu0 (equivalent to {-math.log10(r) / 1.395:.2f} GeV in M_t)")
res["stop_mixing"] = mix

def gavg(lo, hi, m, s, n=600):
    xs = np.linspace(lo, hi, n); return float(np.mean(np.exp(-0.5 * ((xs - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))))
fc = json.load(open(os.path.join(ROOT, "data", "toe_pass12932_round.json")))["critical"]["fraction_fine"]
LII = lambda m, s: (1 - fc) * gavg(0.955, 0.9649, m, s) + fc * gavg(0.967, 0.980, m, s)
LI = lambda m, s: gavg(0.950, 0.990, m, s)
ZL, ZC, ZHD = 1.0, math.exp(-2.16), math.exp(0.30); thr = 1 / (0.5 * 0.036 + 0.5)
w0wa = (0.9638, 0.0038)
sets = {"Planck PR4 + DESI": (0.9690, 0.0035), "Planck PR3 + DESI": (0.9713, 0.0033), "P-ACT (no DESI)": (0.9709, 0.0038),
        "CMB-SPA (no DESI)": (0.9693, 0.0029), "CMB-SPA + DESI": (0.9737, 0.0025), "CMB-SPA + lensing + DESI": (0.9730, 0.0026),
        "Planck PR4 (no DESI)": (0.9638, 0.0040)}
bf = {}
for lab, lc in sets.items():
    wc = w0wa if "DESI" in lab and "no DESI" not in lab else lc
    ZI = 0.5 * ZL * LI(*lc) + 0.5 * ZC * LI(*wc); ZII = ZHD * LII(*lc)
    bf[lab] = ZI / ZII * thr
    print(f"(4) {lab:26s}: n_s {lc[0]} +- {lc[1]} -> BF(I : II) = {bf[lab]:.1f}")
res["prescription_BF_by_dataset"] = bf
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12934_extras.json"), "w"), indent=1)
print("wrote data/toe_pass12934_extras.json")
