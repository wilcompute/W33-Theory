"""Pass 12737: single-rule follow-ups."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "explore_pass12737_round.json")))


def test_residual_is_underdetermined():
    r = D["residual"]
    assert -1.1e-5 < r["relative_miss"] < -0.9e-5 and len(r["within_20pct"]) >= 2


def test_no_go_extrema_only_at_pi():
    for k in ("tr H^3", "tr H^4", "det H"):
        assert D["no_go"]["scan"][k]["stationary_Phi"] == [3.142]
    assert D["no_go"]["scan"]["tr H^2"]["constant"]


def test_single_rule_neutrinos():
    n = D["neutrinos_single_rule"]
    assert n["n"] == 1 and n["solutions"][0]["order"] == "NO"
    lo, hi = n["sum_band_eV"]
    assert 0.069 < lo < hi < 0.072 and lo > n["DESI_LCDM"]


def test_muon_prediction():
    m = D["muon_prediction"]
    assert abs(m["pull"]) < 1 and m["sigma_at_10keV"] < 0.001
