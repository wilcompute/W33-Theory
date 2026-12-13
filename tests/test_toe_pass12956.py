"""Pass 12956 (Claude track): three-centre texture fair null."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n):
    return json.load(open(os.path.join(ROOT, "data", n)))

def test_fair_null_below_fn():
    d = load("toe_pass12956_three_center_fair_null.json")
    assert d["same_order"]["P_all7"] < 0.05 and d["parallel_as_published_shared_eps"]["P_all7"] < 0.01

def test_conditional_mixing_quantised():
    d = load("toe_pass12956_three_center_conditional.json")
    assert d["same_order"]["P_all7"] < 0.05 and d["same_order"]["Vus_median"] < 0.06
    assert d["independent_order"]["Vcb_median"] > 0.2

def test_no_ordering_reaches_fn():
    d = load("toe_pass12956_ordering_scan.json")
    assert max(v["P_all7"] for v in d.values()) < 0.05
