"""Pass 12754."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12754_round.json")))


def test_decisive_window():
    rows = {r["M"]: r for r in R["decisive_window"]["rows"]}
    assert rows[2000.0]["dy_all"] <= 0.0175 and rows[4000.0]["dy_all"] > 0.0175


def test_nonuniversal_ratio_at_least_one():
    assert all(r["p_over_t"] >= 1.0 for r in R["nonuniversal"]["rows"] if r["delta_cY"] > 0)


def test_stabilizer_codes():
    h = R["stabilizer_holography"]["results"]
    assert h["2"]["pure"] and h["3"]["pure"] and h["3"]["legs"] == 106
    assert h["3"]["centre_min_interval"] < h["3"]["boundary"] / 2
    assert all(isinstance(r["S_min"], int) for r in h["3"]["rt"])


def test_portal_rescue_fails_stability():
    assert all(r["lambda_min"] is not None and r["lambda_min"] < -0.04 for r in R["portal_rescue"]["rows"])
