"""Pass 12920 (Claude track): cross-track checks of the parallel SUSY window and proton lifetime."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _d():
    return json.load(open(os.path.join(ROOT, "data", "toe_pass12920_review.json")))


def test_susy_window_needs_large_mixing():
    r = {(x["Mt"], x["log10_mS"]): x for x in _d()["susy_window"]["rows"]}
    assert r[(172.8, 10)]["lam_SM"] > 0 and r[(172.8, 11)]["lam_SM"] < 0
    assert all(r[(m, l)]["x_min"] > 12 for m in (172.8, 172.56) for l in (11, 12, 13, 14))


def test_proton_convention():
    p = _d()["proton"]
    assert abs(p["ratio_theirs_over_NathFP"] - 2.0) < 1e-9 and 2.8 < p["ratio_theirs_over_lattice"] < 3.8 and p["tau_rescaled"] > 3e35
