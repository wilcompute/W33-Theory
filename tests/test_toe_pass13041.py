"""Pass 13041: real selection amplitudes in ratio sqrt3, 7% window, positivity."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13041():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13041.json")))
    k = d["kappa"]; assert abs(k["kappa_Delta"][1]) < 1e-8 and abs(k["kappa_D"][1]) < 1e-8 and abs(k["ratio"] - math.sqrt(3)) < 1e-5
    assert 0.05 < abs(d["tuning"]["relative_width"]) < 0.1
    assert all(v["j_example"] is not None for v in d["positivity"].values())
    assert all(min(v["weights"].values()) > 0.05 for v in d["point_couplings"].values())
