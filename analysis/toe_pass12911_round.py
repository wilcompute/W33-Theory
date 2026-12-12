"""Pass 12911 (Claude track): Belle II inclusive reach, B' ledger factors, A vs B' outcomes and expected information gain.
 (1) Belle II reach for B -> baryon + missing energy, scaled from Belle's B0 -> Lambda + invisible limits (2.1-3.8e-5 at 711 fb^-1, 772e6 BB,
     arXiv:2110.14086): background-limited ~ 1/sqrt(L), background-free ~ 1/L; improved tagging x2 (FEI vs Belle hadronic tag) and an inclusive
     gain g = 1, 3, 10 from summing baryon channels (p, Lambda, Sigma, Lambda_c, ...). Coverage of B' (Pass 12910 machinery: points giving Y_obs
     with BR <= 1e-5 need BR = 1.3e-8 / (|A_CP| (T_R/60 MeV) r)).
 (2) B' ledger: the 0.34 (surviving dark-dimension coupling lambda in [1e-4, 2.3e-3] of a log prior on [1e-4, 1], Pass 12707/12709) is a genuine
     prior-volume factor; the 0.25 ("mean overlap of B's reheating window with Dark_CP's 5-60 MeV", Pass 12709) was a stand-in for mesogenesis
     viability, which the Pass 12910 density convention now computes with T_R integrated over B's own window: keeping both double counts.
     A was never charged for its own leptogenesis T_RH window (2.5e6-2.5e10 GeV, Pass 12901).
 (3) A vs B' odds after each outcome, and (4) the expected information gain (mutual information between model and outcome, bits) of each
     experiment at the current odds.
usage: py -3 analysis/toe_pass12911_round.py   (<10 s)"""
import json, math, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
rng = np.random.default_rng(12911); n = 2_000_000
acp = 10 ** rng.uniform(-3, 0, n); TR = 10 ** rng.uniform(math.log10(6), math.log10(17), n); r = 10 ** rng.uniform(-1, 0, n)
BRneed = 1.3e-8 / (acp * TR / 60 * r); allowed = BRneed <= 1e-5
cov = lambda reach: float(np.mean(BRneed[allowed] >= reach))
# (1)
base = 3.0e-5; Lb = 0.711
reach = {}
for L in (10.0, 50.0):
    for mode, p in (("background-limited", 0.5), ("background-free", 1.0)):
        for g in (1, 3, 10):
            rr = base * (Lb / L) ** p / 2 / g
            reach[f"{L:.0f} ab-1|{mode}|g={g}"] = dict(reach=rr, coverage=cov(rr))
for k, v in reach.items():
    print(f"(1) {k:38s}: reach {v['reach']:.1e} -> B' coverage {v['coverage']:.0%}")
res["belle2"] = reach
c10 = [reach[f"10 ab-1|background-limited|g={g}"]["coverage"] for g in (1, 3, 10)] + [reach["10 ab-1|background-free|g=3"]["coverage"]]
c50 = [reach[f"50 ab-1|background-limited|g={g}"]["coverage"] for g in (1, 3, 10)] + [reach["50 ab-1|background-free|g=3"]["coverage"]]
print(f"(1) plausible coverage: 10 ab^-1 {min(c10):.0%}-{max(c10):.0%}; 50 ab^-1 {min(c50):.0%}-{max(c50):.0%}")
# (2)
r10 = json.load(open(os.path.join(ROOT, "data", "toe_pass12910_round.json")))
Bk = r10["baryogenesis"]["ledger_after"]["1e-05"]["Bprime"]; Bh = r10["baryogenesis"]["ledger_after"]["0.0001"]["Bprime"]; A = r10["baryogenesis"]["ledger_after"]["1e-05"]["A"]
B_keep = [Bk[0], Bh[1]]; B_drop = [x / 0.25 for x in B_keep]
print(f"(2) B' with the 0.25 kept (Pass 12910): {B_keep[0]:.3f}-{B_keep[1]:.3f}; without the double count: {B_drop[0]:.3f}-{B_drop[1]:.3f}; A {A[0]:.3f}-{A[1]:.3f}")
oddsK = np.mean(A) / np.mean(B_keep); oddsD = np.mean(A) / np.mean(B_drop)
print(f"(2) A:B' = {oddsK:.2f} (kept) / {oddsD:.2f} (double count removed)")
res["Bprime_factors"] = dict(B_keep=B_keep, B_drop=B_drop, A=A, odds_keep=oddsK, odds_drop=oddsD,
                             note="0.25 reheating overlap double-counts the T_R dependence now inside the baryogenesis density; A never paid for its T_RH window")
# (3) + (4)
exps = {  # P(signal | A), P(signal | B')
    "Belle II inclusive, 10 ab^-1 (~2032)": (0.0, float(np.mean(c10))),
    "Belle II inclusive, 50 ab^-1 (~2042)": (0.0, float(np.mean(c50))),
    "haloscopes to ~400 ueV (~2035)": (0.60, 0.0),
    "broadband to 1.5 meV (~2045)": (0.96, 0.0),
    "HL-LHC top-partner discovery (2030s)": (0.0, 0.05),
    "FCC-hh top partner to ~10 TeV (2070s)": (0.0, 1.0),
}
H = lambda ps: -sum(p * math.log2(p) for p in ps if p > 0)
info = {}
for lab, odds in (("double count removed (adopted)", oddsD), ("0.25 kept", oddsK)):
    pA = odds / (1 + odds); pB = 1 - pA; rows = []
    for e, (sA, sB) in exps.items():
        ps = pA * sA + pB * sB
        I = H([ps, 1 - ps]) - pA * H([sA, 1 - sA]) - pB * H([sB, 1 - sB])
        o_sig = (pA * sA) / (pB * sB) if pB * sB > 0 else float("inf")
        o_null = (pA * (1 - sA)) / (pB * (1 - sB)) if pB * (1 - sB) > 0 else float("inf")
        rows.append(dict(experiment=e, P_signal=ps, info_bits=I, odds_if_signal=o_sig, odds_if_null=o_null))
    rows.sort(key=lambda x: -x["info_bits"])
    info[lab] = dict(odds_A_Bp=odds, P_A=pA, rows=rows)
    print(f"(3/4) accounting '{lab}': A:B' = {odds:.2f} (P(A) = {pA:.2f})")
    for x in rows:
        print(f"      {x['experiment']:40s}: P(signal) {x['P_signal']:.2f}, info {x['info_bits']:.3f} bit; A:B' if signal {x['odds_if_signal']:.3g}, if null {x['odds_if_null']:.3g}")
res["outcomes_info"] = info
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12911_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12911_round.json")
