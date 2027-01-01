"""Pass 13183 E: height field as part of the E8 field along the torus.  energy |[X,X*]|^2 = exchange of E6 (13181) + exchange of SU(3)_F:
 (1/6 + P/2 - J/2) + (P/2 - 1/6) = P - J/2 for unit X; P = sum |family matrix|^2, J = |cubic|^2.  lowest value?"""
import json
import numpy as np
from scipy.optimize import minimize
import toe_pass13181_force as F
import toe_pass13180_walls as Wl
def parts(X): p = Wl.parts(X, 1., 1., 0., 0.); return float(p[1]), float(p[0])
def f(z):
    n = np.linalg.norm(z); y = z / n; X = (y[:81] + 1j * y[81:]).reshape(27, 3); P, J = parts(X); g = Wl.grad(X, -.5, 1., 0., 0.); g = np.r_[g.real.ravel(), g.imag.ravel()]; return P - J / 2, (g - y * (y @ g)) / n
if __name__ == "__main__":
    r = np.random.default_rng(0); X = r.normal(size=(27, 3)) + 1j * r.normal(size=(27, 3)); X /= np.linalg.norm(X); P, J = parts(X); chk = [float(F.energy(X, 0.)), 1 / 6 + P / 2 - J / 2]
    R = [minimize(f, r.normal(size=162), jac=True, method="L-BFGS-B", options=dict(maxiter=3000, ftol=1e-16, gtol=1e-10)) for _ in range(6)]; o = dict(exchange_check=chk, lowest=[float(z.fun) for z in R]); z = R[0].x / np.linalg.norm(R[0].x); o["P_J_at_lowest"] = parts((z[:81] + 1j * z[81:]).reshape(27, 3)); print(o); json.dump(o, open("../data/toe_pass13183_flat.json", "w"), indent=1)
