"""Pass 12917 (Claude track): why does the Higgs quartic vanish at mu0? The sqrt(v M_Pl) coincidence in both Planck-mass conventions.
 Prior art: Passes 12684, 12696-12698, 12723 tested lambda(sqrt(v M_Pl)) = 0 with the non-reduced M_Pl = 1.22e19 GeV (5.5e10 GeV, needs
 M_t = 172.57; look-elsewhere 12% over ~8 candidate scales). Here: the top mass that puts mu0 exactly at sqrt(v M) for the non-reduced and the
 reduced (2.435e18) Planck mass, at alpha_s = 0.1180 and 0.1183, against the two current top-mass interpretations (toponium 172.80(26), direct
 172.56(31)). v = 246.22 GeV.
usage: py -3 analysis/toe_pass12917_round.py   (~1 min)"""
import json, math, os
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
exec(src, G3)
mu0 = G3["mu0"]
v = 246.22
targets = {"non-reduced M_Pl 1.221e19": math.sqrt(v * 1.221e19), "reduced M_Pl 2.435e18": math.sqrt(v * 2.435e18)}
rows = []
for lab, T in targets.items():
    for a_s in (0.1180, 0.1183):
        mt = brentq(lambda m: math.log(mu0(m, a3=a_s)) - math.log(T), 171.8, 173.6, xtol=1e-4)
        pulls = {"toponium 172.80(26)": (mt - 172.80) / 0.26, "direct 172.56(31)": (mt - 172.56) / 0.31}
        rows.append(dict(convention=lab, target_GeV=T, alpha_s=a_s, Mt_needed=mt, pulls=pulls))
        print(f"{lab:26s} sqrt(v M) = {T:.3e} GeV, alpha_s {a_s}: needs M_t = {mt:.3f} GeV; pull vs toponium {pulls['toponium 172.80(26)']:+.1f} sigma, "
              f"vs direct {pulls['direct 172.56(31)']:+.1f} sigma")
res["coincidence"] = rows
res["verdict"] = ("each Planck convention matches one top-mass interpretation within 1 sigma, so the coincidence cannot select between them and "
                  "doubling the conventions doubles the trials factor (Pass 12698's ~12% becomes ~25%): no evidence that mu0 is set by sqrt(v M_Pl)")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12917_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12917_round.json")
