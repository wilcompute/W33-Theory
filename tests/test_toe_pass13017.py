import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13017_{n}.json")))
def test_two_loop_traces():
    import toe_pass13017_theta as T
    rng = np.random.default_rng(5); e = np.eye(3); M1, M2 = T.herm(rng), T.herm(rng); assert max(abs(v) for v in T.traces(M1, M2, .6 * e, .01 * e, rng).values()) < 1e-12
    assert max(abs(v) for v in T.traces(M1, M2, .6 * T.herm(rng), .01 * T.herm(rng), rng).values()) > 1e-3
def test_theta_bound(): b = load("theta")["bound"]; assert b["theta_max"] < 1.2e-10 and b["theta_typ"] < 1e-13 and load("theta")["J_full"] * b["loop"] > 1e-8
def test_terms(): t = {r[0]: r for r in load("terms")["terms"]}; assert t["a a^T"][4] < .003 and t["|a| symmetric"][4] < .03 and t["i[Sa]x"][4] > 10 and abs(t["a a^T"][1] - t["[a]x^2"][1]) < 1e-3
def test_joint(): v = load("joint"); assert len(v) == 400 and sum(x < 5 for x in v) == 2
def test_washin():
    import toe_pass13017_washin as W
    assert abs(W.coefficient() + .3) < 1e-9; o = load("washin"); assert all(z["works"] for z in o["solutions"].values()) and 5e-10 < o["needed_e_charge_over_s"] < 1.2e-9 and all(z["T_WR"] < z["vprime"] for z in o["survive"].values())
