"""Pass 12918 (Claude track): asymptotic safety predicts lambda(M_Pl) ~ 0, the measured M_t gives a zero below M_Pl."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _d():
    return json.load(open(os.path.join(ROOT, "data", "toe_pass12918_round.json")))


def test_lambda_at_planck():
    r = {(x["Mt"], x["alpha_s"]): x for x in _d()["rows"]}
    assert -0.013 < r[(172.8, 0.118)]["lam_MPl"] < -0.010 and abs(r[(171.0, 0.118)]["lam_MPl"]) < 0.001


def test_as_fixed_point_tiny():
    d = _d()
    assert all(abs(v) < 1e-3 for x in d["rows"] for v in x["lam_star"].values()) and "cannot set mu0" in d["verdict"]
