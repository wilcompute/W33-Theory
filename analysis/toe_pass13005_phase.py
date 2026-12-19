"""Pass 13005, part 2.  Neutrino sizes with phases, full joint fit.  Flux rule, published inputs, delta_CP included (solid NuFIT 7.0 profile).  Cases: real (phases from point 1); one phase on size 2; one on size 3; both.   usage: script.py version case   (about 10 to 40 minutes)"""
import json, math, sys
from toe_pass13005_common import *
import toe_pass12999_triangle as T, toe_pass13001_check as Ck
from toe_pass12995_real import delta
from scipy.optimize import least_squares
from scipy.stats import chi2
i, case = int(sys.argv[1]), sys.argv[2]; x, sg, a = base(i); x = x[:15]; np_ = dict(real=0, two=1, three=1, both=2)[case]
def args(p): f = dict(real=(0, 0), two=(p[-1], 0), three=(0, p[-1]), both=(p[-2], p[-1]))[case] if np_ else (0, 0); return a[0], a[1], np.array([a[2][0] * np.exp(1j * f[0]), a[2][1] * np.exp(1j * f[1])])
def res(p):
    try: r, V, U, m, o = H.model(flux(p[:15], sg), *args(p), 0, full=True); d = delta(U, o); r = np.r_[r, math.sqrt(ddelta(d))]; return r if np.all(np.isfinite(r)) else np.full(24, 1e3)
    except (np.linalg.LinAlgError, ValueError): return np.full(24, 1e3)
best = []
G = [()] if not np_ else [(t,) for t in np.radians(np.arange(0, 360, 45))] if np_ == 1 else [(s, t) for s in np.radians(np.arange(0, 360, 90)) for t in np.radians(np.arange(0, 360, 90))]
for g in G:
    for dn in ((0., 0.), (.5, -.5), (-.5, .5)) if np_ else ((0., 0.),):
        z = x.copy(); z[9] += dn[0]; z[10] += dn[1]; b = least_squares(res, np.r_[z, g], x_scale="jac", max_nfev=25, diff_step=1e-4)
        r, V, U, m, o = H.model(flux(b.x[:15], sg), *args(b.x), 0, full=True); K = H.run(Ck.mats(flux(b.x[:15], sg), *args(b.x), 0), .6, 6e16); n = Ck.nums(K); d = delta(U, o) % 360; best.append((2 * b.cost, d, 1e3 * m.sum(), n[7], T.tri(V)[2], T.tri(V)[1], ddelta(d), b.x.tolist(), *np.degrees(b.x[15:]).tolist()))
best.sort(key=lambda q: q[0]); dof = 9 - np_; u = []
for q in best:
    if not any(abs(q[0] - w[0]) < .1 and abs((q[1] - w[1] + 180) % 360 - 180) < 3 for w in u): u.append(q)
print(i, case, "dof", dof); [print(f"   chi2 {q[0]:.1f} p {chi2.sf(q[0],dof):.3f} delta {q[1]:.0f} (cost {q[6]:.1f}) sum {q[2]:.1f} mbb {q[3]:.2f} gamma {q[4]:.1f} alpha {q[5]:.1f} phases", np.round(q[8:], 0)) for q in u[:6]]; json.dump([list(q) for q in u], open(os.path.join(ROOT, "data", f"toe_pass13005_phase_{i}_{case}.json"), "w"), indent=1, default=float)
