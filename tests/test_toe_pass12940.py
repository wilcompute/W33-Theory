"""Pass 12940 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12940_round.json")))


def test_inflation_bounds():
    i = D["inflation"]
    assert 5e7 < i["H_max_from_modulus"] < 5e8 and i["H_KMI_seq_estimate"] > 1e10


def test_instanton_pattern_is_artefact():
    r = D["instanton"]["robustness"]
    assert r["median_p"] > 0.2 and r["frac_p_below_0p05"] < 0.2


def test_calibration_and_ledger():
    c = D["calibration"]
    assert abs(c["Mt_crit_buttazzo_at_our_inputs"] - c["Mt_crit_ours"]) < 0.1 and 1.8 < c["our_mu0_over_LambdaV_ref"] < 2.8
    L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
    k = [x for x in L if x.startswith("A-LVS")][0]
    assert L[k]["evidence"][1] < L["A"]["evidence"][0] and abs(L["odds_A_Bprime"] - 1.10) < 0.02
