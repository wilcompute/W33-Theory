"""Pass 13005: shape (th12, th23, f) of version 12 with equal down sizes and an exact right angle, quark data only, loops on."""
import math
from toe_pass13005_common import *
from scipy.optimize import least_squares
def shape():
    x, a = H.start(12); sg = np.sign(x[15]); rows = [k for k, n in enumerate(H.NAM) if n not in ("s12", "s13", "s23", "r", "mmu/me", "mtau/mmu", "mtau", "dm31")]
    def f(p): z = x.copy(); z[:6] = p[:6]; z[6] = z[7] = p[6]; z[8] = p[7]; z[15] = sg * math.pi / 2; return H.model(z, *a, 1)[rows]
    b = least_squares(f, np.r_[x[:6], (x[6] + x[7]) / 2, x[8]], x_scale="jac", max_nfev=60, diff_step=1e-5); return b.x[:3]
