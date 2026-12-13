"""Pass 12927 (Claude track): five follow-ups to C-DM (Passes 12922-12926) and one step back.
 (1) Leptogenesis at T_rh ~ 1e8 GeV: non-thermal (inflaton -> N N) with the Davidson-Ibarra bound, versus finite naturalness (Vissani bound on
     the right-handed-neutrino mass); what C-DM's own motivation allows.  (2) Step back: does a near-criticality / metastability selection
     predict mu0 ~ 1e10-1e11 better than a flat prior? Fair null: M_t flat over +-15 GeV (the ledger's W).  (3) Inflation models compatible with
     C-DM's e-folds (N ~ 50): n_s, r against 0.9679 +- 0.0033 (CMB-SPA), 0.9726 +- 0.0028 (+DESI DR2; 2512.05108) and r < 0.036 (BICEP/Keck).
 (4) Time-weighted experiment ranking (rough planning dates from CERN/KEK/MADMAX public statements, Dec 2026).  (5) Local run of the weekly
     watchers (Dec 12): no new M_t, alpha_s or m_tau value.
usage: py -3 analysis/toe_pass12927_round.py   (~2 min)"""
import json, math, os
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
exec(src, G3)
mu0 = G3["mu0"]
MP, V = 2.435e18, 174.0

# ---- (1) leptogenesis
m3, Trh, mphi = 0.05e-9, 1e8, 3e13
eps_DI = lambda M1: 3 * M1 * m3 / (8 * math.pi * V ** 2)
YB_obs = 8.7e-11
YB = lambda M1, BR=1.0: (28 / 79) * 1.5 * BR * eps_DI(M1) * Trh / mphi
M1_min = brentq(lambda M: YB(M) - YB_obs, 1e8, 1e16)
vissani = lambda M1: m3 * M1 ** 3 / (4 * math.pi ** 2 * V ** 2)  # delta m_H^2 ~ y^2 M^2/(4 pi^2), y^2 = m3 M/v^2
M1_nat = brentq(lambda M: vissani(M) - 125.2 ** 2, 1e3, 1e12)
res["leptogenesis"] = dict(M1_min_nonthermal=M1_min, M1_max_kinematic=mphi / 2, vissani_shift_at_M1_min_over_mh2=vissani(M1_min) / 125.2 ** 2,
                           M1_max_finite_natural=M1_nat)
print(f"(1) non-thermal leptogenesis at T_rh 1e8: needs M1 >= {M1_min:.1e} GeV (Davidson-Ibarra), <= {mphi / 2:.1e}; but then the N Yukawa "
      f"shifts m_H^2 by {vissani(M1_min) / 125.2 ** 2:.0e} m_h^2 - finite naturalness (C-DM's motivation) needs M1 <~ {M1_nat:.0e} GeV: "
      "only low-scale (resonant or ARS/HNL) leptogenesis is consistent")

# ---- (2) selection test
grid = [170.6 + 0.1 * i for i in range(76)]  # 170.6 .. 178.1
xs = {}
for mt in grid:
    try:
        xs[round(mt, 2)] = math.log10(mu0(mt, a3=0.1180))
    except Exception:
        xs[round(mt, 2)] = None
valid = [(m, x) for m, x in xs.items() if x is not None]
m_crit = min(m for m, x in valid if x < math.log10(MP))
def in_window(x, lo=10.0, hi=11.0):
    return x is not None and lo <= x <= hi
width = 0.1 * sum(in_window(x) for _, x in valid)
P0 = width / 30.0  # flat +-15 GeV; outside the grid mu0 is either absent (stable) or < 1e10
P_meta = width / (178.0 - m_crit)
gau = {}
for s in (0.3, 1.0, 3.0):
    norm = sum(math.exp(-0.5 * ((m - m_crit) / s) ** 2) for m in [150 + 0.01 * i for i in range(5001)]) * 0.01
    gau[s] = sum(math.exp(-0.5 * ((m - m_crit) / s) ** 2) * 0.1 for m, x in valid if in_window(x)) / norm
res["selection"] = dict(M_crit=m_crit, Mt_width_for_decade_1e10_1e11=width, P_flat=P0, P_metastability=P_meta,
                        P_criticality_attractor={str(k): v for k, v in gau.items()},
                        BF_vs_flat={"metastability": P_meta / P0, **{f"attractor sigma {k}": v / P0 for k, v in gau.items()}})
print(f"(2) M_crit (lambda(M_Pl)=0) = {m_crit:.2f}; mu0 in [1e10,1e11] for {width:.1f} GeV of M_t. P(flat +-15) = {P0:.3f}, P(metastability-selected) = "
      f"{P_meta:.3f} (BF {P_meta / P0:.1f}); criticality attractor sigma 0.3/1/3 GeV: BF " + ", ".join(f"{v / P0:.1f}" for v in gau.values()))

# ---- (3) inflation scan at N ~ 50 (C-DM) and 55 (instant)
models = {"Starobinsky / alpha-attractor (alpha ~ 1)": lambda N: (1 - 2 / N, 12 / N ** 2),
          "T-model alpha = 10": lambda N: (1 - 2 / N, 12 * 10 / N ** 2),
          "phi^(2/3) monodromy": lambda N: (1 - (2 / 3 + 2) / (2 * N), 4 * (2 / 3) / N),
          "phi^(1/3)": lambda N: (1 - (1 / 3 + 2) / (2 * N), 4 * (1 / 3) / N),
          "phi^1 monodromy": lambda N: (1 - 3 / (2 * N), 4 / N)}
scan = {}
for lab, f in models.items():
    for N in (50, 55):
        ns, r = f(N)
        scan[f"{lab}, N={N}"] = dict(n_s=ns, r=r, pull_SPA=(ns - 0.9679) / 0.0033, pull_SPA_DESI=(ns - 0.9726) / 0.0028, r_ok=r < 0.036)
        print(f"(3) {lab:42s} N={N}: n_s = {ns:.4f} ({(ns - 0.9679) / 0.0033:+.1f}/{(ns - 0.9726) / 0.0028:+.1f} s), r = {r:.4f} {'ok' if r < 0.036 else 'EXCLUDED (r)'}")
res["inflation_scan"] = scan

# ---- (4) time-weighted ranking (bits from the ledger's three-model table; dates are rough planning estimates)
L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
bits = L["information_bits_three_models"]
dates = {"haloscopes by ~2035 (A's band)": 2033, "Belle II inclusive 50 ab-1": 2042, "broadband to 1.5 meV by ~2045": 2045,
         "FCC-ee M_t inside C-DM band 172.50-172.85 (P|A,B' ~ 0.45 from today's M_t)": 2060, "FCC-hh top partner to ~10 TeV": 2075}
rank = sorted(((k, bits[k], dates[k]) for k in bits), key=lambda t: t[2])
cum = 0.0
res["timeline"] = []
for k, b, d in rank:
    cum += b
    res["timeline"].append(dict(experiment=k, bits=b, year=d))
    print(f"(4) ~{d}: {k[:60]:60s} {b:.2f} bits")
res["watchers_dec12"] = dict(mu0=["2612.04481 (Tera-Z SM parameters, projection)", "2611.40436 (colour reconnection vs M_t, method)"],
                             tau="no new m_tau; PDG 1776.93 +- 0.09 (-0.43 sigma vs Koide)", verdict="no new input; mu0, C band and ledger unchanged")
res["verdict"] = ("(1) C-DM's finite naturalness forbids the heavy right-handed neutrinos non-thermal leptogenesis needs: only low-scale leptogenesis fits, "
                  "which gives C-DM a laboratory handle (heavy neutral leptons). (2) Metastability or criticality selection does not single out "
                  "mu0 ~ 1e10-1e11: Bayes factors of order 1-4 against a flat prior. (3) at C-DM's N ~ 50 the simple families straddle the data: attractors 2.4-4.5 sigma red, the only "
                  "r-allowed monomial (phi^1/3) 1.5-2.7 sigma blue; a deformed attractor is needed (model building, not exclusion). (4) First decisive data: haloscopes ~2033, then Belle II 50 ab-1 ~2042.")
print(res["verdict"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12927_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12927_round.json")
