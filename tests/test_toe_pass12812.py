import json
import os


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return json.load(f)


def test_exact_e8_z3_e6_a2_breaking_certificate():
    o = load("explore_pass12812_heterotic_z3.json")
    assert o["n_e8_roots"] == 240
    assert o["candidate_v_fixed_roots"] == 78
    assert o["candidate_v_component_sizes"] == [6, 72]
    assert o["candidate_v_is_e6_a2"]
    assert o["n_e6_a2_shift_candidates"] > 0
    assert o["claim"] == "exact_e6_a2_breaking_certificate"
