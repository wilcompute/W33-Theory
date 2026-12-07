r"""Pass 12797 (2): the truncation law for the emergent coupling.
A spin-S link operator U_l = S^+/sqrt(S(S+1)) has amplitude ~ 1 - e^2/(2S^2) (leading order), so the plaquette term -J(U_p + h.c.) contains
+J sum_{l in p} e_l^2 / S^2; each link is in 4 plaquettes, giving an induced electric term (U_ind/2) e^2 with U_ind = 8J/S^2.  Hence
    (g^2)^2 = (U + U_ind)/(2J) = (g^2_bare)^2 + 4/S^2       (g^2_bare = sqrt(U/2J)).
At U = 0 the coupling is pure truncation: g^2 = 2/S, alpha = 1/(2 pi S) = 1/(pi (d - 1)) for link dimension d = 2S + 1; 1/alpha = 137 at S ~ 21.8.
This script collects every large-spin GFMC point in data/ and compares with the law (S^2 and S(S+1) variants).
usage: py -3 analysis/explore_pass12797_truncation.py"""
import glob, json, os, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rows = []
for p in sorted(glob.glob(os.path.join(ROOT, "data", "explore_pass12793_jastrow_S*_V0.0*.json"))):
    r = json.load(open(p)); S, U = r["S"], r["U"]
    if S < 2: continue
    gb = np.sqrt(U / 8.0); g2 = float(np.mean(r["g2_by_q"])); err = float(np.mean(r["g2_err"]) / np.sqrt(len(r["g2_err"])))
    TF = int(re.search(r"_TF(\d+)", p).group(1)) if "_TF" in p else 20
    rows.append(dict(file=os.path.basename(p), S=S, U=U, b=r["b"], TF=TF, g2_bare=gb, g2=g2, g2_err=err,
                     law_S2=float(np.sqrt(gb ** 2 + 4 / S ** 2)), law_SS1=float(np.sqrt(gb ** 2 + 4 / (S * (S + 1)))), x=S * gb))
json.dump(dict(rows=rows, S_for_137=137.036 / (2 * np.pi)), open(os.path.join(ROOT, "data", "explore_pass12797_truncation.json"), "w"), indent=1)
for r in sorted(rows, key=lambda r: (r["U"], r["S"])):
    print("S %2d U %.4f bare %.3f b %.2f TF %3d  g2 %.4f +- %.4f   law S^2 %.4f  S(S+1) %.4f   ratio %.3f" % (r["S"], r["U"], r["g2_bare"], r["b"], r["TF"], r["g2"], r["g2_err"], r["law_S2"], r["law_SS1"], r["g2"] / r["law_S2"]))
print("S for 1/alpha = 137 at U = 0:", round(137.036 / (2 * np.pi), 2))
