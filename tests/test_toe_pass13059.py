"""Pass 13059: no bounded symmetric stationary points; six chiral Delta pairs; thermalisation numbers."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13059():
    s = json.load(open(os.path.join(ROOT, "data", "toe_pass13059_ds.json")))
    assert len(s) == 8
    bounded = [p for c in s for p in c["points"] if p["X"] < 1e10 and p["energy"] > 1e-12]
    assert bounded == []
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13059.json")))
    assert d["anomaly"]["min_pairs"] == 6
    assert d["thermalisation"]["3e+05"]["b_needed"] < 2e-4
