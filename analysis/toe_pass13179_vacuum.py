"""Pass 13179 B: the cosmological term.  (1) ladder of what is left, step by step, in units of the seen value.  (2) -log det(1-W) is the MEAN NUMBER of closed walks of a random soup (Poisson).  If the number of walks is given, as for a world made of countable records, the mean does not gravitate; its random error sqrt(number) does: rho_rms = sqrt(n/V4), n = walks per unit four-volume, V4 = four-volume of our past.  (Sorkin's idea; here n is fixed by t, and t by Newton's constant.)
 content: 3 x 27 + 78 with partners: 162+156 boson and as many fermion fields.  net curvature number 9 -> G = 8 t/pi."""
import json
import numpy as np
from scipy.integrate import quad, cumulative_trapezoid
from scipy.special import zeta, erf
MP, Mr = 1.2209e19, 2.4353e18; H0 = 67.4 * 2.1332e-44; Om, Or = .315, 9.1e-5; OL = 1 - Om - Or; obs = OL * 3 * H0 ** 2 * Mr ** 2; t = np.pi / 8 / MP ** 2; f = 636; w = zeta(3) / 32 / np.pi ** 2 / t ** 2
a = np.exp(np.linspace(np.log(1e-8), 0, 40001)); H = np.sqrt(Om / a ** 3 + Or / a ** 4 + OL); eta = cumulative_trapezoid(1 / (a * H), np.log(a), initial=0); r = eta[-1] - eta; V4 = np.trapezoid(a ** 3 * 4 * np.pi / 3 * r ** 3 / H, np.log(a)) / H0 ** 4
n = f * w; rms = np.sqrt(n / V4); L = {}
L["no partners: one field"] = w
for M in (13e3, 73e3): L[f"partners at {M/1e3:.0f} TeV, mismatch M^2/t per field"] = M ** 2 / (192 * t); L[f"partners at {M/1e3:.0f} TeV, squares balanced: M^4/64pi^2"] = M ** 4 / 64 / np.pi ** 2; L[f"partners at {M/1e3:.0f} TeV, only through gravity: (M^2/Mred)^4"] = (M * M / Mr) ** 4
L["number of walks given: random error"] = rms
for k, v in L.items(): print("%-62s rho/seen = %.2e" % (k, v / obs))
s = rms / obs; rng = np.random.default_rng(0); x = rng.normal(0, s, 4000000); lim = {b: float((abs(x[(x > -b) & (x < b)]) < 1).mean()) for b in (10, 50, 200)}
M_need = (obs ** .25 * Mr) ** .5
crit = 3 * H0 ** 2 * Mr ** 2
d = dict(rms_over_critical=rms / crit, rms_meV=rms ** .25 * 1e12, seen_meV=obs ** .25 * 1e12, V4_H4=V4 * H0 ** 4, walks_per_planck_volume=n / MP ** 4, rms_over_seen=s, chance_below_seen=float(erf(1 / s / 2 ** .5)), chance_below_seen_if_galaxies_form=lim, partner_mass_for_gravity_only_TeV=M_need / 1e3, ladder={k: v / obs for k, v in L.items()}); print({k: v for k, v in d.items() if k != "ladder"}); json.dump(d, open("../data/toe_pass13179_vacuum.json", "w"), indent=1, default=float)
