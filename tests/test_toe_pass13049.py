"""Pass 13049: E6 charges, family index, K3 counting, Casimir sign, S step-ratio band."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13049():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13049.json")))
    c = d["charges_in_units_of_16_in_27"]
    assert c["the_27"] == {"4.0": 1, "1.0": 16, "-2.0": 10} and c["the_78_roots"]["3.0"] == 16 and c["the_78_roots"]["-3.0"] == 16
    assert d["index"]["n27=0,M=1"] == 3 and d["k3"]["6"] == 0
    assert d["casimir_values"]["difference"] > 5
    a = json.load(open(os.path.join(ROOT, "research", "flavour_check", "step_ratio_0.97_0.93_0.95.json")))
    b = json.load(open(os.path.join(ROOT, "research", "flavour_check", "step_ratio_0.99_1.01_0.90.json")))
    assert a["0.97"] < 3 and b["1.01"] > 20 and a["0.95"] > 10
