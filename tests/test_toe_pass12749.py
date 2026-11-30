"""Pass 12749."""
import json, math, os
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12749_round.json")))
H = json.load(open(os.path.join(ROOT, "data", "explore_pass12749_holo.json")))
F = json.load(open(os.path.join(ROOT, "data", "explore_pass12749_floorfit.json")))


def test_qnm_fundamental_and_ln3_limit():
    q0 = R["QG2_qnm"]["rows"][0]
    assert abs(q0["re"] - 0.747343) < 1e-5 and abs(q0["im"] + 0.177925) < 1e-5
    assert abs(R["QG2_qnm"]["extrapolated_re"] / (math.log(3) / (4 * math.pi)) - 1) < 0.01


def test_immirzi_values():
    g = R["QG3_immirzi"]
    assert abs(g["DL_Meissner"] - 0.2375) < 0.001 and abs(g["ABCK"] - 0.2741) < 0.001 and abs(g["dreyer_ln3"] - 0.1236) < 0.001


def test_asymptotic_safety_above_floor():
    for r in R["QG1_asymptotic_safety"]["rows"]:
        assert r["y_AS"] > r["floor_mu0"] + 0.03 and r["lambda_min_below_MPl"] < 0


def test_perfect_tensor_ternary_only():
    assert all(abs(v - 2 * math.log2(3)) < 1e-9 for v in H["AME43_entropies"].values())
    assert H["qubit_best_min_entropy"] < 1.9


def test_floor_curve_falls():
    b = F["fits_a_plus_b_lnM"]["median"]["b"]
    assert b < -0.03 and 4 < F["M_TeV_where_floor_equals_0p35"]["median"] < 9


def test_kick_is_harmful():
    k = {r["dphi0"]: r["chi2"] for r in R["kick"]["rows"]}
    assert min(k, key=k.get) == 0.0


def test_qudit_results():
    Q = json.load(open(os.path.join(ROOT, "data", "explore_pass12749_qudit.json")))
    hb = Q["hashing_threshold"]
    assert abs(hb["2"] - 0.1893) < 1e-3 and hb["2"] < hb["3"] < hb["5"]
    rows = {r["squeezing_dB"]: r for r in Q["gkp_radix"]["rows"]}
    assert rows[10]["uncoded_max_d"]["0.01"] == 3 and rows[8]["uncoded_max_d"]["0.01"] == 2
    assert all(r["best_rate"] <= r["gaussian_bound"] + 1e-9 for r in Q["gkp_radix"]["rows"])
    assert [round(r["S_over_log3"], 6) for r in Q["holographic_tree"]["rows"]] == [1, 2, 1, 2, 3, 2]


def test_late_coupling_removes_lensing_cost():
    B = json.load(open(os.path.join(ROOT, "data", "explore_pass12749_joint_Blate.json")))
    assert B["chi2_best"] < 1398.92 and B["parts"]["lens"] < 1
