"""Pass 13185 D: heavy quark mass and axion scale f: m = y f.  dark matter from the axion (start angle t, before growth ends): share .12 (t^2) (f/5e11)^1.165 ~ .12 wanted (usual estimate); star limit f > 4e8 GeV.  6 walls: the symmetry must break before the fast growth.  then jitter of the angle: H < pi * f t * sqrt(.04 * 2.1e-9) * ..."""
import json
import numpy as np
m = 8.2e7; o = dict(rows=[])
for t in (.01, .1, 1., 2.5): f = 5e11 * t ** (-2 / 1.165); y = m / f; o["rows"].append(dict(angle=t, f=f, axion_mass_ueV=5.7 * 1e12 / f, coupling=y, powers_of_16=float(-np.log(y) / np.log(16)), H_max_GeV=float(np.pi * f * t * np.sqrt(.038 * 2.1e-9))))
o["f_if_coupling_one_16_cubed"] = m * 16 ** 3; o["H_from_circle_GeV"] = json.load(open("../data/toe_pass13185_grow.json"))["H_GeV"] if __import__("os").path.exists("../data/toe_pass13185_grow.json") else None
print(json.dumps(o)); json.dump(o, open("../data/toe_pass13185_axion.json", "w"), indent=1)
