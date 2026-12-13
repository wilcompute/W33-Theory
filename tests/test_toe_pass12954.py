"""Pass 12954 (Claude track): opposite-sign magnetic Higgs potential, two-sector alignment, GJ check."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(name):
    return json.load(open(os.path.join(ROOT, "data", name)))


def test_concentrated_vacuum_is_rank_le_2_and_beats_parallel_minimiser():
    d = load("toe_pass12954_localized_higgs.json")
    m = d["L4_maximiser"]
    assert m["L4"] > 2 * m["minimiser_L4_parallel"]
    assert m["yukawa_rel_singular_values"][2] < 1e-6
    assert d["best_perfect_square"]["yukawa_rel_singular_values"][1] < 1e-10
    assert abs(m["validation_L4_N12"] - m["L4"]) < 1e-5
    big = [r for r in d["sextic_scan"] if r["b"] >= 0.5]
    assert all(r["sv_min"][2] > 0.5 for r in big)  # democratic again (parallel result)


def test_anatomy_discrete_not_flat():
    d = load("toe_pass12954_vacuum_anatomy.json")
    assert d["kernel"]["s2_max"] < 1e-10
    assert d["b0_summary"]["E_spread"] < 1e-6 and d["b0_summary"]["s3_max"] < 1e-6
    L = [p["L4"] for p in d["interpolation"]]
    assert min(L) < L[0] - 0.3


def test_attractive_alignment_and_no_cp():
    rows = load("toe_pass12954_two_sector_localized.json")["rows"]
    for r in rows:
        if r["eta"] < 0:
            assert r["Vtb_range"][0] > 0.999999 and r["Vcb_range"][1] < 1e-6 and r["J_absmax"] < 1e-12


def test_gj_fails_at_tan_beta_one():
    d = load("toe_pass12954_gj_double_ratio.json")
    assert 1.3 < d["ratio_pred_over_meas"] < 1.5
