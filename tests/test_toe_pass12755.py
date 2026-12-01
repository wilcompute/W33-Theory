"""Pass 12755."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12755_round.json")))


def test_mixing_ratio_invariant_and_lambda_unchanged():
    m = R["mixing_partner"]
    assert abs(m["ratio_end"] - m["ratio_start"]) < 1e-8 and abs(m["lambda_mix"] - m["lambda_equiv_single"]) < 1e-8


def test_hyperbolic_patch():
    h = R["hyperbolic_54"]
    assert h["pure"] and h["boundary"] == 25 and h["centre_min_interval"] < 13
    assert all(r["S_max"] <= r["L"] for r in h["rt"])


def test_discrete_bekenstein_hawking():
    for r in R["black_holes"]["rows"]:
        assert r["S_boundary"] == r["horizon_legs"] == r["S_horizon"]
