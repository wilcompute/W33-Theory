"""Pass 13057, continuation: follow the authors' de Sitter minimum while the mirror wall flux 2Q/(3 Z (Y V)^2) is switched on with strength
lambda from 0 to 1 (root solve on the gradient, Hessian check at each step).  Where does the minimum disappear, and how does X/Y move?"""
import json, os, sys
import numpy as np
from scipy.optimize import root
sys.path.insert(0, "C:/tmp/paper_2612_30255/vb")
import check_minimum as B
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
j = B.images(2500.0)
def val(x, lam):
    X, Y, U, V, F, W, Z = B.L_REF * np.exp(x[:7])
    t = B.tree(x).sum() + lam * 2 * B.Q / Z / (3 * (Y * V) ** 2) / B.D_REF
    d, _ = B.casimir(x, j); return np.exp(-sum(x[:7])) * (t - d)
def grad(x, lam):
    """analytic: the authors' value_gradient plus the exact derivative of the added wall term (log-length variables)."""
    X, Y, U, V, F, W, Z = B.L_REF * np.exp(x[:7])
    Tw = lam * 2 * B.Q / Z / (3 * (Y * V) ** 2) / B.D_REF
    d, gd = B.casimir(x, j); inner = B.tree(x).sum() + Tw - d
    gi = B.tree_derivatives(x).sum(axis=0) - gd
    gi[1] += -2 * Tw; gi[3] += -2 * Tw; gi[6] += -Tw
    gi[:7] -= inner
    return np.exp(-sum(x[:7])) * gi
def hess(x, lam, h=1e-6):
    H = np.array([(grad(x + h * e, lam) - grad(x - h * e, lam)) / (2 * h) for e in np.eye(len(x))]); return (H + H.T) / 2
x = B.fit(j); out = []
for lam in np.r_[0, np.geomspace(1e-9, 1, 91)]:
    r = root(lambda z: grad(z, lam), x, jac=lambda z: hess(z, lam), tol=2e-10)
    H = hess(r.x, lam); eig = np.linalg.eigvalsh((H + H.T) / 2); L = B.L_REF * np.exp(r.x[:7])
    gmax = float(np.max(np.abs(grad(r.x, lam)))); ok = bool(eig[0] > 0 and gmax < 1e-8 and np.all(np.abs(r.x - x) < 3))
    out.append(dict(lam=float(lam), energy=float(val(r.x, lam)), X_over_Y=float(L[0] / L[1]), min_eig=float(eig[0]), minimum=ok, gmax=gmax, solver=bool(r.success)))
    print(f"lambda {lam:.2e}: minimum {ok}, energy {val(r.x, lam):.4e}, X/Y {L[0]/L[1]:.2f}, min eig {eig[0]:.2e}, |grad| {gmax:.1e}, solver {r.success}", flush=True)
    if not ok: break
    x = r.x
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13057_cont.json"), "w"), indent=1)
