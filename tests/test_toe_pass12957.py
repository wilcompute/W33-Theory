"""Pass 12957 (Claude track): displaced wells, three-centre leptons, scales."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n):
    return json.load(open(os.path.join(ROOT, "data", n)))

def test_displaced_wells_anarchic():
    d = load("toe_pass12957_three_center_wells.json")["quarks_displaced_wells"]
    big = d["0.1-0.3"]; small = d["0.001-0.003"]
    assert big["P_all7"] <= small["P_all7"] and big["V_median"][2] > 0.1

def test_leptons_not_above_fn():
    d = load("toe_pass12957_three_center_wells.json")["leptons_three_centre"]
    P = [v["P_all"] for v in d.values()]
    assert max(P) < 0.027 and sum(P) / len(P) < 0.009

def test_scales():
    d = load("toe_pass12957_scales.json")
    assert 1e10 < d["M_HC_min_SuperK_5.9e33_GeV"] < 1e11
    assert 0 < d["log10_gap_to_lambda_zero_1.0"] < 1.5
