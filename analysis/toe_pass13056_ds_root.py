import sys, json, numpy as np
from scipy.optimize import root, minimize
sys.path.insert(0, "C:/tmp/paper_2612_30255/vb")
import check_minimum as B
j = B.images(2500.0); x0 = B.fit(j); lx, ly = np.log(B.L_REF[0]), np.log(B.L_REF[1])
def full(z): return np.r_[z[0] - lx, z[0] - ly, z[1:]]
def grad_red(z):
    x = full(z); v, g = B.value_gradient(x, j); return np.r_[g[0] + g[1], g[2:]]
def val(z): return B.value_gradient(full(z), j)[0]
out = {}
for shift in (0.0, -0.5, 0.5, -1.0, 1.0):
    zstart = np.r_[0.5 * (np.log(B.L_REF[0] * np.exp(x0[0])) + np.log(B.L_REF[1] * np.exp(x0[1]))) + shift, x0[2:]]
    r = root(grad_red, zstart, tol=1e-12)
    z = r.x; g = grad_red(z); v = val(z)
    h = 1e-5; n = len(z); H = np.zeros((n, n))
    for a in range(n):
        e = np.eye(n)[a] * h; H[:, a] = (grad_red(z + e) - grad_red(z - e)) / (2 * h)
    eig = np.linalg.eigvalsh((H + H.T) / 2)
    out[str(shift)] = dict(success=bool(r.success), energy=float(v), XY=float(np.exp(z[0])), max_grad=float(np.max(np.abs(g))), min_eig=float(eig[0]))
    print(shift, out[str(shift)], flush=True)
json.dump(out, open("C:/tmp/toe_wt/data/toe_pass13056_ds_root.json", "w"), indent=1)
