"""Pass 12943 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12943_round.json")))


def test_nu():
    assert abs(D["nu_likelihood"]["bayes_up"] - 0.0642) < 1e-3 and 1.0 < D["nu_BF_m1zero_vs_free"] < 3.0
    assert D["nu_forecast"]["sep_m1_0p03"] > 3 and D["nu_forecast"]["sep_m1_0p01"] < 1.5


def test_look_elsewhere_and_relics():
    assert 0.3 < D["look_elsewhere"]["P_coincidence"] < 0.7
    assert D["heavy_quarks"]["lifetime_s"] < 1.0


def test_tables():
    T = json.load(open(os.path.join(ROOT, "data", "toe_pass12943_tables.json")))
    assert len(T["predictions"]) >= 10 and set(T["structural"]) >= {"A (field theory)", "B' (dark dimension)", "C-DM"}
