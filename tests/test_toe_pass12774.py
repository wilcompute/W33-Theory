"""Pass 12774."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12774_round.json")))
P = json.load(open(os.path.join(ROOT, "data", "explore_pass12774_potts.json")))


def test_balanced_codes_deconfined_sm_family_unbalanced():
    c = {x["code"].split(" ")[0] + x["code"].split(" ")[1]: x for x in R["balanced_codes"]}
    g = [x for x in R["balanced_codes"] if "Golay" in x["code"]][0]
    assert g["dA"] == g["dB"] == 5 and g["deconfined"]
    assert all(x["deconfined"] for x in R["balanced_codes"] if "Shor" in x["code"])
    assert R["sm_labelled_c_scan"]["census"] == {"dA=3,dB=7": 16384} and R["sm_labelled_c_scan"]["balanced_count"] == 0


def test_holomorphic_rule_all_c():
    h = R["sm_labelled_c_scan"]["holomorphic_rule"]
    assert h["n_holomorphic_supports"] == 4 and h["all_holomorphic_logical"] == 16384 and h["holomorphic_top_when_logical"] == 16384
    for k, v in R["sign_structure"].items():
        assert v["signed_sign_sum"] == ([0] * 5 if k.startswith("holomorphic") else [2] * 5)


def test_multiplet_splitting_J_independent_h4():
    t = R["multiplet_tunnelling"]
    assert t["J_dependence_h0.1"] < 1e-6 and t["J_dependence_h0.3"] < 1e-6
    assert abs(t["h0.3_A1"]["min_splitting"] / t["h0.1_A1"]["min_splitting"] - 81) < 0.5


def test_potts_reduction_and_drift():
    g = [P[k]["gstar_over_J"] for k in ("2x2", "2x3", "3x3", "3x4")]
    assert abs(g[0] - 2.34) < 0.05 and g[3] > g[2] > g[0]
