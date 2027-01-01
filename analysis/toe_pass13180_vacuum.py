"""Pass 13180 D: can ANY law in which the vacuum term is the random error of a count explain the seen value?  error/volume = A L^(-2-a/2) (Planck units, L = size of our past); a=0 random, a=1 perfectly regular (other track, recordvariance), a<0 bunched.
 As a share of the critical density the error is  s(L) = s0 (L/L0)^(-a/2).  today s0 must be .685; at the microwave sky (z=1090) and at the first nuclei (T=1 MeV) a share of more than 5 per cent is excluded."""
import json
import numpy as np
from scipy.integrate import cumulative_trapezoid
Om, Or = .315, 9.1e-5; OL = 1 - Om - Or; H0 = 67.4 * 2.1332e-44; MP = 1.2209e19
a = np.exp(np.linspace(np.log(1e-12), 0, 60001)); H = np.sqrt(Om / a ** 3 + Or / a ** 4 + OL); x = np.log(a); eta = cumulative_trapezoid(1 / (a * H), x, initial=0)
def V4(k): r = eta[k] - eta[:k + 1]; return np.trapezoid(a[:k + 1] ** 3 * 4 * np.pi / 3 * r ** 3 / H[:k + 1], x[:k + 1])
K = {"today": 60000, "microwave sky": int(np.argmin(abs(a - 1 / 1091))), "first nuclei": int(np.argmin(abs(a - 2.35e-10)))}; L = {k: V4(i) ** .25 / H0 * MP for k, i in K.items()}; h = {k: float(H[i]) for k, i in K.items()}
old = json.load(open("../data/toe_pass13179_vacuum.json")); R0 = old["rms_over_critical"]
def share(p, A, k): return A * L[k] ** (-2 - p / 2) / (h[k] * H0 / MP) ** 2 * 1.
A0 = R0 / share(0, 1., "today"); o = dict(L_planck=L, random=dict((k, share(0, A0, k)) for k in K))
p1 = 2 * np.log(R0 / .685) / np.log(L["today"]); o["nearly_random_exponent"] = p1; o["nearly_random"] = {k: share(p1, A0, k) for k in K}; o["regular_today"] = share(1, A0, "today")
G = np.linspace(-4, 1, 5001); ok = [p for p in G if all(.685 * share(p, 1., k) / share(p, 1., "today") < .05 for k in K if k != "today")]; o["bunching_needed_a_below"] = max(ok) if ok else None; pb = max(ok); o["amplitude_then"] = .685 / share(pb, 1., "today") / A0
print(json.dumps(o, default=float, indent=1)); json.dump(o, open("../data/toe_pass13180_vacuum.json", "w"), indent=1, default=float)
