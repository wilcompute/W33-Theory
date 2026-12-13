"""Pass 12960: which future observation flips A:B'?  And A's axion band at PDG 2026 M_t versus haloscope coverage.
A's m_a band 64-658 ueV (ledger information table, f_a ~ mu0 at M_t ~ 172.71); f_a ~ mu0 so m_a scales as mu0_old/mu0_new.
Coverage = log-uniform share of the band inside [lo, hi]: MADMAX/ALPHA full 40-400 ueV (CERN Courier 2026), ALPHA Phase I 40-80 ueV
(arXiv:2608.10292; axion data 2027-28)."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
r59 = json.load(open(os.path.join(ROOT, "data", "toe_pass12959_ledger_refresh.json")))
odds = L["odds_A_Bprime"]
scale = r59["mu0"]["mu0_old"] / r59["mu0"]["mu0_PDG2026"]
old, new = (64.0, 658.0), (64.0 * scale, 658.0 * scale)
def cov(b, lo, hi):
    a, c = max(b[0], lo), min(b[1], hi)
    return max(0.0, math.log(c / a)) / math.log(b[1] / b[0]) if c > a else 0.0
res = dict(odds_now=odds, mu0_ratio=1 / scale, m_a_band_old_ueV=old, m_a_band_new_ueV=new,
           coverage_40_400_old=cov(old, 40, 400), coverage_40_400_new=cov(new, 40, 400),
           coverage_ALPHA_phaseI_40_80_new=cov(new, 40, 80))
P_sig_A = 0.3  # ledger information table: P(signal|A) ~ 0.3 for haloscopes by ~2035
res["flip_map"] = {
    "neutrino ordering (any significance)": dict(odds_after=odds, note="A's factor already at its NO-certain limit 0.842 (Pass 12960 s4)"),
    "haloscope null over A's band (P(signal|A) ~ 0.3)": dict(odds_after=odds * (1 - P_sig_A), note="A loses its whole lead"),
    "haloscope null restricted to ALPHA Phase I share": dict(odds_after=odds * (1 - P_sig_A * res["coverage_ALPHA_phaseI_40_80_new"]), note="partial"),
    "rows needed to flip": dict(A_row_multiplier=1 / odds, Bprime_row_multiplier=odds),
}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12960_flip_map.json"), "w"), indent=1)
