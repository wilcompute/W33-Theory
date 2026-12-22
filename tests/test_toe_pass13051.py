"""Pass 13051: delta prediction, flux p, Hermitian no-go, radion slopes."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13051():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13051.json")))
    p = d["delta_prediction"]; assert abs(p["eps"] - 3.59e-3) < 5e-5 and 1.2 < p["ratio_to_bound"] < 1.45
    assert 100 < d["flux_triple"]["p_for_eps"] < 250
    h = d["hermitian"]; assert h["one triplet (0,0,1)"][0] < 2 and h["D D^+ between (0,0,1) and (1,1,2)"][0] > 10
    assert d["DDdag_needed"]["ratio_to_bound"] > 20
    assert min(d["runaway"]["slopes"].values()) > 1.414
