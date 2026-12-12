"""Pass 12921 (Claude track): joint high-SUSY-scale + TeV top partner."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_yprime_band():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12921_joint.json")))
    ys = [r["y_prime"] for r in d["rows"] if r["y_prime"] is not None and r["log10_mS"] >= 11]
    assert len(ys) == 8 and 0.34 < min(ys) < max(ys) < 0.45


def test_gauge_shift_nonuniversal():
    s = json.load(open(os.path.join(ROOT, "data", "toe_pass12921_joint.json")))["gauge_shift_alpha_inv"]
    assert abs(s[1] - s[2]) < 1e-9 and abs(s[0] - s[1]) > 3
