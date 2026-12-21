"""Pass 13048: Horava-Witten scales, wall group = G162/centre."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13048():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13048.json")))
    hw = [r for r in d["horava_witten"] if r["Mc"] == 5.6e15]
    assert all(not r["below_M11"]["S0"] and r["below_M11"]["S1"] for r in hw)
    assert all(v["Mc_min"] > 7e16 and not v["rho_positive_and_larger_than_1_over_M11"] for v in d["S0_needs"].values())
    w = d["wall_clifford"]; assert w["found"] and w["unitary"] and w["order_mod_phase"] == 3
    assert d["wall_group_mod_phases"] == 54
