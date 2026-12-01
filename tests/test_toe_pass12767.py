"""Pass 12767 (round + cross-track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12767_round.json")))
X = json.load(open(os.path.join(ROOT, "data", "explore_pass12767_cross.json")))


def test_twisted_charge_rule():
    o = R["operator_selection"]
    assert o["rule_matches_syndrome"] and o["n_neutral_patterns"] == 100
    assert o["contents"]["d^c nu^c ~e^c ~u^c"]["code_realisations"] == 0          # O_duNe
    assert o["contents"]["d^c d^c nu^c u^c"]["code_realisations"] == 0            # O_uddN (B-violating)
    assert o["contents"]["L L e^c nu^c"]["code_realisations"] == 1


def test_radiative_portal_shift():
    for r in R["radiative_portal"]["rows"]:
        assert -0.07 < r["kappa_M1_if_zero_at_MPL"] < -0.03
        assert 0.01 < r["portal_shift_zero_at_MPL"] < 0.03 and abs(r["portal_shift_zero_at_M1"]) < 0.002


def test_family_ladder():
    d = {r["checks"]: r["distance"] for r in R["family_codes"]["rows"]}
    assert d == {4: 2, 8: 3, 12: 3}


def test_rs_chiplet_verified():
    c = R["chiplet"]
    assert c["formal_single_error_proof"] and c["yosys_cells"]["rs1513_enc"] > 0 and c["yosys_cells"]["rs1513_dec"] > 0


def test_random_tensor_peak_moves():
    assert R["random_tensor"]["argmax_d"] > 3


def test_sm_locality_spectrum():
    s = X["locality_spectrum"]["classes"]
    assert s["X^0 Z^1"]["distance"] == 3 and s["X^0 Z^1"]["N_min"] == 25
    assert s["X^1 Z^0"]["distance"] == 7


def test_no_transversal_T_in_golay_codes():
    for code in ("dressed", "golay"):
        for v in X["transversal_T_test"][code].values():
            assert not v["nowhere_zero_weight_found"]


def test_virtual_ratio():
    assert X["virtual_third_order"]["ratio_LNLe_LNQd_QuNL"] == ["1", "3", "9/4"]
