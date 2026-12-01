"""Pass 12771."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", f"explore_pass12771_{n}.json")))
R, KJ, GA, TR = L("round"), L("kj"), L("gauss"), L("trotter")


def test_d_tensor_not_independent():
    d = R["e6_d_tensor"]
    assert d["triads"] == 45 and d["rank_1_O78_Ix"] == 3 and d["rank_with_Id"] == 3 and d["max_residual"] < 1e-5
    c = d["Id_equals"]
    assert abs(c["alpha"] - 1 / 3) < 1e-6 and abs(c["beta_O78"] + 0.5) < 1e-6 and abs(c["gamma_Ix"] - 1) < 1e-6
    assert all(x["rank"] == 4 for x in d["u1_rescaling_test"])


def test_pion_dominates_beta():
    f = R["flipped_vs_data"]
    lo, hi = f["epsP_ee_90"]
    assert -2e-7 < lo < 0 < hi < 1e-6
    assert f["reach_TeV_over_sqrt_c0"]["pion"] > 10 * f["reach_TeV_over_sqrt_c0"]["beta"]


def test_kj_scan_sharpens():
    s = KJ["scan"]
    assert s["3"]["peak"] < 1 and s["4.083"]["peak"] < 1 and s["64"]["peak"] > 4
    assert KJ["patterns_min_total_syndrome_weight"]["16"]["pattern"] == [1, 11, 11]


def test_gauss_projected_nine_sectors():
    r = GA["2x2"]["rows"][0]
    assert r["spread9"] < 1e-3 and r["gap_to_first_excitation"] > 5
    e = GA["2x2"]["rows"][0]["spread_exponent_to_next"]["(1, 0)"]
    assert 3.8 < e < 4.6


def test_trotter_resolves_sm_gap():
    sm = [x for x in TR["rows"] if x["code"] == "SM code" and x["h"] == 0.1][0]
    assert TR["n_flat4"] == 12 and sm["best"]["dt"] == 0.4 and sm["best"]["two_qutrit_gates"] == 102
