"""Pass 12750 (2): combine the AS-vs-floor draws into the y' precision needed for a 3 sigma discrimination, including the absolute prediction
uncertainty: diff >= 3 sqrt(sigma_y^2 + sigma_pred^2), sigma_pred = floor spread (inputs).
usage: py -3 analysis/explore_pass12750_ascombine.py"""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = []
for m in (1740, 4000):
    for sc in ("today", "fcc"):
        r = json.load(open(os.path.join(ROOT, "data", f"explore_pass12750_asfloor_{m}_{sc}.json")))
        sp = max(r["floor_std"], r["AS_std"]); need = (r["diff_mean"] / 3) ** 2 - sp ** 2
        r["sigma_pred"] = sp; r["sigma_y_for_3sigma_abs"] = math.sqrt(need) if need > 0 else None
        rows.append(r)
        print(f"M {m/1e3:.2f} TeV, {sc:5s}: floor {r['floor_mean']:.3f} +- {r['floor_std']:.3f}, AS {r['AS_mean']:.3f} +- {r['AS_std']:.3f}, "
              f"gap {r['diff_mean']:.3f} +- {r['diff_std']:.4f}; y' precision for 3 sigma: {r['sigma_y_for_3sigma_abs'] if r['sigma_y_for_3sigma_abs'] else 'impossible'}")
json.dump(dict(rows=rows, verdict="today the absolute floor is uncertain by 0.025-0.041, so AS vs criticality cannot be separated at 3 sigma at any y' "
                                  "precision; with FCC-ee inputs (M_t +-0.04, alpha_s +-0.0002) a y' measurement at +-0.016-0.018 separates them"),
          open(os.path.join(ROOT, "data", "explore_pass12750_ascombine.json"), "w"), indent=1)
