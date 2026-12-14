"""The quartic-zero evidence ledger, regenerated from the pass certificates in one place (Claude track; created in Pass 12912).
 Every factor is listed with its source; rerun after any pass that changes one. Writes data/toe_ledger.json and analysis/TOE_LEDGER.md.
 Evidence vs the SM at SM top-mass prior width W (GeV). Convention (Passes 12733, 12910-12912): observables charged by the prior density at
 the measured value relative to a flat reference (dark matter: 1/0.3 in Omega; baryon asymmetry: 0.1 per decade in log eta).
Change policy (Pass 12915): after five bookkeeping corrections in Passes 12908-12914 moved A:B' between 0.18 and 1.5 with no new data,
 a factor may change only for (a) a new measurement or published limit, (b) an outside objection (cross-track review or literature), or
 (c) a demonstrated inconsistency between models (the same observable charged differently), stated in the pass that makes the change.
usage: py -3 analysis/toe_ledger.py"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda n: json.load(open(os.path.join(ROOT, "data", n), encoding="utf-8"))
r13 = J("toe_pass12913_round.json"); r14 = J("toe_pass12914_round.json")
r09, r10, r12, l08, d07, k07 = (J(f) for f in ("toe_pass12909_round.json", "toe_pass12910_round.json", "toe_pass12912_round.json",
                                              "toe_pass12908_ledger.json", "toe_pass12907_dm.json", "toe_pass12907_kappa.json"))
lp = J("toe_pass12902_lepto.json")
cdm = J("toe_pass12928_round.json")
au1 = J("toe_pass12936_round.json")
r37 = J("toe_pass12938_round.json")
alvs = J("toe_pass12940_round.json")
r41 = J("toe_pass12941_round.json")
r42 = J("toe_pass12942_round.json")
r59 = J("toe_pass12959_ledger_refresh.json")
r60 = J("toe_pass12960_consistent_mt.json")
r71 = J("toe_pass12971_act_lensing.json")  # ACT DR6 lensing on B' ULA branch (rule a)  # M_t rows at PDG 2026 172.60 (rule a)  # post-JUNO ordering factor (rule a)  # the packaged string corner (Passes 12932-12940)  # quality factor reverted to 1 in Pass 12938  # built A-variant: SUSY at mu0 + gauged U(1)' axion (Passes 12932-12935)  # C-DM factors: Pass 12925, revised in 12926 (1109.2524) and 12928 (2202.06492)


def span(*factors):
    lo = hi = 1.0
    for f in factors:
        a, b = (f, f) if isinstance(f, (int, float)) else f
        lo *= a; hi *= b
    return [lo, hi]


W = 15.0
sIO, sNO = lp["success"]["IO (m3 = 0)|Lambda = f_a"], lp["success"]["NO (m1 = 0)|Lambda = f_a"]
models = {
    "A": [
        ("m_t sensitivity: W x 0.25 x |dlog10 mu0/dM_t| at PDG 2026 172.60", W * 0.25 * r60["A_slope_172p60"], "Pass 12960 (rule a; was 172.80, Pass 12909)"),
        ("axion DM (pre-inflation misalignment)", 0.082, "Pass 12733"),
        ("trials (coincidence f_a ~ mu0)", 1 / 8, "Pass 12733"),
        ("overclosure risk (2025-26 string ranges)", (0.53, 0.77), "Pass 12744; unchanged in 12911"),
        ("neutrino ordering vs data (post-JUNO global fit, dchi2 4.6/9.4)", tuple(r59["ordering_factor_new"]), "Pass 12959 (rule a; was 0.843-0.916 with NuFIT 6.0, Pass 12903)"),
        ("baryogenesis density (MFV leptogenesis)", r10["baryogenesis"]["factors"]["A"], "Pass 12910"),
        ("axion quality: not charged (strong CP not credited by convention; GS route at the sequestered singularity has alpha_A^-1 ~ 150-220)", tuple(r37["A_quality_factor"]), "Pass 12938 (reverts 12937)"),
    ],
    "B'": [
        ("m_t sensitivity: W x |dy'/dM_t| at PDG 2026 172.60", W * abs(r60["Bp_dy_dMt_172p60"]), "Pass 12960 (rule a; was 172.80, Pass 12908)"),
        ("dark-dimension coupling range (literature prior lambda in [1e-4, 1e-1])", r14["range_factor"]["MVV extended [1e-4, 1e-1]"], "Pass 12914 (was 0.34, Pass 12709)"),
        ("Belle 2026 m_psi window", tuple(l08["Bprime_audit"]["m_psi_share"]), "Pass 12908"),
        ("baryogenesis density (Dark_CP mesogenesis, BR <= 1e-5 to 1e-4)", (r10["baryogenesis"]["factors"]["Bprime"]["1e-05"], r10["baryogenesis"]["factors"]["Bprime"]["0.0001"]), "Pass 12910"),
        ("second DM component (>= 50% of DM; ULA in its surviving mass windows x ACT DR6 lensing, or a generic axion)", (r13["ula"]["factor_windows"] * r71["factor_range"][0], r12["second_dm"]["dm_factor_generic_axion"]), "Passes 12912-12913; ULA end x ACT DR6 A_lens (Pass 12971, rule a)"),
        ("meV radion misalignment: displacement <= 5e-7 M_P (log-uniform) or adiabatic suppression", tuple(r41["Bprime_radion_factor"]), "Pass 12941 (rule c: corner rows charged for moduli)"),
    ],
    "C-DM (conjecture, Passes 12922-12928)": [(f["name"], tuple(f["value"]) if isinstance(f["value"], list) else f["value"], f["source"])
                                              if not (f["name"].startswith("prescription I") or f["name"].startswith("m_t sharpness")) else
                                              ("m_t sharpness: W x <p_pred(M_t) x likelihood> (toponium; PDG 2026 172.60 +- 0.27)", tuple(r60["CDM_mt_factor_new"]), "Pass 12960 (rule a; direct 172.56 replaced)") if f["name"].startswith("m_t sharpness") else
                                              ("prescription I: data posterior over n_s sets and neutrino-tension cases (was prior 0.5)", tuple(r42["CDM_prescription_factor"]), "Pass 12942 (rule a)")
                                              for f in cdm["ledger_factors"]],
    "A-U1' (built model, Passes 12932-12936)": [(f["name"] + " [PDG 2026]", W * 0.25 * r60["A_slope_172p60"], "Pass 12960 (rule c: follows A)") if f["name"].startswith("m_t sensitivity") else (f["name"], tuple(f["value"]) if isinstance(f["value"], list) else f["value"], f["source"])
                                                  for f in au1["ledger_factors"]],
    "A-LVS (string corner, Passes 12932-12940)": [(f["name"] + " [PDG 2026]", W * 0.25 * r60["A_slope_172p60"], "Pass 12960 (rule c: follows A)") if f["name"].startswith("m_t sensitivity") else (f["name"], tuple(f["value"]) if isinstance(f["value"], list) else f["value"], f["source"])
                                                   for f in alvs["ledger_factors"]],
    "hybrid (closed)": [
        ("m_t sensitivity: W x |dy'/dM_t|", W * abs(l08["Bprime_audit"]["dy_dMt_hybrid"]), "Pass 12908"),
        ("axion DM incl. PQ sector and T_RH bound", d07["axion"]["evidence"]["axion, post-inflation"][0] / (15 * 0.05 * 0.67), "Pass 12907"),
        ("unification (generic kappa, orbifold)", (k07["tolerance"]["0.15"]["F_orb"], k07["tolerance"]["0.46"]["F_orb"]), "Passes 12907/12909"),
    ],
}
out = {}
lines = ["# Quartic-zero evidence ledger (generated by `analysis/toe_ledger.py`; do not edit by hand)", "",
         f"Evidence against the SM at SM top-mass prior width W = {W:g} GeV. Each row is a multiplicative factor with its source.", "",
         "**Change policy (Pass 12915):** a factor changes only for a new measurement or limit, an outside objection, or a demonstrated "
         "inconsistency between models, stated in the pass that makes the change. No further prior re-tuning without one of these.", ""]
for name, facs in models.items():
    tot = span(*[f for _, f, _ in facs])
    out[name] = dict(factors=[dict(name=a, value=b, source=c) for a, b, c in facs], evidence=tot)
    lines += [f"## {name}: **{tot[0]:.3f}–{tot[1]:.3f}**", "", "| factor | value | source |", "|---|---|---|"]
    for a, b, c in facs:
        v = f"{b:.3f}" if isinstance(b, (int, float)) else f"{b[0]:.3f}–{b[1]:.3f}"
        lines.append(f"| {a} | {v} | {c} |")
    lines.append("")
oddsAB = sum(out["A"]["evidence"]) / sum(out["B'"]["evidence"])
# prior sweep (Pass 12913): every alternative prior choice varied together
import itertools, statistics
optsA = dict(overclosure=[0.53, 0.57, 0.77], ordering=[0.843, 0.916], trials=[1 / 4, 1 / 8, 1 / 16], quality=[1.0],
             mt=[v["dlog"] / abs(r09["A_audit"]["dlog10mu0_dMt"]) for v in r14["A_mt_factor"].values()])
optsB = dict(range_=list(r14["range_factor"].values()), baryo=[1.01, 1.35, 2.00], dm2=[r13["ula"]["factor_windows"], r12["second_dm"]["dm_factor_ULA"], 0.155], mpsi=list(l08["Bprime_audit"]["m_psi_share"]), radion=[r41["Bprime_radion_factor"][0], 0.68, 1.0])
baseA = W * 0.25 * abs(r09["A_audit"]["dlog10mu0_dMt"]) * 0.082 * r10["baryogenesis"]["factors"]["A"]
baseB = W * abs(l08["Bprime_audit"]["dy_dMt_172p80"])
ratios = []
for a in itertools.product(*optsA.values()):
    for b in itertools.product(*optsB.values()):
        ratios.append(baseA * a[0] * a[1] * a[2] * a[3] * a[4] / (baseB * b[0] * b[1] * b[2] * b[3] * b[4]))
ratios.sort(); q = lambda p: ratios[int(p * (len(ratios) - 1))]
out["prior_sweep"] = dict(n=len(ratios), median=q(0.5), p16=q(0.16), p84=q(0.84), p025=q(0.025), p975=q(0.975), frac_A_ahead=sum(r > 1 for r in ratios) / len(ratios))
lines += ["**Outside the evidence (convention, Passes 12733/12938):** naturalness (A >= 7e5 vs B′ ~ 4) and strong CP (A solves it if its axion has quality; B′ and C-DM do not) are tracked separately, not multiplied in.", ""]
lines += [f"**A : B′ = {oddsAB:.2f}** (midpoints). Prior sweep over every alternative choice ({len(ratios)} combinations, Passes 12913-12914): "
          f"median {q(0.5):.2f}, 68% {q(0.16):.2f}–{q(0.84):.2f}, 95% {q(0.025):.2f}–{q(0.975):.2f}; A ahead in {out['prior_sweep']['frac_A_ahead']:.0%}.", ""]
out["odds_A_Bprime"] = oddsAB
# expected information (A and B' only) at these odds; Belle II coverage from Pass 12911, haloscope coverage of 230 ueV from Pass 12912
import math
r11 = J("toe_pass12911_round.json")
c10 = [r11["belle2"][k]["coverage"] for k in r11["belle2"] if k.startswith("10 ")]
c50 = [r11["belle2"][k]["coverage"] for k in r11["belle2"] if k.startswith("50 ")]
H = lambda ps: -sum(p * math.log2(p) for p in ps if p > 0)
f61 = J("toe_pass12961_forecast.json")
_c = f61["scenarios"]["central"]; hal_A = 1 - (1 - _c[0]["sA"]) * (1 - _c[2]["sA"])
pA = oddsAB / (1 + oddsAB); exps = {"FCC-hh top partner to ~10 TeV": (0.0, 1.0), "Belle II inclusive 50 ab-1": (0.0, sum(c50) / len(c50)),
     "Belle II inclusive 10 ab-1": (0.0, sum(c10) / len(c10)), "haloscopes by ~2035 (A's m_a 44-451 ueV at PDG 2026 M_t; P(signal|A) ~ 0.43, Pass 12961)": (hal_A, 0.0),
     "Belle II ~2.5 ab-1 by ~2030 (realistic luminosity, Pass 12961)": (0.0, f61["belle_coverage_2p5_4p0"]["at_2p5"][1]),
     "broadband to 1.5 meV by ~2045": (0.96, 0.0), "HL-LHC top-partner discovery": (0.0, 0.05)}
info = []
for e, (sA, sB) in exps.items():
    ps = pA * sA + (1 - pA) * sB
    info.append((e, H([ps, 1 - ps]) - pA * H([sA, 1 - sA]) - (1 - pA) * H([sB, 1 - sB])))
info.sort(key=lambda t: -t[1])
out["information_bits"] = dict(info)
lines += ["## Expected information per experiment (A vs B′ only, at these odds)", "", "| experiment | bits |", "|---|---|"] + [f"| {e} | {v:.2f} |" for e, v in info] + [""]
# three-model information (Pass 12926): A, B', C-DM at evidence midpoints; outcomes are binary
mid = {k: sum(out[k]["evidence"]) / 2 for k in ("A", "B'", "C-DM (conjecture, Passes 12922-12928)")}
Z = sum(mid.values()); P3 = [mid[k] / Z for k in mid]
exps3 = {"FCC-ee M_t inside C-DM band 172.50-172.85 (P|A,B' ~ 0.45 from today's M_t)": (0.45, 0.45, 0.95),
         "haloscopes by ~2035 (A's band)": (hal_A, 0.0, 0.0), "broadband to 1.5 meV by ~2045": (0.96, 0.0, 0.0),
         "Belle II inclusive 50 ab-1": (0.0, sum(c50) / len(c50), 0.0), "FCC-hh top partner to ~10 TeV": (0.0, 1.0, 0.0)}
info3 = []
for e, ss in exps3.items():
    ps = sum(p * s_ for p, s_ in zip(P3, ss))
    info3.append((e, H([ps, 1 - ps]) - sum(p * H([s_, 1 - s_]) for p, s_ in zip(P3, ss))))
info3.sort(key=lambda t: -t[1])
out["information_bits_three_models"] = dict(info3); out["posterior_three_models"] = dict(zip(mid, P3))
lines += [f"## Expected information per experiment (A, B′, C-DM; priors {P3[0]:.2f} / {P3[1]:.2f} / {P3[2]:.2f} from evidence midpoints)", "",
          "| experiment | bits |", "|---|---|"] + [f"| {e} | {v:.2f} |" for e, v in info3] + [""]
json.dump(out, open(os.path.join(ROOT, "data", "toe_ledger.json"), "w", encoding="utf-8"), indent=1, default=float)
open(os.path.join(ROOT, "analysis", "TOE_LEDGER.md"), "w", encoding="utf-8").write("\n".join(lines))
for name in models: print(f"{name}: {out[name]['evidence'][0]:.4f}-{out[name]['evidence'][1]:.4f}")
print(f"A:B' = {oddsAB:.2f}; wrote data/toe_ledger.json and analysis/TOE_LEDGER.md")
