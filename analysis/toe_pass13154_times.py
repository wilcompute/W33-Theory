"""Pass 13154a2: how long do the two bodies need to shrink from .95 to .75 of their first distance?  Floor of texts, smooth periodic box, and Einstein's formula for open space with the same soft bodies:
da/dt = - (64/5) (GM)^3 / 4 / a^3 exp(- 4 w^2 b^2), w^2 = GM / a^3, b = .9.     usage: times.py"""
import glob
import json

import numpy as np

rows = []
for f in sorted(glob.glob("../data/toe_pass13154_spiral_*.json")):
    q = json.load(open(f))
    r = []
    for n in ("texts_", "smooth_"):
        a, d = np.array(q[n + "track"]), q["distance"]
        s = d * a[0, 2] / a[:, 2]  # size from the energy of the orbit
        w = max(1, int(4 / (a[1, 0] - a[0, 0])))
        s = np.convolve(np.pad(s, w, "edge"), np.ones(2 * w + 1) / (2 * w + 1), "valid")
        t = [np.interp(-z * d, -s[: np.argmax(s < z * d) + 1], a[: np.argmax(s < z * d) + 1, 0]) for z in (0.95, 0.75)]
        r.append(float(t[1] - t[0]))
    a = np.linspace(0.75 * d, 0.95 * d, 2001)
    y = a**3 / (64 / 5 * q["GM"] ** 3 / 4) * np.exp(4 * 0.81 * q["GM"] / a**3)
    r.append(float(((y[1:] + y[:-1]) / 2 * np.diff(a)).sum()))
    rows.append(dict(texts=q["texts"], seed=q["seed"], wavelength=q["wavelength"], floor=r[0], box=r[1], open=r[2]))
    print(rows[-1])
z = np.array([[r["floor"] / r["box"], r["floor"] / r["open"]] for r in rows])
print("mean", z.mean(0), "scatter", z.std(0, ddof=1))
json.dump(dict(rows=rows, mean=z.mean(0).tolist(), scatter=z.std(0, ddof=1).tolist()), open("../data/toe_pass13154_times.json", "w"), indent=1)
