"""Pass 13053: radiative step match and fair null."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13053():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13053.json")))
    assert len(d["passing"]) == 1 and d["passing"][0]["coupling"] == "a3" and d["passing"][0]["f"] == 1.0 and d["passing"][0]["scale"] == "lower"
    assert len(d["variants"]) == 54 and 0.2 < d["kappa_only_rate"] < 0.4
