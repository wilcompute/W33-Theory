"""Pass 12907 (Claude track): how exactly must the hybrid's kappa (tr S54^3) vanish, and can anything enforce it?
 (a) No-go: with one copy each of Sigma (45) and S (54), any symmetry acts on them through one-dimensional characters chi (Pass 12906);
     Sigma^2, S^2 and Sigma^2 S invariant give chi_S^2 = chi_Sigma^2 = chi_Sigma^2 chi_S = 1, hence chi_S = 1 and S^3 is invariant.
     R-symmetries: 2R_S = 2 and 2R_Sigma + R_S = 2 with 2R_Sigma = 2 give R_S = 0 and R_S = 1 (contradiction beyond Z2, Pass 12904).
     Checked by enumeration over Z_N (N <= 60) and Z_N^R. kappa = 0 is therefore only technically natural.
 (b) Planck-suppressed breaking: tr S^4 / M_Pl (allowed by every symmetry, by the same argument) contributes an effective cubic
     kappa_eff = 4 c s / M_Pl around the vacuum (s = <S> scale ~ the heavy scale 4.1e16): kappa_eff ~ 0.07 c.
 (c) Tolerance: Pass 12904 thresholds (one loop + two-loop gauge + two-loop Yukawa) at fixed kappa = 0, 0.01, 0.03, 0.07, 0.15, 0.3, 0.46,
     lambda log-uniform [0.1, 1.25], mu uniform [-3, 3], v_H/a log-uniform [0.03, 30], 200 vacua each; with and without the orbifold DT
     threshold at Lambda R = 12.
usage: py -3 analysis/toe_pass12907_kappa.py   (~8 min)"""
import json, math, os, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
T0 = time.time(); res = {}
# (a)
bad = [N for N in range(2, 61) if any((2 * s) % N == 0 and (2 * t) % N == 0 and (2 * s + t) % N == 0 and (3 * t) % N != 0 for s in range(N) for t in range(N))]
badR = [N for N in range(3, 61) if any((2 * s - 2) % N == 0 and (2 * t - 2) % N == 0 and (2 * s + t - 2) % N == 0 for s in range(N) for t in range(N))]
print(f"(a) Z_N (N <= 60) allowing Sigma^2, S^2, Sigma^2 S but forbidding S^3: {bad}; Z_N^R allowing the three (any S^3): {badR}")
res["no_go"] = dict(ZN_forbidding_S3=bad, ZNR_allowing_the_three=badR)
kap_eff = 4 * 4.1e16 / 2.4e18
print(f"(b) tr S^4/M_Pl with O(1) coefficient c: kappa_eff ~ {kap_eff:.3f} c")
res["planck_kappa_eff_per_c"] = kap_eff
src = open(os.path.join(HERE, "toe_pass12904_hybrid.py"), encoding="utf-8").read()
src = src[:src.index("rng = np.random.default_rng(12902); rows = []")]
G4 = {"__file__": os.path.join(HERE, "toe_pass12904_hybrid.py"), "__name__": "p12904"}
exec(compile(src, "toe_pass12904_hybrid_head", "exec"), G4)
thr_yuk, vacuum = G4["thr_yuk"], G4["vacuum"]
orb = -(6 / 7) * math.log(12) / (2 * math.pi)
tol = {}
for kap in (0.0, 0.01, 0.03, 0.07, 0.15, 0.3, 0.46):
    rg = np.random.default_rng(12907 + int(kap * 1000)); ds = []; tries = 0
    while len(ds) < 200 and tries < 20000:
        tries += 1
        lam = math.exp(rg.uniform(math.log(0.1), math.log(1.25))); mu = rg.uniform(-3, 3); r = math.exp(rg.uniform(math.log(0.03), math.log(30)))
        k_ = kap * rg.choice([-1, 1])
        if vacuum(1.0, mu, lam, k_) is None: continue
        o = thr_yuk(1.0, mu, lam, k_, r)
        if o is None: continue
        ds.append(o["zero_modes_light"])
    d = np.array(ds)
    tol[str(kap)] = dict(n=len(d), frac=float(np.mean(np.abs(d) < 0.5)), frac_orb=float(np.mean(np.abs(d + orb) < 0.5)), median=float(np.median(d)),
                         F=float(np.mean(np.exp(-d ** 2 / 0.18))), F_orb=float(np.mean(np.exp(-(d + orb) ** 2 / 0.18))))
    print(f"(c) |kappa| = {kap:4.2f}: n = {len(d)}, median delta {np.median(d):+.2f}, |delta| < 0.5 in {tol[str(kap)]['frac']:.0%} "
          f"(with orbifold {tol[str(kap)]['frac_orb']:.0%}), F = {tol[str(kap)]['F']:.2f} / {tol[str(kap)]['F_orb']:.2f}  ({time.time() - T0:.0f} s)", flush=True)
res["tolerance"] = tol
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12907_kappa.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12907_kappa.json ({time.time() - T0:.0f} s)")
