import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13018_{n}.json")))
def test_angular_average():
    import toe_pass13018_theta as T
    a, b = np.array([.3, 1., 2.]), np.array([1., 1.1, .2]); assert np.abs(T.closed(a, b, .7) - T.ang(a, b, .7, 4000)).max() < 1e-12
def test_theta_zero_for_equal_partners_and_for_parity():
    import toe_pass13018_theta as T
    from toe_pass13017_theta import fitted
    S, MD, xu, xd, v = fitted("1e12"); assert abs(T.theta(S, MD, xu, v, 1., .4, n=80)[0]) < 1e-22 and abs(T.theta(S, MD, xu, v, .25, 1e-4, n=80)[0]) < 1e-22 and abs(T.theta(S, MD, xu, v, .25, 1., n=80)[0]) > 1e-13
    assert load("theta")["max"] < 1e-11
def test_one_loop_check_of_unification():
    """analytic one-loop change of the alpha_2 = alpha_3 scale when D drops out: d ln M_U/d ln M_D = b_D/(b3 - b2) sign and size"""
    p = [z for z in load("dark10") if z["a3"] == .118 and z["Mt"] == 172.6][0]["scan"]; a, b = p[3], p[6]; s = (math.log(b[3]) - math.log(a[3])) / (math.log(b[0]) - math.log(a[0])); assert -.35 < s < -.1
def test_strip(): s = load("strip"); c = s["central"]["0.118"]; assert 172.5 < c[0] <= c[1] < 172.7 and s["central"]["0.1171"] is None and 4e11 < c[4] < 7e11
def test_gamma_budget(): g = json.load(open(os.path.join(ROOT, "research", "flavour_check", "gamma_power.json"))); assert max(g["parts"], key=g["parts"].get) == "V_ub" and g["power"]["today"]["excl3"] < .05
def test_s4_assignment():
    import toe_pass13018_s4 as S
    r = S.check(); assert r["order"] == 24 and max(r["sym"], r["anti_sigma"], r["S"]) < 1e-12 and min(r["anti_plain"], r["sym_sigma"]) > .1
