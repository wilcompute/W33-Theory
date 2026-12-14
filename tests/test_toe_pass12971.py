"""Pass 12971 (Claude track)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n):
    return json.load(open(os.path.join(ROOT, "data", n)))

def test_flag_checks():
    d = load("toe_pass12971_flag_alt_checks.json")
    assert d["n"] == 24 and d["five_brane_effective_all"] and d["max_massless_U1_anomaly"] < 1e-9
    assert int(d["n_with_Hu"]) == 16 and int(d["n_with_top_operator"]) == 16

def test_controls_nontrivial():
    c = load("toe_pass12971_controls.json")
    assert c["anomaly_max_correct"] < 1e-9 and c["anomaly_max_wrong_sign_control"] > 1 and c["anomaly_max_random_vector_control"] > 1
    assert c["n_solutions_with_some_lifting"] == 0

def test_act_lensing_and_ledger():
    a = load("toe_pass12971_act_lensing.json")
    assert 0.1 < a["factor_range"][0] < 0.2 and 0.6 < a["factor_range"][1] < 0.8
    L = load("toe_ledger.json")
    assert 1.45 < L["odds_A_Bprime"] < 1.65
