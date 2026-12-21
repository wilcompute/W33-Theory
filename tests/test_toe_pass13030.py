"""Pass 13030: clock-orbit refit, circulant S, massless top partner excluded."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(p): return json.load(open(os.path.join(ROOT, p)))
def test_pass13030():
    r = load("research/flavour_check/clock_refit.json"); assert dict(r["profile"])[0.25] < 3
    assert all(c > 50 for f, c in r["light_top_partner"])
    assert min(c for x, c in load("research/flavour_check/clock_refit2.json")) > 1e4
    c = load("data/toe_pass13030_circulant.json"); assert c["residual"] < 1e-10 and abs(c["cancellation"]) < 0.01 and 2e-3 < c["delta"] < 4e-3
