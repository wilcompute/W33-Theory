"""Pass 12944 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12944_round.json")))


def test_texture_vs_control():
    f = D["flavour"]
    assert f["parallel texture (lower bound saturated)"]["P_match"] < 0.01 and f["FN control [[8,6,4],[6,4,2],[4,2,0]]"]["P_match"] > 0.2


def test_rates_and_nu():
    r = D["bits_per_year"]
    assert r[0]["bits_per_year"] > r[-1]["bits_per_year"]
    assert 1.3 < D["nu_refit"]["fit_bayes"]["BF"] < 2.2 and 1.3 < D["nu_refit"]["fit_tight"]["BF"] < 2.2


def test_drift():
    assert 2 < D["derived_trials"]["ratio"] < 8 and os.path.exists(os.path.join(ROOT, "analysis", "QUARTIC_ZERO_PROGRAMME_SUMMARY.md"))
