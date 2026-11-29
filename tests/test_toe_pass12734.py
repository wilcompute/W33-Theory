"""Pass 12734: Koide triangle-with-flux checks."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "explore_pass12734_round.json")))


def test_koide_and_flux_within_one_sigma():
    p = D["precision"]["rows"]["PDG 2024"]
    assert abs(p["pull"]) < 1 and abs(D["triangle"]["pull_2_9"]) < 1
    assert abs(D["triangle"]["B2"] - 2) < 1e-4


def test_two_rules_agree_on_tau_mass_to_few_keV():
    t = D["two_rules"]
    assert abs(t["split_MeV"]) < 0.01 and 1776.95 < t["m_tau_from_Q"] < 1776.98


def test_running_masses_break_koide_far_beyond_pole_precision():
    r = D["radiative"]
    assert r["ratio_to_precision"] > 100 and abs(r["Q_msbar_MZ_alpha0"] - 2 / 3) > 5e-4


def test_lookelsewhere_and_neutrinos():
    assert D["look_elsewhere"]["z_global"] < 3 < D["joint"]["z_joint_global"]
    nu = D["neutrinos"]["NO -++"]
    assert 0.058 < nu["sum"] < 0.061 and nu["m"][0] < 1e-3
