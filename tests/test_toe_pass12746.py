"""Pass 12746."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "data", "explore_pass12746_lensing.json")))
M = json.load(open(os.path.join(ROOT, "data", "explore_pass12746_mcmc.json")))
T = json.load(open(os.path.join(ROOT, "data", "explore_pass12746_ternary.json")))


def test_lensing_likelihood_responds_and_penalises_bprime():
    amp = {a["A"]: a["dchi2"] for a in L["amplitude_scan"]}
    assert amp[0.94] > 10 and all(r["dchi2_lensing"] > 0 for r in L["rows"])
    assert all(r["dchi2_lensing"] + r["dchi2_bao_sn"] < 0 for r in L["rows"])


def test_mcmc_bprime_window():
    b = M["B'"]
    assert 0.0 < b["f_beta"]["lo"] < 0.03 < b["f_beta"]["hi"] < 0.08 and b["beta2_f"]["hi95"] < 0.01
    assert 5 < M["comparison"]["dchi2"] < 12 and M["comparison"]["dBIC"] < 0


def test_ternary_gain_is_storage():
    assert 2.3 < T["gain_vs_int4_HBM"] < 2.7 and T["compute_share_ternary_HBM"] < 0.01
