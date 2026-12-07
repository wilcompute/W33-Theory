r"""Pass 12799: summary -- the induced electric energy follows the curvature of the link phase space; refined law; strong-coupling series.
Refined truncation law: only the INDUCED electric term shares the plaquette Debye-Waller factor eta = -(E0 - E_el)/(2J), so
    (g^2)^2 = (g^2_bare)^2 / eta + sigma 4/S^2,   sigma = +1 compact (spin-S sphere), 0 flat (unitary rotor), -1 hyperbolic (amplitude sqrt(1+e^2/k^2)).
Collects: (i) curvature trichotomy at U = 0.5 and size 12-16; (ii) refined vs plain law over all integer-spin V = 0 runs; (iii) spin-1 strong-coupling
series (Coulomb -> confined; linear vs quadratic S_T shape) and the spin-1/2 V scan; (iv) d = 45 (S = 22) pure ring exchange.
usage: py -3 analysis/explore_pass12799_curvature.py"""
import glob, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); D = os.path.join(ROOT, "data"); J = 4.0
ld = lambda n: json.load(open(os.path.join(D, n)))
def eta_of(r, U): return -(r["E0_per_plaq"] - 0.5 * U * r["e2_per_link"]) / (2 * J)
out = {}
tri = []
for lab, f, sig, size in (("compact S=16", "explore_pass12793_jastrow_S16_U0.5_b0.3_Kl0.0_L6_V0.0.json", +1, 16),
                          ("flat rotor", "explore_pass12799_clock_K0_U0.5_b0.3_L6.json", 0, None),
                          ("hyperbolic k=16", "explore_pass12799_hyperbolic_k16_U0.5_b0.22_L6.json", -1, 16),
                          ("hyperbolic k=12", "explore_pass12799_hyperbolic_k12_U0.5_b0.19_L6.json", -1, 12)):
    r = ld(f); eta = eta_of(r, 0.5) if sig != 0 else r["cosB"]
    pred = np.sqrt(0.5 / (2 * J) / eta + (sig * 4 / size ** 2 if size else 0))
    tri.append(dict(label=lab, sigma=sig, g2=float(np.mean(r["g2_by_q"])), g2_err=float(np.mean(r["g2_err"]) / np.sqrt(3)), eta=float(eta), pred_refined=float(pred)))
out["curvature_trichotomy"] = tri
rows = []
for p in sorted(glob.glob(os.path.join(D, "explore_pass12793_jastrow_S*_L6_V0.0*.json"))):
    r = json.load(open(p)); S, U = r["S"], r["U"]
    if S < 3: continue
    eta = eta_of(r, U); g2 = float(np.mean(r["g2_by_q"]))
    rows.append(dict(file=os.path.basename(p), S=S, U=U, b=r["b"], eta=float(eta), g2=g2, plain=float(np.sqrt(U / 8 + 4 / S ** 2)), refined=float(np.sqrt(U / 8 / eta + 4 / S ** 2))))
out["refined_law"] = rows
s1 = []
for U in ("0.5", "4.0", "8.0", "12.0", "24.0", "40.0"):
    fs = glob.glob(os.path.join(D, f"explore_pass12793_jastrow_S1_U{U}_b*_Kl0.0_L6_V0.0.json"))
    if not fs: continue
    r = json.load(open(sorted(fs, key=lambda p: json.load(open(p))["E0_per_plaq"])[0]))
    s1.append(dict(U=float(U), g2=r["g2_by_q"], alpha_q1=r["g2_by_q"][0] / (4 * np.pi), shape=r["shape"]))
out["spin1_strong_coupling_L6"] = s1
hs = []
for p in sorted(glob.glob(os.path.join(D, "explore_pass12798_halfspin_S2_1_U0.0_*.json"))):
    r = json.load(open(p)); hs.append(dict(L=r["L"], V=r["V"], b=r["b"], E0=r["E0_per_plaq"], g2=r["g2_by_q"], alpha_q1=r["g2_by_q"][0] / (4 * np.pi), shape=r["shape"]))
out["spin_half"] = hs
r22 = ld("explore_pass12793_jastrow_S22_U0.0_b0.09_Kl0.0_L6_V0.0_TF120.json")
g22 = float(np.mean(r22["g2_by_q"])); e22 = 0.7954 / r22["e2_per_link"]
out["d45"] = dict(g2_ST=g22, inv_alpha_ST=float(4 * np.pi / g22), g2_e2=float(e22), inv_alpha_e2=float(4 * np.pi / e22), law=float(2 * np.pi * 22))
json.dump(out, open(os.path.join(D, "explore_pass12799_curvature.json"), "w"), indent=1)
for t in tri: print("%-16s sigma %+d  g2 %.4f +- %.4f  pred %.4f  eta %.3f" % (t["label"], t["sigma"], t["g2"], t["g2_err"], t["pred_refined"], t["eta"]))
good = [r for r in rows if r["U"] > 0 and not (abs(r["b"] - np.sqrt(r["U"] / 8 / r["eta"] + 4 / r["S"] ** 2)) > 0.5 * r["refined"])]
print("refined law, S>=3, U>0: mean |g2/refined - 1| = %.3f vs plain %.3f (n=%d)" % (np.mean([abs(r["g2"] / r["refined"] - 1) for r in good]), np.mean([abs(r["g2"] / r["plain"] - 1) for r in good]), len(good)))
for s in s1: print("spin-1 U=%5.1f alpha(q1)=%.3f shape=%s" % (s["U"], s["alpha_q1"], np.round(s["shape"], 2).tolist()))
for h in hs: print("spin-1/2 L=%d V=%.4f b=%.1f alpha(q1)=%.3f shape=%s" % (h["L"], h["V"], h["b"], h["alpha_q1"], np.round(h["shape"], 2).tolist()))
print("d=45:", {k: round(v, 3) for k, v in out["d45"].items()})
