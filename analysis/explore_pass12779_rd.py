r"""Pass 12779 (hook): the SM code allows only CHARGED scalar four-fermion components (Pass 12779 theorem) -- scalar charged currents
(b -> c tau nu: C_SL from O_lequ-type, C_SR from O_ledq-type) without their SU(2) neutral partners.  Is the present b -> c tau nu pattern
scalar-like?  Fit R(D), R(D*) (2026 combination: 0.337 +- 0.022, 0.262 +- 0.010, rho = -0.51; SM 0.298 +- 0.004, 0.254 +- 0.005) with
scalar-only Wilson coefficients, using the standard numerical dependences (Blanke et al. 2019 style):
  R(D)/SM  = 1 + 1.49 Re C_S + 1.02 |C_S|^2,   C_S = C_SR + C_SL
  R(D*)/SM = 1 - 0.11 Re C_P + 0.04 |C_P|^2,   C_P = C_SR - C_SL
  BR(B_c -> tau nu) = 0.022 |1 + 4.3 C_P|^2  (bound <= 0.30 conservative, <= 0.60 relaxed).
Compare chi^2 of SM, scalar-only (real), and a vector-like control C_VL (R(D), R(D*) both x |1 + C_VL|^2).
usage: py -3 analysis/explore_pass12779_rd.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
obs = np.array([0.337, 0.262]); sig = np.array([0.022, 0.010]); rho = -0.51
sm = np.array([0.298, 0.254]); smerr = np.array([0.004, 0.005])
Cov = np.array([[sig[0]**2 + smerr[0]**2, rho*sig[0]*sig[1]], [rho*sig[0]*sig[1], sig[1]**2 + smerr[1]**2]]); Ci = np.linalg.inv(Cov)
chi2 = lambda pred: float((obs - pred) @ Ci @ (obs - pred))
def scal(cs, cp): return sm * np.array([1 + 1.49 * cs + 1.02 * cs**2, 1 - 0.11 * cp + 0.04 * cp**2])
bc = lambda cp: 0.022 * (1 + 4.3 * cp)**2
CS = np.linspace(-1.5, 1.0, 1001); CP = np.linspace(-1.5, 1.0, 1001)
best = None
for lim in (0.30, 0.60):
    b = None
    for cs in CS:
        for cp in CP[::4]:
            if bc(cp) > lim: continue
            x = chi2(scal(cs, cp))
            if b is None or x < b[0]: b = (x, cs, cp)
    print(f"scalar-only, BR(B_c->tau nu) <= {lim}: chi2 {b[0]:.2f} at C_S={b[1]:.3f}, C_P={b[2]:.3f} (C_SR={0.5*(b[1]+b[2]):.3f}, C_SL={0.5*(b[1]-b[2]):.3f}), BR {bc(b[2]):.3f}")
    best = best or b
x0 = chi2(sm); print(f"SM chi2 {x0:.2f} (2 dof)")
cv = np.linspace(-0.2, 0.2, 4001); xv = [chi2(sm * (1 + c)**2) for c in cv]; j = int(np.argmin(xv))
print(f"vector-like C_VL control: chi2 {xv[j]:.2f} at C_VL={cv[j]:.3f}")
# R(D*) single-scalar-only lines
for lab, f in (("C_SR only", lambda c: scal(c, c)), ("C_SL only", lambda c: scal(c, -c))):
    xs = [(chi2(f(c)), c) for c in np.linspace(-1, 1, 4001) if bc(c if lab == "C_SR only" else -c) <= 0.30]
    m = min(xs); print(f"{lab}: chi2 {m[0]:.2f} at {m[1]:.3f}")
json.dump(dict(chi2_SM=x0, scalar_best=dict(chi2=best[0], C_S=best[1], C_P=best[2]), vector_best=dict(chi2=xv[j], C_VL=float(cv[j]))),
          open(os.path.join(ROOT, "data", "explore_pass12779_rd.json"), "w"), indent=1)
