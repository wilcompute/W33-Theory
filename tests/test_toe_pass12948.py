"""Pass 12948 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12948_round.json")))


def test_zee_wolfenstein_excluded():
    assert D["zee_wolfenstein"]["NO"]["chi2_min"] > 100 and D["zee_wolfenstein"]["IO"]["chi2_min"] > 100


def test_spin8_fails_fut_works():
    assert all(v["Mt_pred"] is None for v in D["finite_closure"].values())
    r = D["fut_robustness"]["range"]
    assert 171.9 < r[0] < r[1] < 173.6
    c = D["fut_robustness"]["cases"]["a_s 0.118, thr 1.0, g2"]
    assert abs(c - 172.71) < 0.3


def test_lookelsewhere_and_cones():
    assert 0.01 < D["fut_lookelsewhere"]["P_random_c"] < 0.05
    assert D["crystal_speeds"]["c_L_over_c_T"] > 1.5
