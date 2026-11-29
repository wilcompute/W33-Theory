"""Pass 12736: lepton triangle round three."""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "explore_pass12736_round.json")))


def test_det_identity():
    c = D["completeness"]
    assert abs(c["det_over_A3"] - c["det_formula"]) < 1e-9 and abs(c["det_at_B2_2"] - c["det_over_A3"]) < 1e-4


def test_flux_equals_Q_returns_two_thirds():
    f = D["flux_equals_Q"]
    assert abs(f["Q_minus_2_3"]) < 1e-6 and abs(f["pull"]) < 1


def test_conditional_delta_and_quarks():
    c = D["conditional_delta"]
    assert abs(c["minus_2_9"]) < 1e-6 and c["z_global"] > 4.5
    q = D["quarks_lattice"]
    assert abs(q["down_Q"]["median"] - 2 / 3) > 0.05 and abs(q["up_Q"]["median"] - 2 / 3) > 0.05


def test_watcher_pulls():
    sys.path.insert(0, os.path.join(ROOT, "analysis"))
    import tau_mass_watch as w
    p = w.pulls(1776.93, 0.09)
    assert -0.5 < p["Koide Q = 2/3"] < -0.4
