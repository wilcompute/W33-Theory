"""Pass 13047: charge balance, Landau step ratios vs S, wall character pairing."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13047():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13047.json")))
    cb = d["charge_balance"]; assert cb["N=4"]["integer"] and not cb["N=12"]["integer"]
    r = d["overlap_hierarchy"]["results"]
    assert abs(r["12"]["step_ratio"] - 3) < 1e-3 and abs(r["9"]["step_ratio"] - 2) < 1e-3
    assert abs(d["overlap_hierarchy"]["S_step_ratio"] - 0.97) < 0.01
    assert d["wall_characters"]["fixed"] == [[0, 0]] and d["wall_characters"]["pairs"] == 4
