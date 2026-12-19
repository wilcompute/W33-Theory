"""Pass 13005, part 3.  Race on equal terms.  Every rule fixes one or more measured numbers that a model without the rule leaves free.  Score = Bayes factor of rule against free number (prior stated), from the same data for all.
 Priors: CKM phase uniform on 360 deg (two mirror solutions: factor 1/2); |V| log-uniform over 1e-3..1; sin^2 uniform on 0..1; delta uniform.  The CP2 neutrino factor uses the random-data control of Pass 13002 (3 of 84), delta profile from NuFIT 7.0."""
import json, math, sys
from toe_pass13005_common import *
import toe_pass13000_audit as Au, toe_pass12999_triangle as T
sys.path.insert(0, os.path.join(ROOT, "research", "coherent_pencil_20261218")); from inverse import mixing
from scipy.optimize import least_squares
out = {}; msd = H.MR[2]; muc = 1 / H.MR[0]; X0 = [.2252, .0446, .0040, 1.15]; XS = [.001, .001, .0001, .05]
def ckm(con=None):
    f = lambda p: np.r_[Au.ck(mixing(p[0], p[1], p[2], delta=p[3])), [] if con is None else con(p)]; b = min((least_squares(f, [*X0[:3], d], x_scale=XS) for d in (1.0, 1.15, 1.3)), key=lambda b: b.cost); return 2 * b.cost, b.x, np.sqrt(np.diag(np.linalg.pinv(b.jac.T @ b.jac)))
c0, p0, e0 = ckm(); sd = math.degrees(e0[3]); print(f"free CKM chi2 {c0:.2f}, phase {math.degrees(p0[3]):.1f} +- {sd:.2f} deg, alpha {T.tri(mixing(*p0[:3], delta=p0[3]))[1]:.1f}"); out["free"] = dict(chi2=c0, phase_err=sd)
tiny = 1e-3
def phase_rule(nm, con): c, p, e = ckm(con); bf = .5 * 360 / (math.sqrt(2 * math.pi) * sd) * math.exp(-(c - c0) / 2); out[nm] = dict(dchi2=c - c0, bf=bf); print(f"{nm:44s} dchi2 {c-c0:6.2f}  Bayes factor {bf:9.2f}"); return bf
def size_rule(nm, con, slog): c, p, e = ckm(con); w = math.log(1e3) / (math.sqrt(2 * math.pi) * slog); bf = w * math.exp(-(c - c0) / 2); out[nm] = dict(dchi2=c - c0, bf=bf); print(f"{nm:44s} dchi2 {c-c0:6.2f}  Bayes factor {bf:9.2f}"); return bf
print("QUARKS"); s_sd, s_uc = .018 / 2, .05 / 2
phase_rule("alpha = 90 deg", lambda p: [(T.tri(mixing(*p[:3], delta=p[3]))[1] - 90) / .05]); size_rule("|Vus| = sqrt(md/ms)  (Gatto-Sartori-Tonin)", lambda p: [(math.log(p[0]) + .5 * math.log(msd)) / s_sd], math.hypot(s_sd, .003)); size_rule("|Vub/Vcb| = sqrt(mu/mc)", lambda p: [(math.log(p[2] / p[1]) - .5 * math.log(muc)) / s_uc], math.hypot(s_uc, .035)); size_rule("|Vtd/Vts| = sqrt(md/ms)", lambda p: [(math.log(abs(mixing(*p[:3], delta=p[3])[2, 0] / mixing(*p[:3], delta=p[3])[2, 1])) + .5 * math.log(msd)) / s_sd], math.hypot(s_sd, .015))
V = {}
for nm in ("ninety", "democratic", "flux"):
    for i in (0, 3, 4, 8, 11, 12):
        q = json.load(open(os.path.join(ROOT, "data", f"toe_pass13005_quark_{i}.json")))[nm]; c, p, e = ckm(lambda p, q=q: [(T.tri(mixing(*p[:3], delta=p[3]))[1] - q["alpha"][0]) / q["alpha"][1]]); V[nm, i] = (c - c0, .5 * 360 / (math.sqrt(2 * math.pi) * math.hypot(sd, q["alpha"][1])) * math.exp(-(c - c0) / 2))
for nm in ("ninety", "democratic", "flux"): m = float(np.mean([V[nm, i][1] for i in (0, 3, 4, 8, 11, 12)])); out["CP2 " + nm] = dict(per_version={i: V[nm, i] for i in (0, 3, 4, 8, 11, 12)}, bf=m); print(f"CP2 three points, {nm:10s}: dchi2 by version", {i: round(V[nm, i][0], 1) for i in (0, 3, 4, 8, 11, 12)}, f"average Bayes factor {m:.1f}")
print("NEUTRINOS"); g = np.arange(0, 360, 1.)
for tb in (False, True): L = np.exp(-np.array([ddelta(d, tb) for d in g]) / 2).mean(); out[f"delta_{tb}"] = {k: math.exp(-ddelta(v, tb) / 2) / L for k, v in (("350", 350), ("10", 10), ("180", 180), ("270", 270), ("90", 90))}; print("  delta factors", "with tables" if tb else "without tables", {k: round(v, 2) for k, v in out[f"delta_{tb}"].items()})
xs = np.linspace(.4, .62, 2201); pr = np.interp(xs, [.43, .44, .45, .46, .47, .48, .49, .5, .512, .525, .54, .5475, .56, .57, .58, .59], [15, 9.3, 4.7, 1.9, .4, 0, .15, .7, 1., .75, .3, .3, 1.6, 4.5, 8.5, 15]); A = np.trapezoid(np.exp(-pr / 2), xs); s23 = lambda v: math.exp(-float(np.interp(v, xs, pr)) / 2) / A; g12 = lambda v: math.exp(-((v - .3039) / .0055) ** 2 / 2) / (math.sqrt(2 * math.pi) * .0055); s13 = .0224; d = out["delta_False"]
R = {"mu-tau reflection (s23^2 = 1/2, delta = +-90)": s23(.5) * .5 * (d["270"] + d["90"]), "maximal s23 only": s23(.5), "TM1: s12^2 = 1 - (2/3)/(1 - s13^2)": g12(1 - 2 / 3 / (1 - s13)), "TM2: s12^2 = (1/3)/(1 - s13^2)": g12(1 / 3 / (1 - s13)), "s12^2 = 1/3": g12(1 / 3), "s13 = sin(theta_C)/sqrt 2": math.exp(-((s13 - .2252 ** 2 / 2) / .00055) ** 2 / 2) / (math.sqrt(2 * math.pi) * .00055), "CP conservation (delta = 0 or 180)": .5 * (math.exp(-2.5) / np.exp(-np.array([ddelta(v) for v in g]) / 2).mean() + d["180"]), "CP2 real sizes: 2 relations x delta = +-10": 84 / 3 * .5 * (d["350"] + d["10"])}
for k, v in R.items(): out[k] = float(v); print(f"{k:50s} Bayes factor {v:8.2f}")
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13005_race.json"), "w"), indent=1, default=float)
