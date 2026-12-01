"""Pass 12770."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12770_round.json")))
T = json.load(open(os.path.join(ROOT, "data", "explore_pass12770_tinker.json")))
TO = json.load(open(os.path.join(ROOT, "data", "explore_pass12770_torus.json")))


def test_ladder_scaling_contrast():
    g = R["finite_size"]["growth_exponent"]
    assert abs(g["SM code"]) < 0.2 and g["Golay g/D=0.1"] < -0.8


def test_index_exchange_splits_copies():
    c = R["e6_index_exchange"]["classes"]
    assert c["-0.8333"]["Ix_values"] == [0.0] and c["1.1667"]["Ix_values"] == [0.25]


def test_flipped_ratio():
    f = R["flipped_virtual"]
    assert f["ratio_ledq_lequ_LNLe"][:2] == ["9/4", "3"] and f["epsP_combination"] == "2" and f["epsS_combination"] == "14"


def test_dfe_closes_moderate_channel():
    b = R["dfe_chiplet"]["best"]
    assert b["moderate @ 1e-12, tap 10 fJ"]["scheme"] == "NRZ" and b["harsh @ 1e-12, tap 10 fJ"] is None


def test_kj_census_universal():
    cs = {(r["twist"], r["p"]): r for r in T["census"]}
    for r in cs.values():
        assert r["integer_tri_max"] == 0 and r["lower_weight_logical"] is None
        assert r["weight3_logicals"] == 25 * (r["p"] - 1)
        n = r["weight3_logicals"] // 25
        assert r["KJ_census"] == {"27/8": 9 * n, "49/12": 12 * n, "169/32": 4 * n}


def test_torus_levels_present():
    assert set(TO["rows"]) == {"SM code", "Golay g/D=0.1", "pure gauge J=0"}


def test_torus_gap_is_12J_and_pure_gauge_h4():
    import math
    rows = TO["rows"]
    for n, J in (("SM code", 12 / 49), ("Golay g/D=0.1", 1 / 1035.72241183)):
        assert abs(rows[n][0]["gap_E1_E0"] / (12 * J) - 1) < 1e-3
    g = rows["pure gauge J=0"]
    e = math.log(g[2]["gap_E1_E0"] / g[0]["gap_E1_E0"]) / math.log(g[2]["h"] / g[0]["h"])
    assert 3.8 < e < 4.4
