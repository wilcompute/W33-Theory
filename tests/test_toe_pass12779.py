"""Pass 12779."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_simultaneous_caging_beats_C_only():
    S = L("explore_pass12779_simcage.json")
    b = S["balanced"]
    assert min(b["simultaneous"]["ratio_with_mixed"][:5]) > 80 > b["C_only"]["ratio_with_mixed"][3]
    assert min(S["local8+6"]["simultaneous"]["ratio_with_mixed"]) > 30


def test_sublattice_realisation():
    S = L("explore_pass12779_sublattice.json")
    assert all(r["sector_spread"] < 0.02 for r in S if r["g_over_J"] >= 20)


def test_charged_scalar_theorem():
    C = L("explore_pass12779_charged.json")
    assert C["total"] == 102 and C["violations"] == 0


def test_rpv_needs_N():
    R = L("explore_pass12779_rpv.json")
    assert R["all_weight3_holomorphic_need_N"] and not R["QQQL_allowed"]


def test_sm_holonomy_deconfines():
    H = L("explore_pass12779_holonomy.json")
    assert abs(H["best_leading_CJ"] - 0.57483) < 1e-4 and min(H["ratio"]) > 7.5
    S = L("explore_pass12779_subholonomy.json")
    assert abs(S["colour Cartans only"]["C"] - (0.25 + 3 * 0.1375 + 3 * 0.12222)) < 2e-3


def test_exact_cages_and_minimax():
    E = L("explore_pass12779_exactopt.json")
    for name in ("original", "balanced15", "local_8p6"):
        assert max(E[name]["target_0.2"]["ratio"]) > 1e9                    # exact zero at the target
    assert min(E["local_8p6"]["target_0.2"]["ratio"]) > 40
    M = L("explore_pass12779_window_minimax.json")
    assert M["ratio"][3] > 10 and M["ratio"][4] > 100 and M["ratio"][5] > 300


def test_universal_colour_filtering():
    F = L("explore_pass12779_families.json")
    for name in ("original", "balanced15", "local_8p6"):
        assert {"L L e^c", "L Q d^c"} <= set(F[name]["families"]["neutral"]["content"])
        assert F[name]["families"]["other"]["n"] == 0
    assert F["local_8p6"]["families"]["coloured"]["n"] == 0
    assert abs(F["original"]["colour_holonomy"]["C"] - F["original"]["families"]["neutral"]["amp"]) < 1e-9
    assert max(F["original"]["all_SM_holonomy"]["exact_ratio"]) < 2.65


def test_family_flux_does_not_cage():
    F = L("explore_pass12779_family.json")
    for cls in ("(1, 0, 0)", "(1, 1, 1)"):
        v = F[cls]["family_holonomy"]; assert max(v) - min(v) < 1e-9
    assert F["(1, 1, 1)"]["best_Z3_first12"] < 0.01


def test_cylinders_quasi_1d():
    D = L("explore_pass12779_dmrg_merged.json")
    for W in ("W3", "W4"):
        fe = D[W + "_finite_entanglement"]; assert fe["xi200"] > 1.5 * fe["xi100"]
