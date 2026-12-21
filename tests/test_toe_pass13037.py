"""Pass 13037: flux condition for the twirl; unique K=-1 triplet matching the families on the twelve-flux torus."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13037():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13037.json")))
    fc = d["flux_condition"]
    assert fc["12"]["kind"] == "commute" and fc["6"]["kind"] == "anticommute" and fc["12"]["twirl_eigenvalues"] == [-1.0, 3.0]
    t = d["twelve_flux"]
    assert t["commutant_dim"] == 3 and sum(b["same_as_plus3"] for b in t["K_minus1_blocks"]) == 1
    assert all(b["same_up_to_phase"] for b in t["K_minus1_blocks"])
    assert d["lr_torus_automorphisms"]["order"] == 16 and 3 not in d["lr_torus_automorphisms"]["element_orders"]
    assert sorted(d["family_rotation_relative_phases"]) == [0.0, 0.0, 1.0]
