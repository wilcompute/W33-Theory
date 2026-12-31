"""Pass 13166 E: what would have to be hidden in clusters?  84 CLASH points; law of galaxies with their unit; needed weight / seen weight,
its density, and the lightest particle that can be packed that densely (Pauli: at most one per cell of place and speed)."""
import json, sys
import numpy as np
from scipy.optimize import brentq
from toe_pass13164_sky import clash
A0, G, MSUN, KPC, HB, C, EV = 1.2e-10, 6.674e-11, 1.989e30, 3.0857e19, 1.0546e-34, 2.998e8, 1.602e-19
law = lambda g: g / (1 - np.exp(-np.sqrt(g / A0)))
P, info = clash(sys.argv[1]); keys = list(dict.fromkeys(q[0] for q in P)); rows = []
for k in keys:
    b = np.array([10.0 ** q[1] for q in P if q[0] == k]); o = np.array([10.0 ** q[2] for q in P if q[0] == k])
    need = np.array([brentq(lambda x: law(np.exp(x)) - y, -40, -5) for y in o]); need = np.exp(need); rows.append(dict(place=str(k), points=len(b), needed_over_seen=float(np.median(need / b)), g_missing=float(np.median(need - b)), low=float(np.quantile(need / b, .16)), high=float(np.quantile(need / b, .84))))
r = {str(k): v for k, v in zip(keys, [None] * len(keys))}
rad = [float("".join(c for c in str(k) if c.isdigit()) or 0) for k in keys]
for q, x in zip(rows, rad):
    q["kpc"] = x
    if x:
        M = q["g_missing"] * (x * KPC) ** 2 / G; rho = M / (4 / 3 * np.pi * (x * KPC) ** 3); q["hidden_suns"] = M / MSUN; q["mean_density"] = rho
        v = 2.5e6; q["lightest_particle_eV"] = {g: float((rho * 6 * np.pi**2 * HB**3 / (n * v**3)) ** .25 * C**2 / EV) for g, n in (("three_known_neutrinos", 6), ("one_new_kind", 2))}
json.dump(dict(rows=rows), open("../data/toe_pass13166_clusters.json", "w"), indent=1)
for q in rows: print(q)
