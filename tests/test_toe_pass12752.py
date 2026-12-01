"""Pass 12752."""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12752_round.json")))
F = json.load(open(os.path.join(ROOT, "data", "explore_pass12752_floorfit.json")))


def test_as_yukawa_fixed_point_excludes_completion():
    g = R["as_yukawa_fixed_point"]["grid"]
    assert all(r["y_low"] > 0.55 and r["lam_MPl"] < -0.05 for r in g)
    assert all(v["M_VL_GeV"] is None for v in R["as_yukawa_fixed_point"]["predictions"].values())


def test_fcc_yprime_systematics_limited():
    f = R["fcc_yprime"]
    assert f["best"]["dy"] < 0.017 < f["worst"]["dy"] and all(r["width_over_M"] < 0.01 for r in f["rows"])


def test_flm_exact_in_qutrit_code():
    for r in R["flm_qutrit"]["rows"]:
        assert abs(r["(0, 1)"] - 2 * math.log2(3)) < 1e-8
        assert abs(r["(0, 1, 2)"] - r["S_bulk"] - 2 * math.log2(3)) < 1e-8


def test_floor_curve_to_30TeV():
    m = F["fits_a_plus_b_lnM"]["median"]
    assert -0.07 < m["b"] < -0.045 and len(F["rows"]) == 7
