"""Pass 12778."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_caging_deconfines_all_three_codes():
    C = L("explore_pass12778_cage.json")
    b, l, o = C["balanced15"], C["local_8p6"], C["original"]
    assert max(b["ratio_nophase"]) < 1.1 and min(b["best"]["ratio"]) > 50
    assert b["leading_CJ_nophase"] > 4 and b["best"]["leading_CJ"] < 0.03
    assert min(l["best"]["ratio"]) > 40 and l["ratio_nophase"][-1] < 1
    assert max(o["ratio_nophase"]) < 0.25 and o["best"]["ratio"][3] > 6 and o["best"]["ratio"][-1] > 15
    assert min(b["ratio_with_phase_noise"]["0.3"]) > 10


def test_frontier_8p6_optimal():
    F = L("explore_pass12778_frontier.json")
    fr = F["bipartitions"]["frontier"]
    assert abs(fr["4"]["R"] - 6.0377) < 1e-3 and fr["0"]["R"] > 30
    assert [round(fr[str(h)]["R"], 1) for h in range(5)] == sorted([round(fr[str(h)]["R"], 1) for h in range(5)], reverse=True)
    assert F["tripartitions"]["deconfined_fraction_by_invariants"]["4"][0] == 0
    oc = {(x["n"], x["cap"]): x["R"] for x in F["other_track_codes"]}
    assert abs(oc[(28, 3)] - 32 / 3) < 1e-9 and oc[(19, 4)] < 1.5


def test_baryon_triality_not_lepton():
    P = L("explore_pass12778_lepton.json")
    u = P["untwisted"]
    assert u["dB_mod3_as_check_combination"] == [[0, 0, 0, 1]]
    assert u["dL_mod3_as_check_combination"] == [] and u["allowed_with_absdB_ge3"] == 0
    assert sum(n for k, n in u["histogram"].items() if "dLmod3=0" not in k) > 700
    assert P["w1"]["allowed_with_absdB_ge3"] > 0


def test_end_to_end_window():
    E = L("explore_pass12778_endtoend.json")
    assert 0.2 < E["g_window_upper_edge"]["ratio_separate"] < 0.25
    rows = {(x["g"], x["couplings"]): x["r"] for x in E["lattices"]["3x4"]["rows"]}
    assert rows[(0.2, "ratio_separate")] < 0.02 and rows[(0.25, "ratio_separate")] > 0.7


def test_residual_flux_harmless():
    C = L("explore_pass12778_chiral.json")
    for r in C:
        if r["g_over_J"] >= 20:
            assert r["sector_spread"] < 0.02
    s = {(r["L"], r["phi_over_2pi3"], r["g_over_J"]): r["sector_spread"] for r in C}
    assert s[("3x4", -0.64, 2.65)] < 0.2 * s[("3x4", 0.0, 2.65)]
