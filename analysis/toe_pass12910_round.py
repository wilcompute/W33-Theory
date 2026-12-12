"""Pass 12910 (Claude track): baryogenesis by the dark-matter recipe; Belle II coverage of B'; A's inflation vs 2025 n_s; exclusive limits.
 (1) Baryogenesis density convention (same recipe as the dark-matter factor of Pass 12733): the prior density of log10 eta at the observed value,
     relative to a log-flat reference over 10 decades (density 0.1 per decade).
     A: Pass 12901's MFV leptogenesis sampler (exec of toe_pass12901_lepto.py up to its scan), normal ordering, Lambda = f_a, 20000 draws.
     B': Dark_CP mesogenesis Y_B/Y_obs = (BR/1.3e-8) |A_CP| (T_R/60 MeV) (2 m_M/m_Phi) (Pass 12709, 2509.18246): log priors BR in
     [1e-9, BRmax] (BRmax = 1e-4 or 1e-5, the current exclusive limits), A_CP in [1e-3, 1], T_R in [6, 17] MeV (B' window), 2 m_M/m_Phi in [0.1, 1].
 (2) Belle II coverage of B' recomputed: for points that give Y_B = Y_obs, the required BR = 1.3e-8 / (|A_CP| (T_R/60 MeV) r); covered if it
     exceeds the reach (inclusive ~1e-7 as in the Pass 12723 estimate; exclusive ~3e-6 at 50 ab^-1, arXiv:2101.02706 scaling).
 (3) A's low-scale inflation (Pass 12728 plateau n_s = 0.952-0.958, N* = 42-48) against the 2025 n_s combinations (arXiv:2512.05108).
usage: py -3 analysis/toe_pass12910_round.py   (~1-2 min)"""
import json, math, os, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T0 = time.time(); res = {}
src = open(os.path.join(HERE, "toe_pass12901_lepto.py"), encoding="utf-8").read()
src = src[:src.index("scan = {}")]
G = {"__file__": os.path.join(HERE, "toe_pass12901_lepto.py"), "__name__": "p12901lepto"}
exec(compile(src, "toe_pass12901_lepto_head", "exec"), G)
lepto_mfv, ORD, ETA_OBS, M0, YT, FA = (G[k] for k in ("lepto_mfv", "ORD", "ETA_OBS", "M0", "YT", "FA"))
o = ORD["NO (m1 = 0)"]; G["SQM"] = [math.sqrt(x) for x in o["m"]]; G["RMAT"] = o["R"]
rng = np.random.default_rng(12910); eta = []
for _ in range(20000):
    z = complex(rng.uniform(0, math.pi), rng.uniform(-1.5, 1.5)); de, al = rng.uniform(0, 2 * math.pi, 2); xi = rng.choice([-1, 1])
    c1 = rng.uniform(-3, 3); c2 = rng.choice([-1, 1]) * 10 ** rng.uniform(-0.5, 0.5)
    eta.append(abs(lepto_mfv(M0, FA, z, de, al, xi, YT, c1, c2)[0]))
eta = np.array(eta); le = np.log10(np.maximum(eta, 1e-40) / ETA_OBS)
succ = float(np.mean(le >= 0)); pA = float(np.mean(np.abs(le) < 0.1) / 0.2)
print(f"(1) A (NO, Lambda = f_a): success (eta >= obs) {succ:.3f} (Pass 12902: 0.090); density at eta_obs {pA:.3f} per decade; "
      f"log10(eta/obs) median {np.median(le):+.2f}, 90% {np.percentile(le, 5):+.1f} to {np.percentile(le, 95):+.1f}")
n = 2_000_000; B = {}
for brmax in (1e-4, 1e-5):
    br = 10 ** rng.uniform(-9, math.log10(brmax), n); acp = 10 ** rng.uniform(-3, 0, n); TR = 10 ** rng.uniform(math.log10(6), math.log10(17), n); r = 10 ** rng.uniform(-1, 0, n)
    ly = np.log10(br / 1.3e-8 * acp * TR / 60 * r)
    B[str(brmax)] = dict(density=float(np.mean(np.abs(ly) < 0.1) / 0.2), success=float(np.mean(ly >= 0)))
    print(f"(1) B' (BR <= {brmax:.0e}): density at Y_obs {B[str(brmax)]['density']:.3f} per decade, success {B[str(brmax)]['success']:.3f}")
ref = 0.1
fac = dict(A=pA / ref, Bprime={k: v["density"] / ref for k, v in B.items()})
A_led, B_led = (0.024, 0.037), (0.0234, 0.0336)
for k in B:
    print(f"(1) factors vs log-flat reference: A {fac['A']:.2f}, B' {fac['Bprime'][k]:.2f} (BR <= {float(k):.0e}); evidence A {A_led[0] * fac['A']:.4f}-{A_led[1] * fac['A']:.4f}, "
          f"B' {B_led[0] * fac['Bprime'][k]:.4f}-{B_led[1] * fac['Bprime'][k]:.4f}; A:B' = {np.mean(A_led) * fac['A'] / (np.mean(B_led) * fac['Bprime'][k]):.2f}")
res["baryogenesis"] = dict(A=dict(success=succ, density=pA, log_eta_pct=[float(np.percentile(le, p)) for p in (5, 50, 95)]), Bprime=B, factors=fac, reference=ref,
                           ledger_after={k: dict(A=[A_led[0] * fac["A"], A_led[1] * fac["A"]], Bprime=[B_led[0] * fac["Bprime"][k], B_led[1] * fac["Bprime"][k]]) for k in B})
# (2) Belle II coverage
cov = {}
acp = 10 ** rng.uniform(-3, 0, n); TR = 10 ** rng.uniform(math.log10(6), math.log10(17), n); r = 10 ** rng.uniform(-1, 0, n)
BRneed = 1.3e-8 / (acp * TR / 60 * r)
for brmax in (1e-4, 1e-5):
    allowed = BRneed <= brmax
    for lab, reach in (("inclusive ~1e-7", 1e-7), ("inclusive 3e-8", 3e-8), ("exclusive 3e-6 (50 ab^-1)", 3e-6)):
        cov[f"BR<={brmax:.0e}|{lab}"] = float(np.mean(BRneed[allowed] >= reach))
        print(f"(2) B' points giving Y_obs with BR <= {brmax:.0e} ({allowed.mean():.0%} of the prior): covered by a reach {lab}: {cov[f'BR<={brmax:.0e}|{lab}']:.0%}")
res["belle2_coverage"] = cov
# (3) n_s
data = {"P-ACT-LB (ACT DR6)": (0.9743, 0.0034), "CMB-SPA + DESI": (0.9728, 0.0027), "SPT + Planck": (0.9647, 0.0037), "CMB-SPA (no DESI)": (0.9684, 0.0030)}
plateau = {"T_RH 1e4": 0.952, "T_RH 1e7": 0.955, "instant": 0.958}
ns = {}
for dn, (mu, sg) in data.items():
    ns[dn] = {k: (v - mu) / sg for k, v in plateau.items()}
    print(f"(3) {dn:20s} {mu}+-{sg}: plateau low-scale inflation at " + ", ".join(f"{k}: {v:+.1f} sigma" for k, v in ns[dn].items()))
res["ns_tension"] = ns
res["meta"] = dict(sources=dict(ns="arXiv:2512.05108 (and the ACT DR6 / SPT-3G papers it cites)", belle2="arXiv:2101.02706 (scaling estimate)",
                                exclusive="BaBar 2306.08490 (B+ -> psi p, 1e-7 to 1e-5), Belle 2110.14086 (B0 -> Lambda + inv, 2.1-3.8e-5)"))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12910_round.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12910_round.json ({time.time() - T0:.0f} s)")
