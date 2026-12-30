"""Pass 13143b2: put the known charged matter on the floor.  Each Dirac particle of charge Q and rest energy m gives
Q^2 (c + ln(M/m)/(6 pi^2)) to 1/e^2, c = half the constant of the floor (two copies), M = Planck energy; the W pulls the other way, 7/(8 pi^2) ln(M/m_W)
per 1/e^2 (textbook one-loop number; its own floor constant is not known and is left out)."""
import json

import numpy as np

d = json.load(open("../data/toe_pass13143_charge_12.json"))
c = float(np.mean(d["constant"][1:5])) / 2
M = 1.2209e19  # GeV; the floor's unit of length is taken as the Planck length
F = [(1, 1, 0.000511), (1, 1, 0.10566), (1, 1, 1.777), (2 / 3, 3, 0.3), (2 / 3, 3, 1.5), (2 / 3, 3, 173), (1 / 3, 3, 0.3), (1 / 3, 3, 0.5), (1 / 3, 3, 4.8)]
q2 = sum(q * q * n for q, n, _ in F)
one = 4 * np.pi * sum(q * q * n * (c + np.log(M / m) / (6 * np.pi**2)) for q, n, m in F)
w = 4 * np.pi * 7 / (8 * np.pi**2) * np.log(M / 80.4)
el = 4 * np.pi * (c + np.log(M / 0.000511) / (6 * np.pi**2))
r = dict(floor_constant=c, sum_q2=q2, one_electron=el, fermions=one, W=-w, once=one - w, twice=2 * one - w, measured=137.036, electrons_needed=137.036 / el)
# how strongly does the answer depend on the floor's length (unknown)?
r["change_if_floor_ten_times_longer"] = -4 * np.pi * np.log(10) * (2 * q2 / (6 * np.pi**2) - 7 / (8 * np.pi**2))
print({a: round(b, 4) for a, b in r.items()})
json.dump(r, open("../data/toe_pass13143_matter.json", "w"), indent=1)
