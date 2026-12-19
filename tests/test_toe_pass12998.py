import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass12998_{n}.json")))
def test_patterns():
    d = load("patterns"); n, e, t = d["12_1_none"]["chi2"], d["12_1_eq"]["chi2"], d["12_1_turn"]["chi2"]
    assert n - e > 5 > n - t and d["4_1_none"]["chi2"] - d["4_1_eq+turn"]["chi2"] < 1.5
def test_pattern_not_revived(): assert min(load("revive")[k]["chi2"] for k in ("12_1", "4_1")) > 35
def test_right_angle_rule(): d = load("angle")["tolerance"]; assert abs(d["0"] - 90) < 1e-3 and d["1.0"] > 179
def test_wrapping_and_fate():
    d = load("global"); assert d["index_doublet"].startswith("-5*k/2") and d["fate"]["5"]["end"].startswith("flat") and "no vacuum" in d["fate"]["7"]["end"]
