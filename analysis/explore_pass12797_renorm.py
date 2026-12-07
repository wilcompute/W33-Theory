r"""Pass 12797 (3): renormalising the colour thermometer.
WHOT-QCD (arXiv:2310.01940 data, digitised in Pass 12796) varies T at fixed lattice spacing, so the renormalised loops are
P_r^ren = Z_r^{N_t} P_r^bare with ONE constant per representation.  Self-energies scale with the Casimir (Petreczky-Schadler arXiv:1509.07874:
renormalised loops obey P_r = P_3^{R_r}, R_6 = 5/2, R_8 = 9/4, R_10 = 9/2, to a few % above 250 MeV), so Z_r = Z^{R_r}.
(a) The Casimir-breaking measure delta_r = 1 - P_r^{1/R_r}/P_3 is invariant under Z: measured here on the bare WHOT loops.
(b) Locked-frame amplitude C = |A0 + A1 (6 P_6 - 3 P_3)| (normalised loops P = chi/dim).  Under exact Casimir scaling 6P^{5/2} - 3P has a
    minimum -0.616 at P_3 = 0.342: the locked amplitude is bounded below by A0 - 0.616 A1 = 0.400, whatever the scheme -- exact caging is impossible.
(c) Scan of the one free renormalisation constant Z: the temperature of deepest filtering and its value (measured sextet at T >= 348 MeV,
    Casimir-scaled sextet below, where the bare sextet is consistent with zero and Z^{2.5 N_t} would only amplify noise).
    Anchor: P_3^ren(697 MeV) ~ 1 (high-T renormalised loops approach/exceed 1 in the standard schemes) gives ln Z ~ 0.30.
usage: py -3 analysis/explore_pass12797_renorm.py"""
import json, os
import numpy as np
from scipy.optimize import minimize_scalar
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
d = json.load(open(os.path.join(ROOT, "data", "explore_pass12796_qcdthermo.json")))
A0, A1 = 247 / 240, 245 / 240
T = np.array([r["T_MeV"] for r in d["rows"]]); Nt = np.round(697 * 4 / T).astype(int)
P3 = np.array([r["chi3"] for r in d["rows"]]) / 3; P6 = np.array([r["chi6"] for r in d["rows"]]) / 6; P8 = np.array([r["chi8"] for r in d["rows"]]) / 8
P10 = np.array([r["chi10"] for r in d["rows"]]) / 10
R = {6: 2.5, 8: 2.25, 10: 4.5}
def delta(P, Rr):
    return np.where(P > 0, 1 - np.abs(P) ** (1 / Rr) / P3, np.nan)
dl = {6: delta(P6, 2.5), 8: delta(P8, 2.25), 10: delta(P10, 4.5)}
f = lambda p: 6 * p ** 2.5 - 3 * p
m = minimize_scalar(f, bounds=(0, 1), method="bounded"); Pstar, fmin = float(m.x), float(m.fun)
bound = A0 + A1 * fmin
scan = []
for lnZ in np.linspace(0.0, 0.6, 13):
    p3 = P3 * np.exp(lnZ * Nt); p6 = np.where(T >= 348, P6 * np.exp(2.5 * lnZ * Nt), p3 ** 2.5)   # sextet below 348 MeV is noise: Casimir value
    C = np.abs(A0 + A1 * (6 * p6 - 3 * p3)); k = int(np.argmin(C))
    scan.append(dict(lnZ=float(lnZ), P3_ren=p3.round(4).tolist(), C=C.round(3).tolist(), T_best=int(T[k]), C_best=float(C[k])))
out = dict(T=T.tolist(), Nt=Nt.tolist(), delta6=np.round(dl[6], 3).tolist(), delta8=np.round(dl[8], 3).tolist(), delta10=np.round(dl[10], 3).tolist(),
           casimir_Pstar=Pstar, casimir_fmin=fmin, locked_lower_bound=bound, scan=scan)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12797_renorm.json"), "w"), indent=1)
print("T     ", T.tolist()); print("delta6", out["delta6"]); print("delta8", out["delta8"]); print("delta10", out["delta10"])
print("Casimir bound: P3* = %.4f, min(6P^2.5-3P) = %.4f, C_locked >= %.4f" % (Pstar, fmin, bound))
for s in scan: print("lnZ %.2f  P3ren %s  C %s  best T %d C %.3f" % (s["lnZ"], s["P3_ren"], s["C"], s["T_best"], s["C_best"]))
