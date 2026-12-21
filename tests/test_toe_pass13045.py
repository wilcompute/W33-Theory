"""Pass 13045: twisted-torus cover and rotation lift, E6 positivity, hexagonal odd link, OM5 E[2] invariance, K4."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13045():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13045.json")))
    assert d["half_commutator_c"] == "1" and d["rotation_lift_Gamma1"] and d["lift_orders"] == [3]
    assert all(v["j"] is not None for v in d["e6_positivity"].values())
    h = d["harmonic_ceiling"]; assert h["rectangular X/Y=203.27, (p,q)=(0,1)"] < 1e-11 and h["square X/Y=1, (p,q)=(0,1)"] > 0.8
    assert d["om5_E2_invariant"]
    assert d["K4"]["adjacency"] == [-1.0, -1.0, -1.0, 3.0] and d["K4"]["laplacian_3_minus_A"][1:] == [4.0, 4.0, 4.0]
