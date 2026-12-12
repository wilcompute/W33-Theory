"""Pass 12905 (Claude track): perturbativity, orbifold port, computed A_S and lattice band, Z_M x Z_N DW search."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_perturbativity_limits():
    h = J("toe_pass12905_hybrid.json")
    assert abs(h["p_coeffs"]["a45"] - 19.2) < 1e-6 and abs(h["p_coeffs"]["a54"] - 8.0) < 1e-6 and abs(h["p_coeffs"]["b54"] - 100.8) < 1e-6
    assert 0.45 < h["limits"]["kap"]["M_Pl"] < 0.55 and 1.1 < h["limits"]["lam"]["M_Pl"] < 1.4
    p = h["perturbativity"]
    assert 50 < p["n_pert"] < 90 and 0.3 < min(p["frac_ok_pert"]) <= max(p["frac_ok_pert"]) < 0.45


def test_orbifold_lowers_success():
    o = J("toe_pass12905_hybrid.json")["orbifold"]["by_LambdaR"]
    assert o["10"]["frac"][0] < o["1.0"]["frac"][0] and o["100"]["frac"][0] < o["14"]["frac"][0]


def test_proton_band():
    p = J("toe_pass12905_hybrid.json")["proton"]
    assert 1.0e35 < p["tau_SU5_1e16"] < 1.6e35                      # agrees with the review normalisation (1e35)
    assert 2.0 < p["A_S_hybrid"]["e"] < p["A_S_hybrid"]["ec"] < 3.0
    assert p["tau_min_unifying_band"][0] > 1e36 and p["frac_inside_HK"] < 0.03
    c = p["control_SM"]; assert 2.2 < c["e"] < c["ec"] < 2.5


def test_F_values():
    F = J("toe_pass12905_hybrid.json")["F"]
    assert all(0.2 < v < 0.35 for v in F.values())


def test_zmzn_no_go_with_control():
    z = J("toe_pass12905_zmzn.json")
    assert z["n_solutions"] == 0 and len(z["groups"]) == 32 and "Z3xZ3" in z["groups"]
    assert z["control"]["ge11_noX"] > 0 and z["control"]["max_noX"] >= 11 > z["control"]["max_X"]
