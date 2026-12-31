"""collect the light runs: weighted means over seeds, and the largest rest energy still allowed"""
import glob, json, re
import numpy as np
D = {}
for f in glob.glob("../data/toe_pass13165_light_*_*.json"):
    r = json.load(open(f))
    if r["sweeps"] >= 3000: D.setdefault(r["beta"], []).append(r)
out = []
for b in sorted(D):
    row = dict(beta=b, seeds=len(D[b]), waves=[])
    for a in (0, 1):
        w = [r["waves"][a] for r in D[b]]; e = dict(p=w[0]["p"], massless=w[0]["massless"])
        for t in (0, 1):
            x = np.array([z["energy"][t] for z in w]); s = np.array([z["error"][t] for z in w]); k = np.isfinite(x) & np.isfinite(s) & (s < .5)
            e[f"step{t+1}"] = [float((x[k] / s[k]**2).sum() / (1 / s[k]**2).sum()), float((1 / s[k]**2).sum() ** -.5)] if k.any() else None
        row["waves"].append(e)
    z = row["waves"][0]["step2"]
    if z:
        up = z[0] + 2 * z[1]; row["rest_energy_below"] = float(2 * np.arcsinh(np.sqrt(max(0, np.sinh(up / 2)**2 - np.sin(np.pi / 8)**2))))
    out.append(row)
json.dump(out, open("../data/toe_pass13165_light.json", "w"), indent=1)
for r in out: print(r)
