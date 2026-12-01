"""Pass 12757."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12757_round.json")))


def test_three_ring_log_law():
    t = R["three_ring"]
    assert t["tiles"] == 201 and t["boundary"] > 300
    assert t["resid_log"] < t["resid_lin"] / 5 and t["late_slope"] < 0.05
    assert 5 < t["c_eff_if_log"] < 10


def test_islands_after_page_time():
    i = R["islands"]
    assert i["S_horizon"] == i["horizon_legs"] == 5
    assert all(k is not None and k > p for k, p in zip(i["decoding_k"], i["page_k"]))


def test_hl_lhc_correction():
    h = R["hl_lhc_published"]
    assert h["discovery_TeV"] < h["current_excl_TeV"]
