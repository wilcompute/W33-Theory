"""Pass 13160f: a grain at two places at once, read by light through gravity alone.
Light that passes at distance b or b + d of a grain M gets phase 4 G M k ln(b) (ordinary bending of light).  So per photon the two places differ by  p = 4 G M k / c^2 * ln((b + d) / b).
(1) check in the number states of light: brightness of the grain's own fringes left = |<light A | light B>| ;  (2) numbers for a proposed grain;  (3) all the old light of the sky as a camera;  (4) the most light a place can hold without becoming a black hole."""
import json

import numpy as np
from scipy.integrate import quad
from scipy.stats import poisson

G, c, hb, kB = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.380649e-23
mP = np.sqrt(hb * c / G)
out = {}
n = np.arange(400)
rows = []
for N, p in ((1, 0.5), (20, 0.1), (100, 0.1)):
    ordinary = abs((poisson.pmf(n, N) * np.exp(1j * p * n)).sum())
    pair = abs((1 + np.exp(1j * p * N)) / 2)  # all N photons together on one of two ways
    rows.append([N, p, float(ordinary), float(np.exp(-N * (1 - np.cos(p)))), float(pair), float(abs(np.cos(N * p / 2)))])
out["fringes_left"] = rows
M, d, b, lam = 1e-14, 2e-4, 2e-4, 1e-6
p = 4 * G * M / c**2 * 2 * np.pi / lam * np.log((b + d) / b)
out["one_photon"], out["photons_needed"] = float(p), float(2 / p**2)
out["energy_needed_J"] = float(2 / p**2 * hb * c * 2 * np.pi / lam)
out["two_grains_phase_in_2_s"] = float(G * M * M * 2.0 / hb * (1 / b - 1 / (b + d)))
# old light, 2.725 K: number passing 1 m^2 s from all sides, mean of k^2
T = 2.725
dens = lambda j: quad(lambda x: x ** (2 + j) / np.expm1(x), 0, 60)[0]
k0 = kB * T / hb / c
nphot = dens(0) * k0**3 / np.pi**2
k2 = k0**2 * dens(2) / dens(0)
def rate(M, d, R):  # loss of fringes per second: sum over ways of passing, closest = R, farthest = the seen world; far away phase = 4GMk d/(b c^2) x (mean of cos^2 = 1/2)
    return nphot * c * k2 * (4 * G * M / c**2) ** 2 * d * d * np.pi * np.log(4e26 / R) / 2
age = 4.35e17
out["camera"] = [[name, M, R, float(rate(M, 1e-3, R) * age), float(rate(M, 1.0, R) * age)] for name, M, R in (("grain of sand", 1e-6, 5e-4), ("person", 70, 0.3), ("ship", 1e8, 50), ("mountain", 1e13, 1e3), ("Moon", 7.3e22, 1.7e6))]
out["mass_seen_to_1_m_in_age"] = float(1 / np.sqrt(rate(1.0, 1.0, 1.0) * age))
# most light in a place of size b: energy b c^4 / 2G; light just fine enough to tell the places: k = 1/d
def least(b, d):  # photons N = (b c^4/2G)/(hb c/d); needs N p^2 / 2 = 1
    N = b * c**4 / (2 * G) * d / (hb * c)
    one = 4 * G / c**2 / d * d / b
    return float(np.sqrt(2 / (N * one**2)) / mP)
out["least_mass_in_Planck_masses"] = [[r, least(r * 1e-4, 1e-4)] for r in (1, 10, 100)]
out["Planck_mass_kg"] = float(mP)
print(json.dumps(out, indent=0))
json.dump(out, open("../data/toe_pass13160_places.json", "w"), indent=1)
