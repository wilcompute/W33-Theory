"""Pass 12780."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_two_site_phases_reach_global_optimum():
    M = L("explore_pass12780_minphase.json")
    for name, opt in (("balanced15", 7 / 240), ("original", 0.0833)):
        rows = {r["s"]: r["C"] for r in M[name]["rows"]}
        assert rows[0] > 0.5 and abs(rows[2] - opt) < 1e-3 and rows[1] > rows[2]


def test_custodial_logical_charge():
    C = L("explore_pass12780_custodial.json")
    assert C["c_equals_2T3L_plus_2T3R"] and not C["c_in_SM_span_mod3"]


def test_colour_free_design_rule():
    D = L("explore_pass12780_colourfree.json")
    s, t = D["single_check_15"], D["ancilla_split_16"]
    assert s["n_distance3"] == 68 and s["n_colour_free"] == 4 and s["best"]["n_coloured"] == 0
    assert t["n_colour_free"] == 1 and abs(t["best"]["R"] - 6.0377) < 1e-3 and t["best"]["n_coloured"] == 0
    assert s["corr_coloured_fraction_vs_R"] < -0.5 and t["corr_coloured_fraction_vs_R"] < -0.8
    E = L("explore_pass12780_cf15_exact.json")
    best = max(E, key=lambda x: x["ratio"][0])
    assert best["ratio"][0] > 4 and best["ratio"][1] > 3.4 > 2.65 > best["ratio"][2]


def test_shor_cage_exact_to_all_orders():
    S = L("explore_pass12780_shor_separate.json")
    assert max(S["Z3 caged"]["J"]) < 1e-12 and min(S["no phase"]["J"]) > 1e-3


def test_char3_diagonal_obstruction():
    I = L("explore_pass12780_isotropic.json")
    ternary = [r for r in I if r["field"] in ("F9", "F27", "F81") and r["d"] == 3 and r["nonzero_q_modes"] > 0]
    assert ternary and all(r["isotropic"] > 0 for r in ternary)
    assert any(r["field"] == "F7" and r["d"] == 3 and r["nonzero_q_modes"] > 0 and r["isotropic"] == 0 for r in I)


def test_nu_dressed_seesaw_coincidence():
    N = L("explore_pass12780_nudressed.json")
    r = [x for x in N["rows"] if x["M"] == "M_GUT" and x["n_N"] == 2]
    assert all(0.4 < x["v_N_over_MR"] < 1.2 for x in r)


def test_colour_free_15_caged():
    C = L("explore_pass12780_cf15_cage.json")
    assert C["n_reps"] == 7 and C["capacity"] == 3 and min(C["best"]["ratio"]) > 50 and max(C["ratio_nophase"][3:]) < 1


def test_spin2_rank_outside_char3():
    S = L("explore_pass12780_staggered.json")
    get = lambda f, Lv: next(r for r in S if r["field"] == f and r["L"] == Lv)
    assert get("F9", 4)["isotropic"] == 21 and get("F9", 2)["isotropic"] == 1
    for f, Lv in (("F7", 3), ("F13", 3), ("F13", 6)):
        r = get(f, Lv); assert r["isotropic"] == 0 and set(r["rank_histogram"]) == {"2"}
    C = L("explore_pass12780_spin2_field.json")
    assert all(set(r["rank_histogram"]) == {"2"} for r in C if r["field"] in ("F7", "F13"))
    assert all("1" in r["rank_histogram"] for r in C if r["field"] in ("F9", "F27"))
