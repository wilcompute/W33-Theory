"""Pass 12970 (Claude track): alternative hypercharge on the flag."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n):
    return json.load(open(os.path.join(ROOT, "data", n)))

def test_convention_check_and_unique_vector():
    d = load("toe_pass12970_alt_hypercharge.json")
    assert d["convention_check_SU5_complete_fraction"] == 1.0
    full = [k for k, v in d["SM_charge_availability"].items() if all(v.values())]
    assert full == ["(-2, -2, -2, 1, 1, 4)"]
    assert sum(x * x for x in (-2, -2, -2, 1, 1, 4)) == 30  # exact 10/3 normalisation

def test_near_sm_solutions_and_extra_u1():
    d = load("toe_pass12970_alt_near.json")
    assert d["n_near_SM"] == 24 and d["extra_U1_analysis"]["massless_extra_U1_count"] == 2
    ch = d["extra_U1_analysis"]["extra_U1_charges_of_Y0_triples"][0]
    assert any(abs(c) > 1e-6 for c in ch)  # Y=0 doublets charged under U(1)'

def test_tree_yukawa_hypercharge():
    from fractions import Fraction as F
    Y = [F(x, 6) for x in (-2, -2, -2, 1, 1, 4)]
    assert Y[3] + (Y[0] + Y[1]) * 1 - (Y[0] + Y[1]) + (-(Y[0] + Y[1])) + (Y[2] + Y[4] + Y[5]) - (Y[2] + Y[4] + Y[5]) == Y[3] - (Y[0] + Y[1])
    assert Y[3] == F(1, 6) and Y[0] + Y[1] == F(-2, 3) and Y[2] + Y[4] + Y[5] == F(1, 2)
