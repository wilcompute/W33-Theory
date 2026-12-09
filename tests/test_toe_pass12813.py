import json
import os


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_exact_z3_wilson_pair_residual_certificate():
    path = os.path.join(ROOT, "data", "explore_pass12813_exact_wilson_pairs.json")
    with open(path, encoding="utf-8") as f:
        o = json.load(f)
    assert o["n_e8_roots"] == 240
    assert o["base_fixed_roots"] == 78
    assert o["base_component_sizes"] == [6, 72]
    assert o["n_nonzero_wilson_vectors"] == 6560
    assert o["n_rank2_z3_subspaces"] == 896260
    assert o["claim"] == "exact_z3_wilson_pair_residual_certificate"
