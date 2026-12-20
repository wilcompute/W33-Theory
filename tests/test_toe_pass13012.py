import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13012_{n}.json")))
def test_partner_doublets_excluded(): assert all(o["M_heaviest"] > 20 * o["V_n1_alpha1"] for o in load("embed")["running"])
def test_singlet_E_only_in_120(): r = load("embed")["reps"]; assert [k for k in r if "(0, 0, 1.0)" in json.dumps(r[k]["singlets"]).replace("np.int64(", "").replace("np.float64(", "").replace("), ", ", ").replace("))", ")")] == ["120"]
def test_sm_lepton_leg():
    import toe_pass13012_rest as R
    l, v = R.legs("E", False, 0.001, 1.); assert abs(l + v + 1.5) < 1e-4
    l, v = R.legs("doublet", False, 1., 1.); assert abs(l - 1.5) < 1e-9 and abs(v) < 1e-9
def test_statistics():
    r = load("real"); assert r["10"]["forms"] == r["45"]["forms"] == 1 and r["45"]["asymmetry"] < 1e-9 and r["one real copy: symmetric part"] == 0 and r["pair: symmetric, rank"][1] == 40 and r["load 0.55"][0] < r["load 0.55"][1]
def test_arrow_vanishes_for_random_vector():
    a = np.random.default_rng(3).normal(size=3); A = np.array([[0, a[2], -a[1]], [-a[2], 0, a[0]], [a[1], -a[0], 0]]); M = np.kron(A, np.eye(45)); assert np.allclose(M + M.T, 0)
def test_doublet_fit(): d = {(o["L"], o["xn"], o["ratio"]): o["chi2"] for o in load("doublet")}; assert d[3e16, .6, 1.1] < 5 and d[3e16, .6, 1.] > 40
def test_quark_doublet_mixing_no_help(): assert min(o["chi2"] for o in load("cq")) > 35
def test_lepto_closed(): l = load("rest")["lepto"]; assert 1.1 < l["1.0,1.0"] < 1.3 and l["0.7,1.3"] < .1 and l["0.5,1.0"] < .05
def test_wall(): w = load("rest")["wall"]; assert abs(w["0.0001"][0] / 1e-2 - 1.107) < .01
