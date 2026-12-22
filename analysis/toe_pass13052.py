"""Pass 13052, part B.  Origin of the deviation eps from the hexagonal point.  One rotation-breaking field with a single Z2 character pushes
the shape linearly (Pass 13035); each neutral hypermultiplet with the Z3 R twist adds curvature 4 (k_p - k_3) (Pass 13038).  Balance:
eps = (4 c |grad E_Z2|) / (4 (k_p - k_3) N), N = H0 - T - V0 - 3, with c an O(1) factor for the twisted multiplet's boson-fermion
content.  Compute |grad E_Z2| and k_p - k_3 at omega directly and evaluate eps and the implied S step T = ln(sqrt3/eps) for the E6
contents of Pass 13044."""
import json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
w = np.exp(2j * np.pi / 3)
def E(tau, a, b, N, s=3, R=60):
    m, n = np.meshgrid(np.arange(-R, R + 1), np.arange(-R, R + 1), indexing="ij"); z = m + n * tau; mask = (m != 0) | (n != 0)
    return float(np.sum(np.cos(2 * np.pi * (a * m + b * n) / N)[mask] * tau.imag ** s / np.abs(z[mask]) ** (2 * s)))
h = 1e-5
gx = (E(w + h, 1, 0, 2) - E(w - h, 1, 0, 2)) / (2 * h); gy = (E(w + 1j * h, 1, 0, 2) - E(w - 1j * h, 1, 0, 2)) / (2 * h); grad = math.hypot(gx, gy)
def curv(a, b, N):
    return (E(w + h * 10, a, b, N) + E(w - h * 10, a, b, N) - 2 * E(w, a, b, N)) / (h * 10) ** 2
kp, k3 = curv(0, 0, 1), curv(1, 1, 3)
O["grad_Z2"] = grad; O["k_p"] = kp; O["k_3"] = k3
print(f"|grad E_Z2(1,0)| at omega = {grad:.3f};  k_p = {kp:.3f}, k_3 = {k3:.3f} (k_p - k_3 = {kp - k3:.3f})")
d44 = json.load(open(os.path.join(ROOT, "data", "toe_pass13044.json")))
rows = []
for s in d44["gs_E6"]:
    Nn = s["H0"] - 1 - 0 - 3
    if Nn <= 0: continue
    eps = grad / ((kp - k3) * Nn)            # c = 1
    rows.append(dict(n27=s["n27"], n78=s["n78"], H0=s["H0"], N=Nn, eps=eps, T=math.log(math.sqrt(3) / eps)))
O["contents"] = rows
for r in rows: print(f"E6 ({r['n27']},{r['n78']}): H0 = {r['H0']:3d}, N = {r['N']:3d}: eps = {r['eps']:.2e}, implied step T = ln(sqrt3/eps) = {r['T']:.2f}")
O["needed"] = dict(eps=3.59e-3, T=6.18, N_for_c1=grad / ((kp - k3) * 3.59e-3))
print(f"needed eps 3.59e-3 (T = 6.18) <-> N = {O['needed']['N_for_c1']:.0f} at c = 1")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13052.json"), "w"), indent=1, default=str)
