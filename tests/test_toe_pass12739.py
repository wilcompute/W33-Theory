"""Pass 12739."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "explore_pass12739_round.json")))


def test_running_koide_constant_and_off():
    pts = D["running"]["points"]
    qs = [p["Q"] for p in pts.values()]
    assert max(qs) - min(qs) < 1e-5 and min(q - 2 / 3 for q in qs) > 1e-3


def test_both_circulant_pmns_fails():
    assert D["both_circulant"]["best_any_assignment"]["chi2"] > 100


def test_ternary_adder_correct_and_costlier():
    t = D["ternary_adder"]
    assert t["exhaustive_4trit_ok"] and t["ternary_gates"] > 3 * t["binary_gates"]
    c = t["carry_chains"]["32"]
    assert 2.0 < c["ratio_positions"] < 3.0
