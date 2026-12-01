"""Pass 12751."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12751_round.json")))


def test_qutrit_513_code():
    h = R["happy_qutrit"]
    assert h["isometry_err"] < 1e-12 and h["max_dep_2_erasures"] < 1e-12 and h["min_dep_3_erasures"] > 1e-3


def test_greedy_curve_monotone():
    c = [x["P_centre_recovered"] for x in R["happy_qutrit"]["greedy_curve"]]
    assert all(a >= b - 0.01 for a, b in zip(c, c[1:])) and c[0] > 0.99


def test_mpp_never_tangent_at_planck():
    assert all(r["beta_lambda_MPl"] > 5e-4 for r in R["multiple_point"]["rows"] if r["beta_lambda_MPl"] is not None)


def test_kerr_approaches_m_omega():
    for row in R["kerr"]["rows"]:
        last = row["modes"][-1]["re"]
        assert abs(last - row["mOmegaH"]) < 0.03 and abs(last - row["TH_ln3"]) > 0.1
