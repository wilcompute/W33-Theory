"""Pass 13149e: temperature of the hole of toe_pass13149_hole.  Hawking 1974: T = kappa / 2 pi, kappa = growth of the clock rate per metre at the place
where clocks stop; smooth hole of mass m: kappa = 1/(4 m).  From the clocks and stretching of the block hole, straight line through the two rows on
either side of the stop.  usage: heat.py"""
import glob
import json

import numpy as np

out = []
for f in sorted(glob.glob("../data/toe_pass13149_hole_*_*_*.json")):
    q = json.load(open(f))
    if q["stop_radius"] is None:
        continue
    a = np.array(q["rows"])
    r = a[:, 0]
    b = q["stop_radius"]
    k = int(np.searchsorted(r, b))
    s = slice(k - 1, k + 2)
    N, psi = np.polyfit(r[s], a[s, 1], 2), np.polyfit(r[s], a[s, 3], 2)
    kap = float(np.polyval(np.polyder(N), b) / np.polyval(psi, b) ** 2)
    out.append(dict(file=f[8:], mass=q["mass"], kappa=kap, smooth=1 / (4 * q["mass"]), ratio=kap * 4 * q["mass"]))
    print(out[-1])
json.dump(out, open("../data/toe_pass13149_heat.json", "w"), indent=1)
