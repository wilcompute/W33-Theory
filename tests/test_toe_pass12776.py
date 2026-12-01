"""Pass 12776."""
import json, os
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_holomorphic_coefficients_universal():
    C = L("explore_pass12776_coeff.json")
    for k in ("untwisted", "w1", "w2", "w3", "w4", "w5"):
        assert all(r["C"] == "1/3" and r["s_pattern"] == [1, 3, 4] and r["KJ"] == "169/32" for r in C[k]["logicals"])
    for k in ("w1", "w2", "w3"):
        assert C[k]["ratio_uddN_over_LQdN"] == [1.0, 1.0]
    assert not any("d^c d^c" in r["op"] for r in C["untwisted"]["logicals"])
    assert C["physics"]["Lambda_uddN_min_GeV"] > 1e15


def test_gadget_8p6_keeps_balance_and_holomorphic():
    g = L("explore_pass12776_gadget_8p6.json")
    assert g["dA"] == g["dB"] == 3 and g["holomorphic_weight3"] == 4 and g["n_qutrits"] == 16
    assert g["max_X_weight"] == 9 and min(g["g_m_over_J_range"]) >= 16


def test_gadget_random_splits_deconfined():
    g = L("explore_pass12776_gadget.json")["results"]
    for p in ("p7", "p5"):
        assert g[p]["balanced"] == g[p]["tried"] and g[p]["deconfined_fraction"] == 1.0
        assert g[p]["best"]["max_X_weight"] == 8
    t = L("explore_pass12776_gadget_targeted.json")
    assert t["5+5+4"]["n_filtered"] == 0 and t["4+4+3+3"]["n_filtered"] == 0


def test_potts_no_first_order_sharpening():
    P = L("explore_pass12776_potts.json")
    assert P["3x4"]["steepness"] < P["3x3"]["steepness"] and P["3x4"]["jump"] < P["3x3"]["jump"]
    assert P["2x6"]["steepness"] < P["2x4"]["steepness"]


def test_exact_vertex_balanced_deconfined_original_threshold():
    R = L("explore_pass12776_round.json")
    for cj, v in R["balanced"].items():
        assert v["min_ratio"]["restricted"] > 2.61 and v["min_ratio"]["full"] > 8
    o = R["original"]["CJ0.2500"]["crossing"]
    assert o["full"][0] < o["restricted"][0] < o["pert"][0] < 0.32 and o["full"][0] > 0.18


def test_transfer_ceiling_and_isolation():
    I = L("explore_pass12776_isolate.json")
    assert abs(I["base_max_Pb"] - 0.565) < 0.01 and I["cluster_alone_max"] > 0.98
    assert I["isolated_max_Pb"] > 0.98
    assert L("explore_pass12776_lowdin.json")["eps"] == 0.0
