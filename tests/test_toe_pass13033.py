"""Pass 13033: Abrikosov ground state on the three-flux hexagonal torus; vortex coupling rank; r_Q fit."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(p): return json.load(open(os.path.join(ROOT, p)))
def test_abrikosov():
    d = load("data/toe_pass13033_abrikosov.json")
    assert abs(d["beta_min"] - 1.1596) < 1e-3 and min(d["beta_rows"].values()) > 1.5
    s = d["coupling_profile_singular_values"]; assert abs(s[0] - 1) < 1e-6 and abs(s[1] - 1) < 1e-4 and s[2] < 1e-6
def test_rq():
    r = load("research/flavour_check/rq_fit.json"); assert max(x["chi2"] for x in r) < 4 and max(x["gamma"] for x in r) - min(x["gamma"] for x in r) < 0.2
