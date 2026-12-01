"""Pass 12763."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12763_round.json")))
O = json.load(open(os.path.join(ROOT, "data", "explore_pass12763_ops.json")))


def test_sm_code_reproduced():
    s = R["sm_code"]
    assert s["Z_distance"] == 3 and s["dual0_dim"] - s["dual_dim"] == 1
    assert abs(s["leading_coeff"] - 6.25) < 1e-9 and s["n_min_supports"] == 25
    assert abs(s["threshold"] - 0.230) < 0.002


def test_operator_neutral_count():
    assert O["patterns"] == 50 and O["gauge_neutral_patterns"] == 14


def test_family_and_three_gen():
    t = R["three_generations"]
    assert not t["nonzero"] and t["min_logical_weight_le2"] == 2


def test_eye_gain():
    e = {r["alpha"]: r for r in R["eye"]["rows"]}
    assert e[0.3]["no_jump"] > 3 * e[0.3]["unconstrained"] and e[0.4]["unconstrained"] < 0 < e[0.4]["no_jump"]
