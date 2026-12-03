"""Pass 12781."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_z3_curvature_is_three_colourability():
    S = L("explore_pass12781_z3curvature.json")["summary"]
    assert S["tested"] == 400 and S["heawood_mismatches"] == 0 and S["gauss_bonnet_all_4pi"]
    assert S["barycentric_eulerian_and_dimension_colouring_proper"] == S["barycentric_trials"]
    assert S["octahedron"]["deficits_over_2pi3"] == [1.0] * 6 and S["eulerian_fraction"] < 0.1
