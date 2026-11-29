"""Pass 12735: lepton-triangle follow-ups."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "explore_pass12735_round.json")))


def test_blind_calibration_has_no_hits():
    b = D["blind"]
    assert b["n"] == 13 and b["hits_Q"] == 0 and b["hits_delta"] == 0


def test_zero_mode_detuning_matches_electron():
    z = D["zero_mode"]
    assert 0.95 < z["linearised_ratio"] < 1.02 and abs(z["delta_zero_mode"] - 0.261799) < 1e-5


def test_sumino_limits_tev_scale():
    l = D["sumino"]["limits_GeV"]
    assert 500 < l["MACS"] < 3000 and l["MACE_goal"] > l["MACS"]


def test_neutrino_mbb_below_ton_scale_reach():
    lo, hi = D["neutrino_tests"]["m_bb_range"]
    assert 1e-3 < lo < hi < 4.7e-3


def test_tau_precision_needed():
    assert D["tau_precision"]["pull_by_sigma"]["0.01"] > 3
