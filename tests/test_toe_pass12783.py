"""Pass 12783."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_confinement_is_colour_filtering():
    A = L("explore_pass12783_confinement_lr.json")["confinement_filtering"]
    for k, v in A.items():
        assert abs(v["haar_average"] - v["neutral_core"]) < 0.01 and abs(v["centre_symmetric"] - v["neutral_core"]) < 1e-9


def test_left_right_unification_scale():
    B = L("explore_pass12783_confinement_lr.json")["left_right"]
    assert 1e9 < B["best_unification"]["v_R"] < 3e10 and abs(B["best_unification"]["BL_mismatch"]) < 0.5
    assert abs(B["at_vR_4e14"]["BL_mismatch"]) > 5


def test_qutrit_links_have_maxwell_term():
    Q = L("explore_pass12783_qlink.json")
    h, s1 = Q["spin-1/2"], Q["spin-1"]
    assert h["gauss_sector_dim"] == 880 and s1["gauss_sector_dim"] == 146343
    assert max(r["plaquette_expectation"] for r in h["rows"]) - min(r["plaquette_expectation"] for r in h["rows"]) < 1e-6
    p = [r["plaquette_expectation"] for r in s1["rows"]]
    assert p[0] < 2 < 3.3 < p[-1] and s1["rows"][0]["mean_e2_per_link"] < 0.1 < 0.4 < s1["rows"][-1]["mean_e2_per_link"]
