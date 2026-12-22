"""Pass 13057: symmetric-wall continuation, ALP window, cascade target, beta."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13057():
    c = json.load(open(os.path.join(ROOT, "data", "toe_pass13057_cont.json")))
    assert c[0]["minimum"] and abs(c[0]["energy"] - 1.0069e-3) < 1e-6
    fail = [r for r in c if not r["minimum"]][0]; assert 1e-8 < fail["lam"] < 1e-6
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13057.json")))
    assert all(v["f_ok"] for v in d["alp"]["by_coupling"].values()) and min(v["n_min"] for v in d["alp"]["by_coupling"].values()) >= 8
    t = d["cascade_target"]; assert abs(t["inv_alpha_S1"][0] - 42.0) < 0.5 and abs(t["b"][0] - 6.9) < 0.3
    b = d["beta"]; assert b["beta_at_rule"] == "3/4" and b["c_for_beta1"] == "[2]"
    s = json.load(open(os.path.join(ROOT, "data", "toe_pass13057_ds.json")))
    assert not any(r["positive_min"] for r in s["symmetric_wall_scan"])
