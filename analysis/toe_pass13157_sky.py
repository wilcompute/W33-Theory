"""Pass 13157e: where the slope of the sky does NOT come from.
1. A horizon that grows by its own size alone: S' = dS/dn = f(S), n = steps of growth.  With strength of the ripples = 2/S' (13154): slope below one 1 - n_s = f'(S), waves of space r = 16 e, e = f/(2 S).
   f = A S^a:  1 - n_s = a r / 8  and steps left until it blows up  N = a / ((a - 1)(1 - n_s)).  Two equations, one number a.
   With an old part S0 that takes no part, f = A (S - S0)^a, the first equation is free again; the second stays.
2. Births that shake the world: the extra strength they give to a wave against its pitch.  Extra ~ (pitch)^m on top of the vacuum; the sky would need m = -(1 - n_s) = -.03.
usage: sky.py"""
import glob
import json

import numpy as np

SKY = {"CMB alone (2512.10613)": (0.9682, 0.0032), "CMB with galaxy maps (2512.10613)": (0.9728, 0.0029)}
R = 0.034
rows = []
for nm, (n, d) in SKY.items():
    s = 1 - n
    for N in (50, 60):
        x = N * s
        a = x / (x - 1)
        lo, hi = [N * q / (N * q - 1) for q in (s + 2 * d, s - 2 * d)]
        rows.append(dict(data=nm, steps_left=N, power=a, power_range=[lo, hi], waves_of_space=8 * s / a, least_in_range=float(min(8 * q / (N * q / (N * q - 1)) for q in np.linspace(s - 2 * d, s + 2 * d, 99) if N * q > 1)), limit=R))
        print({k: (np.round(v, 3).tolist() if not isinstance(v, str) else v) for k, v in rows[-1].items()})
# direct check of the two formulas by following S' = S^a
for a in (1.5, 2.0, 3.0):
    S, n, h = 1.0, 0.0, 1e-4
    f = lambda q: 0.01 * q**a
    N = 1 / (0.01 * (a - 1))
    e = f(S) / 2 / S
    s = a * f(S) / S
    print("power", a, "steps left", N, "formula", a / ((a - 1) * s), "slope", s, "a r / 8", a * 16 * e / 8)
# noise of births: old rule 'own' of 13156 (loud births), six births, against the same world without
out = []
for a, b in (("0_1_0.01_32_6_own", "0_1_0.01_32_0_best"),):
    A, B = [json.load(open(f"../data/toe_pass13156_grow_{q}_1000.json"))["rows"][-1] for q in (a, b)]
    w, p, w0, p0 = map(np.array, (A["pitch"], A["power"], B["pitch"], B["power"]))
    z = []
    for lo, hi in ((0, 10), (10, 34), (34, 76), (76, 150)):
        z.append([float(w[lo:hi].mean()), float(np.median(p[lo:hi]) - np.median(p0[lo:hi]))])
    z = np.array(z)
    m = np.polyfit(np.log(z[:, 0]), np.log(z[:, 1]), 1)[0]
    out.append(dict(run=a, groups=z.tolist(), power_of_pitch=float(m)))
    print(out[-1])
json.dump(dict(rows=rows, births=out), open("../data/toe_pass13157_sky.json", "w"), indent=1)
