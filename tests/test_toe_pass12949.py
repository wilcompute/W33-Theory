"""Pass 12949 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12949_round.json")))


def test_threshold_tightened():
    t = D["threshold"]
    assert t["delta_each"] < 0.006 and abs(t["Mt_central"] - 172.71) < 0.3 and t["Mt_range"][1] - t["Mt_range"][0] < 0.5


def test_unification_and_lookelsewhere():
    u = D["unification"]
    assert 5e15 < u["M23"] < 5e16 and abs(u["alpha1_mismatch"]) > 2 and abs(u["Mt_pred_g_at_M23"] - 172.7) < 0.3
    p = D["lookelsewhere"]["published"]
    assert p["finite SU(5) 8/5"]["Mt_pred"] is not None and p["parallel Spin(8) 7/8"]["Mt_pred"] is None


def test_bottom_tau_fails():
    assert D["bottom_tau"]["yb_over_ytau_MX"] < 0.85
