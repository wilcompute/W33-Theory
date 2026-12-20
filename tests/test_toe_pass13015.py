import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13015_{n}.json")))
def test_formula_against_so10():
    """exact light neutrino mass for one family from explicit 16, 45 matrices with different singlet and triplet masses"""
    import toe_pass13014_nu as N
    for b in (-.3, .2, .5):
        r = N.ratio(b); MU, MQ, MT = 1 + b, 1 - b / 4, 1 - 1.5 * b; cu = 1 / MU + 1 / MQ; assert abs(r[0] * cu - abs(.5 / MT + 1 / (4 / 3 * MU + 2 * MT))) < 1e-9
def test_solutions(): s = load("checks")["sol"]; assert len(s) >= 4 and any(z["delta"] == 180 and 2e11 < z["vprime"] < 2e12 and z["chi2"] < .5 for z in s) and all(z["vprime"] > 5e12 for z in s if z["delta"] == 0)
def test_control_not_evidence(): c = np.array(load("nu")["control"]["arrow"]); assert (c < 3).mean() > .15
def test_vv_fails(): d = load("nu"); assert all(v[0][0] > 50 for k, v in d.items() if k.endswith("vv"))
def test_imaginary(): i = load("checks")["imag"][0]; assert abs(i[2]) < .03 and i[3] < .015
def test_unification(): u = {o["v"]: o for o in load("checks")["uni"]}; assert abs(u[9e10]["mismatch"]) < .3 and -3.5 < u[5e11]["mismatch"] < -2.3
def test_blind_mass_projector():
    import toe_pass13013_so10 as S
    S45, S54 = S.dirs(); q = (S45 @ S45).real; assert np.allclose(np.diag(q), [1] * 6 + [0] * 4) and abs((1 - 1.5 * .064) / (1 + .064) - .85) < .002
    assert np.allclose(1.8 * np.eye(10) - .8 * S54, np.diag([1] * 6 + [3] * 4))
