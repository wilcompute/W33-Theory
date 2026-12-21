"""Pass 13028: three-plane no-go, winding self term, combined Wilson lines."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def test_pass13028():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13028.json")))
    assert max(d["three_plane_max_coupling_rank"].values()) <= 1
    e = {(r["d"], r["m"]): r for r in d["winding_self_term"]}
    assert e[(0, 15.0)]["eps"] < 0.013 and e[(0, 2.0)]["eps"] > 0.3 and all(r["equal_weights_spread"] < 1e-6 for r in d["winding_self_term"])
    assert d["unbroken_dim"] == 15
