"""Pass 12781."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_z3_curvature_is_three_colourability():
    S = L("explore_pass12781_z3curvature.json")["summary"]
    assert S["tested"] == 400 and S["heawood_mismatches"] == 0 and S["gauss_bonnet_all_4pi"]
    assert S["barycentric_eulerian_and_dimension_colouring_proper"] == S["barycentric_trials"]
    assert S["octahedron"]["deficits_over_2pi3"] == [1.0] * 6 and S["eulerian_fraction"] < 0.1


def test_curvature_defects_cost_caging():
    import math
    C = L("explore_pass12781_curvedcage.json")
    assert C["lower_bound_ceil_odd_over_4_holds"] and not C["upper_bound_odd_over_2_holds"]
    ico = next(r for r in C["rows"] if r["name"] == "icosahedron"); octa = next(r for r in C["rows"] if r["name"] == "octahedron")
    assert ico["odd_vertices"] == 12 and ico["min_uncaged"] == 3 and octa["min_uncaged"] == 0


def test_rpv_flavour_diagonal():
    R = L("explore_pass12781_rpvflavour.json")
    assert sorted(R["LQd"]) == ["(0, 0, 0)", "(1, 1, 1)", "(2, 2, 2)"] and sorted(R["LLe"]) == ["(0, 0, 0)", "(1, 1, 1)", "(2, 2, 2)"]
    assert R["lambda_prime_i_kk_allowed"] == [[0, 0], [1, 1], [2, 2]]
    assert R["LQd"]["(2, 2, 2)"] == [[0, 0, 1], [0, 0, 2]]
