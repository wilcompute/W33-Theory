"""Pass 12791."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_delta27_filtering_iff_clock():
    D = L("explore_pass12791_delta27.json")
    assert D["characters_ok"] and D["filtering_iff_clock"]
    assert all(abs(x - D["neutral_core"]) < 1e-9 for x in D["clock_CJ"])
    assert min(D["shift_only_CJ"]) > 2.0 and abs(max(D["shift_only_CJ"]) - D["C_nophase"]) < 1e-5


def test_speed_runs_linear_photon_window():
    for U in (0.25, 0.5, 0.75):
        r = L(f"explore_pass12791_speed_U{U}_L6.json")
        assert 0.45 < r["shape"][0] < 0.8                  # bent toward zero at small q, not RK-flat
        assert 2.0 < r["c_estimate"] < 6.0
        assert all(0.6 < x < 1.5 for x in r["polarisation_ratio_yy_over_zz"])   # S_yy = S_zz within statistics


def test_alpha_floor():
    A = L("explore_pass12791_alpha.json")["rows"]
    g2 = [r["g2"] for r in A]
    assert all(1.0 < x < 1.6 for x in g2)                  # renormalised coupling ~ flat
    assert all(r["g2"] > 1.3 * r["g2_bare"] for r in A)    # well above bare sqrt(U/J)
    assert all(8 < r["inv_alpha"] < 12 for r in A)
