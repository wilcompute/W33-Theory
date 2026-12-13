"""Pass 12952 (Claude track).
 (1) UV principles that favour tan beta = 1, as gauge-top-Yukawa relations in the closure of Passes 12948-12951: N = 2 (Higgs as hypermultiplet partner,
     y = sqrt2 g, c = 1.414), gauge-Higgs unification (y ~ g, c = 1), against finite SU(5) (c = 1.265).
 (2) Kinetic rescue with down quarks and CKM: Y_u = D_Q S D_u, Y_d = D_Q S' D_d with the parallel sign pattern S (up) and an independent zero-diagonal
     pattern S' (down, signs random), shared doublet normalisation D_Q; eps = 0.2; random sampling of (Q, u, d) powers in {0..5}; 7 quark observables.
 (4) 45_H freedom: y_b/y_tau = (x + y)/(x - 3y) for a 5_H : 45_H mixture (Georgi-Jarlskog Clebsch -3); y/x needed for 0.71.
 (6) H27 magnetic families (parallel f209d9867 sec. 9): Y_ii = a h_i, Y_ij = b h_k; shear-invariant version Y = a diag(h_i) for both sectors gives CKM = 1.
     General version: a, b O(1) complex, Higgs vevs h^u_i, h^d_i log-uniform in [1e-5, 1] (hierarchy supplied by vevs); P(7 quark observables) vs the same
     vev freedom with anarchic O(1) matrices. Prior art: Delta(27) from magnetised extra dimensions, 1211.4317, 0812.3534; quark fits 1605.00140.
usage: py -3 analysis/toe_pass12952_round.py   (~5 min)"""
import io, contextlib, itertools, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12949_round.py"), encoding="utf-8").read()
src = src.split("# ---- (1) thresholds")[0]
G = {"__file__": os.path.join(HERE, "toe_pass12949_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
predict = G["predict"]

# ---- (1)
uv = {}
for lab, c in (("finite SU(5) 8/5", math.sqrt(8 / 5)), ("N = 2 hypermultiplet sqrt2", math.sqrt(2)), ("gauge-Higgs unification 1", 1.0)):
    m = predict(c)
    uv[lab] = dict(c=c, Mt_pred=m)
    print(f"(1) {lab}: c = {c:.3f} -> predicted M_t = {m if m is None else round(m, 2)}" + ("" if m else " (outside 171.3-176: excluded; c = 1 needs M_t below the stability boundary)"))
res["uv_principles"] = uv

# ---- quark observables helper
rng = np.random.default_rng(21)
T = [1 / 290, 1 / 600, 1 / 50, 1 / 20, 0.225, 0.042, 0.0037]
def obs(Yu, Yd):
    Uu, su, _ = np.linalg.svd(Yu); Ud, sd, _ = np.linalg.svd(Yd)
    V = np.abs(np.einsum("...ji,...jk->...ik", Uu.conj(), Ud))
    return np.stack([su[..., 1] / su[..., 0], su[..., 2] / su[..., 1], sd[..., 1] / sd[..., 0], sd[..., 2] / sd[..., 1], V[..., 2, 1], V[..., 1, 0], V[..., 2, 0]], -1)
def ok(o, tol=0.5):
    return np.all(np.abs(np.log10(np.maximum(o, 1e-30) / np.array(T))) < tol, axis=-1)

# ---- (2) kinetic rescue with down quarks
S = np.array([[0, -1, 1], [-1, 0, -1], [1, -1, 0]], float)
n = 200000
q = rng.integers(0, 6, (n, 3)); u = rng.integers(0, 6, (n, 3)); d = rng.integers(0, 6, (n, 3))
sg = rng.choice([-1.0, 1.0], (n, 3))
Sd = np.zeros((n, 3, 3)); Sd[:, 0, 1] = Sd[:, 1, 0] = sg[:, 0]; Sd[:, 0, 2] = Sd[:, 2, 0] = sg[:, 1]; Sd[:, 1, 2] = Sd[:, 2, 1] = sg[:, 2]
e = 0.2
DQ = e ** q; Yu = DQ[:, :, None] * S[None] * (e ** u)[:, None, :]; Yd = DQ[:, :, None] * Sd * (e ** d)[:, None, :]
o = obs(Yu, Yd); hit = ok(o)
up_only = np.all(np.abs(np.log10(np.maximum(o[:, :2], 1e-30) / np.array(T[:2]))) < 0.5, axis=-1)
res["kinetic_with_down"] = dict(samples=n, P_up_only=float(up_only.mean()), P_all7=float(hit.mean()),
                                example=None if not hit.any() else dict(Q=q[hit][0].tolist(), u=u[hit][0].tolist(), d=d[hit][0].tolist()))
print(f"(2) kinetic rescue: up-type alone P = {up_only.mean():.3f}; all 7 quark observables (shared D_Q) P = {hit.mean():.4f}; example {res['kinetic_with_down']['example']}")

# ---- (4) 45_H
r = 0.71
yx = (1 - r) / (1 + 3 * r)
res["h45"] = dict(y_over_x=yx, note="y_b/y_tau = (x + y)/(x - 3y) = 0.71 for a 45_H admixture y/x = %.3f" % yx)
print(f"(4) b-tau via a 45_H admixture: y/x = {yx:.3f} gives y_b/y_tau = 0.71 (leaves minimal finite SU(5); finiteness with 45_H not checked)")

# ---- (6) H27
def h27(a, b, h):
    Y = np.zeros(h.shape[:-1] + (3, 3), complex)
    for i in range(3):
        Y[..., i, i] = a * h[..., i]
    for i, j in itertools.permutations(range(3), 2):
        kk = 3 - i - j; Y[..., i, j] = b * h[..., kk]
    return Y
m = 100000
cplx = lambda s: np.exp(rng.normal(0, 0.5, s)) * np.exp(1j * rng.uniform(0, 2 * np.pi, s))
hu = 10 ** rng.uniform(-5, 0, (m, 3)) * np.exp(1j * rng.uniform(0, 2 * np.pi, (m, 3)))
hd = 10 ** rng.uniform(-5, 0, (m, 3)) * np.exp(1j * rng.uniform(0, 2 * np.pi, (m, 3)))
au, bu, ad, bd = cplx(m), cplx(m), cplx(m), cplx(m)
oH = obs(h27(au, bu, hu), h27(ad, bd, hd))
pH = ok(oH).mean()
oD = obs(h27(au, 0 * bu, hu), h27(ad, 0 * bd, hd))  # shear-invariant: diagonal
pD = ok(oD).mean()
Cu, Cd = cplx((m, 3, 3)), cplx((m, 3, 3))
oA = obs(Cu * hu[:, None, :], Cd * hd[:, None, :])  # anarchic O(1) with the same vev hierarchy on columns
pA = ok(oA).mean()
res["H27"] = dict(P_general=float(pH), P_shear_diagonal=float(pD), P_anarchic_same_vevs=float(pA),
                  median_Vus_diagonal=float(np.median(oD[:, 4])))
print(f"(6) H27 texture with free hierarchical vevs: P(7 quark obs) = {pH:.4f}; shear-invariant diagonal version P = {pD:.4f} (median |V_us| {np.median(oD[:, 4]):.1e}); "
      f"anarchic O(1) with the same vevs P = {pA:.4f}")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12952_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12952_round.json")

# ---- (6b) does the general H27 texture fit at all? least squares in log10 over a, b, h (complex) per sector, many starts
from scipy.optimize import least_squares
def resid(p):
    au, bu = p[0] + 1j * p[1], p[2] + 1j * p[3]; ad, bd = p[4] + 1j * p[5], p[6] + 1j * p[7]
    hu = np.array([p[8], 10 ** p[9] * np.exp(1j * p[10]), 10 ** p[11] * np.exp(1j * p[12])])
    hd = np.array([p[13], 10 ** p[14] * np.exp(1j * p[15]), 10 ** p[16] * np.exp(1j * p[17])])
    o = obs(h27(au, bu, hu[None, :])[0][None], h27(ad, bd, hd[None, :])[0][None])[0]
    return np.log10(np.maximum(o, 1e-30) / np.array(T))
best = None
for _ in range(150):
    x0 = np.concatenate([rng.normal(0, 1, 8), [1.0], rng.uniform(-6, 0, 1), rng.uniform(0, 6.28, 1), rng.uniform(-6, 0, 1), rng.uniform(0, 6.28, 1),
                         [1.0], rng.uniform(-6, 0, 1), rng.uniform(0, 6.28, 1), rng.uniform(-6, 0, 1), rng.uniform(0, 6.28, 1)])
    try:
        r_ = least_squares(resid, x0, method="trf", max_nfev=3000)
    except Exception:
        continue
    if best is None or r_.cost < best.cost: best = r_
mx = float(np.max(np.abs(resid(best.x))))
res["H27_fit"] = dict(max_abs_log10_residual=mx, b_over_a_up=float(abs(complex(best.x[2], best.x[3]) / complex(best.x[0], best.x[1]))),
                      b_over_a_down=float(abs(complex(best.x[6], best.x[7]) / complex(best.x[4], best.x[5]))))
print(f"(6b) H27 general texture best fit: max |log10 residual| over 7 quark observables = {mx:.3f}; |b/a| up {res['H27_fit']['b_over_a_up']:.2f}, down {res['H27_fit']['b_over_a_down']:.2f}")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12952_round.json"), "w"), indent=1, default=float)
