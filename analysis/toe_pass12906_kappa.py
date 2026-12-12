"""Pass 12906 (Claude track): the natural size of the hybrid's couplings, and the kappa = 0 vacuum.
 (1) IR focusing: start the 45 + 54 couplings at the cutoff (M_Pl) with lambda, |kappa| log-uniform in [0.1, sqrt(4 pi)], run DOWN to the heavy
     scale 4.1e16 with the one-loop RGEs of Pass 12905 (p45 = 19.2 lam^2, p54 = 8 lam^2 + 100.8 kap^2, C(45) = 8, C(54) = 10, SO(10) b = +7).
     The quasi-fixed point gamma_54 = 0 (100.8 kap^2 + 8 lam^2 = 40 g^2) sets kappa's natural size. Then a threshold scan (Pass 12904
     thr_yuk: one loop + two-loop gauge + two-loop Yukawa) with these induced couplings, mu uniform [-3, 3], v_H/a log-uniform [0.03, 30].
 (2) kappa = 0: no symmetry can forbid tr S^3 while keeping S^2, Sigma^2 and Sigma^2 S (2q_S = 0 and 2q_Sigma + q_S = 0 with 2 q_Sigma = 0 force
     q_S = 0, so 3 q_S = 0; R-symmetries are excluded, Pass 12904), but SUSY non-renormalisation keeps kappa = 0 to all orders (beta_kappa
     is proportional to kappa): technically natural. Vacuum a^2 = 2 mu s/(0.4 lam), s = -m/lam (needs mu < 0 for lam > 0). Checked: 30 zero modes,
     then the same threshold scan with lambda log-uniform [0.1, 1.25] (perturbative to M_Pl).
usage: py -3 analysis/toe_pass12906_kappa.py   (~5 min)"""
import json, math, os, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "toe_pass12904_hybrid.py"), encoding="utf-8").read()
src = src[:src.index("rng = np.random.default_rng(12902); rows = []")]
G4 = {"__file__": os.path.join(HERE, "toe_pass12904_hybrid.py"), "__name__": "p12904"}
exec(compile(src, "toe_pass12904_hybrid_head", "exec"), G4)
thr_yuk, vacuum = G4["thr_yuk"], G4["vacuum"]
T0 = time.time(); res = {}
a45, a54, b54 = 19.2, 8.0, 100.8; aGinv0, bG = 23.16, 7.0; tmax = math.log(2.4e18 / 4.1e16)


def run_down(lam, kap, n=800):
    """from M_Pl (t = tmax) down to the heavy scale (t = 0); returns couplings at the heavy scale"""
    t, dt = tmax, tmax / n; l, k = lam, kap
    for _ in range(n):
        g2 = 4 * math.pi / (aGinv0 - bG * t / (2 * math.pi))
        g45 = (0.5 * a45 * l * l - 16 * g2) / (16 * math.pi ** 2); g54 = (0.5 * (a54 * l * l + b54 * k * k) - 20 * g2) / (16 * math.pi ** 2)
        l, k = l - dt * l * (2 * g45 + g54), k - dt * 3 * k * g54; t -= dt
    return l, k


g2G = 4 * math.pi / aGinv0
kfp = math.sqrt(40 * g2G / b54); print(f"(1) gamma_54 = 0 line at lam = 0: kappa* = {kfp:.3f} (at the heavy scale, g^2 = {g2G:.3f})")
rng = np.random.default_rng(12906)
ind = []
for _ in range(4000):
    lP, kP = math.exp(rng.uniform(math.log(0.1), math.log(math.sqrt(4 * math.pi)))), math.exp(rng.uniform(math.log(0.1), math.log(math.sqrt(4 * math.pi))))
    ind.append((lP, kP) + run_down(lP, kP))
ind = np.array(ind)
pk = np.percentile(ind[:, 3], [5, 50, 95]); pl = np.percentile(ind[:, 2], [5, 50, 95])
print(f"(1) couplings at M_GUT from a log-flat prior at M_Pl: kappa 5/50/95% = {pk[0]:.3f}/{pk[1]:.3f}/{pk[2]:.3f}; lambda = {pl[0]:.3f}/{pl[1]:.3f}/{pl[2]:.3f}")
print(f"(1) fraction of the M_Pl prior focused into kappa in [0.3, 0.5]: {np.mean((ind[:, 3] > 0.3) & (ind[:, 3] < 0.5)):.0%}")
res["ir_focus"] = dict(kappa_star=kfp, kappa_pct=pk.tolist(), lambda_pct=pl.tolist(), frac_kappa_0p3_0p5=float(np.mean((ind[:, 3] > 0.3) & (ind[:, 3] < 0.5))))


def scan(sampler, n, seed, label):
    rg = np.random.default_rng(seed); rows = []; tried = 0; bad_zero = 0
    while len(rows) < n and tried < 20 * n:
        tried += 1
        lam, kap, mu = sampler(rg); r = math.exp(rg.uniform(math.log(0.03), math.log(30)))
        if vacuum(1.0, mu, lam, kap) is None: continue
        o = thr_yuk(1.0, mu, lam, kap, r)
        if o is None: bad_zero += 1; continue
        o.update(lam=lam, kap=kap, mu=mu, r=r); rows.append(o)
    yl = np.array([o["zero_modes_light"] for o in rows]); yh = np.array([o["zero_modes_heavy"] for o in rows])
    out = dict(n=len(rows), vacua_rejected_zero_modes=bad_zero, frac=[float(np.mean(np.abs(yl) < 0.5)), float(np.mean(np.abs(yh) < 0.5))],
               median=float(np.median(yl)), F=[float(np.mean(np.exp(-yl ** 2 / 0.18))), float(np.mean(np.exp(-yh ** 2 / 0.18)))],
               rows=[{k: o[k] for k in ("lam", "kap", "mu", "r", "zero_modes_light", "zero_modes_heavy", "gauge2")} for o in rows])
    print(f"({label}) n = {len(rows)} (rejected for != 30 zero modes: {bad_zero}): |delta| < 0.5 in {out['frac'][0]:.0%} / {out['frac'][1]:.0%} "
          f"(Goldstones light / heavy), median {out['median']:+.2f}, F(0.3) = {out['F'][0]:.3f} / {out['F'][1]:.3f}  ({time.time() - T0:.0f} s)")
    return out


def s_focus(rg):
    i = rg.integers(len(ind)); return float(ind[i, 2]), float(ind[i, 3]) * rg.choice([-1, 1]), rg.uniform(-3, 3)


res["scan_focus"] = scan(s_focus, 500, 12906, "1")


def s_k0(rg):
    return math.exp(rg.uniform(math.log(0.1), math.log(1.25))), 0.0, rg.uniform(-3, 0)


# the kappa = 0 vacuum itself: zero modes at one point
o0 = thr_yuk(1.0, -1.3, 0.8, 0.0, 1.0)
print(f"(2) kappa = 0 point (mu, lam) = (-1.3, 0.8): {'30 zero modes, accepted' if o0 else 'REJECTED (zero modes != 30)'}")
res["scan_kappa0"] = scan(s_k0, 500, 12907, "2")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12906_kappa.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12906_kappa.json ({time.time() - T0:.0f} s)")
