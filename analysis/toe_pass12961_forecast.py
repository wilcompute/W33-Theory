"""Pass 12961 (Claude track): dated 2027-2041 forecast of A:B' and the haloscope/Belle II rows re-derived for 2026 inputs.
Starting odds: ledger A:B' (Pass 12960). Signals are decisive (P(signal|other) = 0), so after a null at stage i the odds
multiply by (1 - sA_i)/(1 - sB_i); P(all null through stage k) = pA prod(1-sA) + pB prod(1-sB).
Inputs (labelled assumptions):
 * A's axion: band 44-451 ueV (log-uniform, Pass 12960), g = 0.4-1.7 g_KSVZ (Pass 12912); a haloscope stage covering a band share c
   with probability q of reaching A's coupling gives sA = c q.  ALPHA Phase I 40-80 ueV, axion data 2027-28 (arXiv:2608.10292),
   'approaching KSVZ' -> q in [0.3, 0.6]; MADMAX + full ALPHA 40-400 ueV in the 2030s (CERN Courier 2026) -> remaining share, q in [0.3, 0.6].
 * Belle II: Pass 12911 coverage function (B -> baryon + invisible, scaled from Belle 711 fb^-1), luminosity ~0.9 ab^-1 mid-2026,
   ~0.35-0.45 ab^-1/yr, long shutdown 2032-33 -> ~2.5 ab^-1 by 2030, ~4 ab^-1 by 2035 (KEK 2026 plans; assumption).
 * HL-LHC top partner: sB = 0.05 by ~2041 (ledger).  Neutrino ordering: saturated (Pass 12960), no stage."""
import json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json"))); fm = json.load(open(os.path.join(ROOT, "data", "toe_pass12960_flip_map.json")))
odds0 = L["odds_A_Bprime"]
rng = np.random.default_rng(12911); n = 2_000_000
acp = 10 ** rng.uniform(-3, 0, n); TR = 10 ** rng.uniform(math.log10(6), math.log10(17), n); r = 10 ** rng.uniform(-1, 0, n)
BRneed = 1.3e-8 / (acp * TR / 60 * r); allowed = BRneed <= 1e-5
cov = lambda reach: float(np.mean(BRneed[allowed] >= reach))
def belle(Lab):
    cs = [cov(3.0e-5 * (0.711 / Lab) ** 0.5 / 2 / g) for g in (1, 3, 10)] + [cov(3.0e-5 * (0.711 / Lab) / 2 / 3)]
    return min(cs), float(np.mean(cs)), max(cs)
cI = fm["coverage_ALPHA_phaseI_40_80_new"]; cAll = fm["coverage_40_400_new"]
out = {"odds_start": odds0, "stages": [], "scenarios": {}}
for scen, q in (("pessimistic reach", 0.3), ("central", 0.45), ("optimistic reach", 0.6)):
    b25, b40 = belle(2.5), belle(4.0)
    stages = [("2028 ALPHA Phase I (40-80 ueV)", cI * q, 0.0),
              ("2030 Belle II ~2.5 ab-1 (incremental)", 0.0, b25[1]),
              ("2035 MADMAX + full ALPHA (40-400 ueV, remaining share)", (cAll - cI) * q / (1 - cI * q), 0.0),
              ("2035 Belle II ~4 ab-1 (incremental over 2.5)", 0.0, (b40[1] - b25[1]) / (1 - b25[1])),
              ("~2041 HL-LHC top partner", 0.0, 0.05)]
    odds = odds0; pA = odds0 / (1 + odds0); PA_null, PB_null = 1.0, 1.0; rows = []
    for name, sA, sB in stages:
        PA_null *= 1 - sA; PB_null *= 1 - sB
        odds = odds0 * PA_null / PB_null
        rows.append(dict(stage=name, sA=sA, sB=sB, odds_if_all_null_so_far=odds,
                         P_A_discovered_by_now=pA * (1 - PA_null), P_Bprime_discovered_by_now=(1 - pA) * (1 - PB_null),
                         P_still_open=pA * PA_null + (1 - pA) * PB_null))
    out["scenarios"][scen] = rows
    out["belle_coverage_2p5_4p0"] = dict(at_2p5=b25, at_4p0=b40, at_10=belle(10.0))
    print(scen)
    for rr in rows:
        print(f"  {rr['stage'][:52]:52s} sA {rr['sA']:.3f} sB {rr['sB']:.3f} | null-path odds {rr['odds_if_all_null_so_far']:.2f} | "
              f"P(A found) {rr['P_A_discovered_by_now']:.2f} P(B' found) {rr['P_Bprime_discovered_by_now']:.2f} open {rr['P_still_open']:.2f}")
print("Belle coverage (min, mean, max):", out["belle_coverage_2p5_4p0"])
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12961_forecast.json"), "w"), indent=1)
