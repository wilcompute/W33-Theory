"""Pass 12748."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12748_round.json")))
F = json.load(open(os.path.join(ROOT, "data", "explore_pass12748_floor.json")))


def test_apparent_crossing_signs():
    w = R["apparent_w"]["rows"]
    assert w["w0wa best"]["desi_like_crossing"] and w["B' best (beta > 0)"]["desi_like_crossing"]
    assert not any(v["desi_like_crossing"] for k, v in w.items() if "beta=-" in k)
    assert w["w0wa best"]["w_app"]["2.0"] < w["B' best (beta > 0)"]["w_app"]["2.0"] < -1


def test_floor_band():
    rows = {r["M_VL_GeV"]: r for r in F["rows"]}
    assert 0.34 < rows[1740.0]["p2_5"] < 0.36 and rows[8000.0]["median"] < rows[1740.0]["median"]


def test_ternary_codes_lose_at_equal_swing():
    rows = [r for r in R["codes"]["rows"] if r["binary_cell_p"] == 1e-4]
    tg = [r for r in rows if "ternary Golay" in r["code"]][0]; bb = [r for r in rows if "BCH [31,21,5]" in r["code"]][0]
    assert tg["cells_per_bit"] < bb["cells_per_bit"] and tg["fail_per_bit"] > 1e3 * bb["fail_per_bit"]


def test_signed_beta_prefers_positive():
    b = json.load(open(os.path.join(ROOT, "data", "explore_pass12747_joint_Bsigned.json")))
    assert b["best"][4] > 0 and b["P_beta_neg"] < 0.5
