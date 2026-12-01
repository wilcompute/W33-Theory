"""Pass 12777."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_class_ratios():
    C = L("explore_pass12777_classratio.json")
    assert abs(C["Golay [[11,1,5]]"]["R"] - 16) < 1e-9
    assert C["qutrit Shor (swapped)"]["R"] < 1 < 2.61 < C["qutrit Shor (hopping = block phase)"]["R"]
    assert C["balanced SM (r = c - a)"]["R"] < 1 and C["local 8+6"]["R"] > 6
    assert all(s["R"] > 2.61 for s in C["search"] if s["p"] == 5 and s["R"])


def test_twoblock_exact():
    T = L("explore_pass12777_twoblock.json")
    assert T["original"]["max_ratio_full"] < 0.5
    assert T["balanced"]["max_ratio_full"] < 1.1
    assert T["local_8p6"]["min_ratio_full"] < 2.36 < 5.5 < T["local_8p6"]["rows"][1]["ratio_full"]
    assert 0.2 < T["local_8p6"]["crossing_full"][0] < 0.25


def test_exact_baryon_protection():
    B = L("explore_pass12777_baryon_full.json")
    for k in ("untwisted", "w4", "w5"):
        assert B[k]["allowed"] == 1107 and B[k]["allowed_dBnz"] == 0
    for k in ("w1", "w2", "w3"):
        assert B[k]["allowed_dBnz"] == 746 and B[k]["smallest_dB_violating"][0] == 3


def test_protocol_full_model():
    P = L("explore_pass12777_protocol.json")["runs"]
    f2, f4, b4 = P
    assert f2["max_Pb"] > 0.8 and f2["max_Pb"] > f4["max_Pb"] > b4["max_Pb"]
    assert f2["two_qutrit_gates"] < 3e5 and f2["eps_for_half"] < 1e-5


def test_width3_potts_complete():
    P = L("explore_pass12775_potts.json")
    assert abs(P["3x5"]["gstar_over_J"] - 2.629) < 0.01 and P["3x5"]["steepness"] < 0.345
