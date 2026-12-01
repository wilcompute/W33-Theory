"""Pass 12764."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12764_round.json")))


def test_neutral_count_convention_independent():
    assert R["conventions"]["neutral_weight3_values"] == [14]


def test_no_neutral_operators_weight_4_5():
    for v in R["conventions"]["rows"].values():
        assert v["4"]["neutral"] == 0 and v["5"]["neutral"] == 0


def test_generation_coupled_code():
    g = R["generation_coupling"]["rows"]
    c = g["universal + family-weighted rows (8)"]
    assert c["triortho_violations"] == 0 and c["min_logical_weight_found"] == 3 and c["stabilizer_rows"] == 8
    assert g["universal rows only (4)"]["min_logical_weight_found"] == 2


def test_link_ber_no_jump_vs_pam3():
    r = [x for x in R["link_ber"]["rows"] if x["alpha"] == 0.3 and x["sigma"] == 0.03][0]
    assert r["nojump_ser_plain"] < r["pam3_ser_plain"] / 100
