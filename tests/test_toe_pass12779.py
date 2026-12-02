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
