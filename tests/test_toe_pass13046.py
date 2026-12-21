"""Pass 13046: 60-degree lift, orientifold points, window, length null, projection."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13046():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13046.json")))
    assert d["P_hom"] and d["R3_hom"] and d["R6_hom"] and d["orders"]["R6"] == [6] and d["orders"]["P"] == [2]
    assert sorted(d["fixed_points"]["rotation_orbits"]) == [1, 3]
    lo, hi = d["window"]["numeric"]; assert abs(lo - 0.25) < 1e-3 and abs(hi - 49 / 192) < 1e-3
    assert not d["lengths"]["both_within_10pct"] and d["lengths"]["null_rate_both"] > 0.1
    assert d["projection"]["P_alone_keeps"] == 2 and d["projection"]["with_second_momentum_keeps"] == 3
