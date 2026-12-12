"""Pass 12922 (Claude track): highest-natural-scale conjecture for the quartic zero."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12922_conjecture.json")))


def test_required_xiN_spans_toponium_vs_direct():
    r = {(x["alpha_s"], x["Mt"]): x["xiN_needed"] for x in D["required_xiN"]}
    assert 5 < r[(0.118, 172.80)] < 20 and 0.2 < r[(0.118, 172.56)] < 0.6


def test_prediction_is_stiff_and_inside_band():
    assert 0.15 < abs(D["dMt_per_decade_xiN"]) < 0.21
    mts = [p["Mt_predicted"] for p in D["predictions"]]
    assert 172.2 < min(mts) and max(mts) < 172.95


def test_fcc_reach():
    assert 3 < D["fcc"]["factor_on_xiN"] < 6 and 1.8 < D["fcc"]["factor_on_xiN_if_theory_0p04"] < 3
