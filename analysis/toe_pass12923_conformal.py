"""Pass 12923 (Claude track): sign of the gravitational Higgs-mass shift and the conformal-Higgs prediction of conjecture C (Pass 12922).
 Catinari et al. arXiv:2504.17846: action (1/2)[Mbar^2 + xi (h+v)^2] R; tree-level shift M_h^2 = m^2 [1 + xi (1+6xi) v^2/Mbar^2] (their S7)
 vanishes at xi = -1/6, so in this convention the conformal coupling is xi = -1/6 (as in Bezrukov-Shaposhnikov). Their one-loop shift
 delta m_H^2 = 4 xi N M^4/((4pi)^2 Mbar^2) (Eq. 5) is linear in xi and adds to +m^2 h^2/2 in V, so xi < 0 LOWERS the Higgs mass-squared:
 the electroweak-breaking direction. INFERENCE (the paper states no sign; the finite threshold sign is scheme-dependent beyond leading log).
 If it holds, the conformally coupled Higgs is the one value of xi that is (a) symmetry-motivated and (b) of the sign that can generate,
 not merely bound, the weak scale. Prediction of C at xi = -1/6 as a function of N (Dirac-fermion equivalents of the heavy sector).
usage: py -3 analysis/toe_pass12923_conformal.py   (~1 min)"""
import json, math, os
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
exec(src, G3)
mu0 = G3["mu0"]
MBAR, MH, XI = 2.435e18, 125.20, 1 / 6
assert abs(1 + 6 * (-XI)) < 1e-12  # conformal point of S7 in this convention
rows = []
for N in (1, 2, 3, 4, 6, 9, 12):
    M = ((4 * math.pi) ** 2 * MBAR ** 2 * MH ** 2 / (4 * XI * N)) ** 0.25
    r = dict(N=N, M_GeV=M, m_a_ueV=5.69e12 / M)
    for a_s in (0.1180, 0.1183):
        r[f"Mt_{a_s}"] = brentq(lambda m: math.log(mu0(m, a3=a_s)) - math.log(M), 170.5, 175.0, xtol=1e-4)
    rows.append(r)
    print(f"N = {N:2d}: M = f_a = {M:.2e} GeV, m_a = {r['m_a_ueV']:.0f} ueV, M_t = {r['Mt_0.118']:.3f} (a_s 0.1180) / {r['Mt_0.1183']:.3f} (0.1183)")
res["conformal_rows"] = rows
mts = [r[k] for r in rows for k in ("Mt_0.118", "Mt_0.1183")]
res["Mt_range"] = [min(mts), max(mts)]
res["sign"] = "xi < 0 (conformal -1/6 in this convention) lowers the Higgs mass-squared: EW-breaking direction (inference, not stated in 2504.17846)"
mas = [r["m_a_ueV"] for r in rows]
res["verdict"] = (f"Conformal Higgs (xi = -1/6) with N = 1-12 heavy Dirac equivalents predicts M_t = {min(mts):.2f}-{max(mts):.2f} GeV and, if the "
                  f"heavy sector is the PQ sector, m_a = {min(mas):.0f}-{max(mas):.0f} ueV. The band spans both top-mass readings (direct 172.56, "
                  "toponium 172.80), so today it discriminates nothing; FCC-ee (40 MeV) would test it and, inside it, read off N "
                  "(M_t moves ~0.18 GeV per decade of N). Below 172.45 or above 172.85 GeV the conformal reading needs N < 1 or N > 12. "
                  "Sign is an inference; lambda(M) = 0 is still imposed, not derived.")
print(res["verdict"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12923_conformal.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12923_conformal.json")
