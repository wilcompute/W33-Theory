"""Pass 13058: symmetric dS saddles, Z12 ALP mass, rotation, cascade Yukawa, two-field gravity."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13058():
    s = json.load(open(os.path.join(ROOT, "data", "toe_pass13058_ds.json")))
    assert len(s) >= 3 and all(not c["minima"] for c in s) and sum(c["stationary_positive"] for c in s) >= 10
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13058.json")))
    assert d["ALP_mass_Phi^12_eV"] < 1e-20 and d["Z12"]["lowest_operator"] == 12
    assert all(r["S_i_over_MP"] < 0.3 for r in d["rotation"]["rows"])
    assert abs(d["cascade_scalar"]["y_needed"] - 1.02) < 0.02
    g = d["two_field"]; assert g["beta"] == "1" and g["gamma"] == "1" and g["M_Komar"] == "2*a"
