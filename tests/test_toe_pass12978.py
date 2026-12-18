"""Pass 12978: site flavour, 6D supergravity completion, pair stabiliser."""
import json, os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
J = lambda n: json.load(open(os.path.join(D, f"toe_pass12978_{n}.json"), encoding="utf-8"))

def test_three_families_sit_on_plus_three_curve():
    s = J("sugra"); r = s["E6"][2]; assert (r["n27"], r["self_intersection"], r["opposite_curve"], r["neutral_hypers"], r["genus_zero"]) == (9, 3, "SU3", 87, True)
    # gravitational anomaly and heterotic moduli agree
    assert 9 * 27 + 87 - 78 - 8 + 29 == 273 and s["heterotic_check"]["total"] == 37 + 30 + 20 == 87

def test_gaugino_forces_brane_fields_and_no_light_scalars():
    s = J("sugra"); g = s["gaugino"]; assert all(any(a != "0" for a in v["anomaly"]) for v in g.values())
    none = {k for k, v in g.items() if v["zero_modes_LH"] + v["zero_modes_RH"] == 0}; assert none == {"(1, 0, 2)", "(1, 1, 1)", "(1, 2, 0)"}
    assert all(sum(map(int, g[k]["anomaly"])) == 0 for k in none)
    assert all(sum(map(sum, v.values())) == 0 for k, v in s["scalars"].items() if k != "(0, 0, 0)")

def test_pair_stabiliser_cycles_colour_left_right():
    p = J("sugra")["pair_stabiliser"]; assert p["orbit_of_X"] == 480 and p["pair_stabiliser_order"] == 648 == 3 * p["A2_cubed"] and set(p["action_on_colour_L_R"]) == {"(0, 1, 2)", "(1, 2, 0)", "(2, 0, 1)"}

def test_site_flavour():
    f = J("sites"); assert .03 < f["X at the Higgs site"]["P"] < .06 and f["X at every site"]["P"] < .002
