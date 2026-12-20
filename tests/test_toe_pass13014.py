import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13014_{n}.json")))
def test_neutrino_relation():
    import toe_pass13014_nu as N
    r = N.ratio(0.); assert abs(r[0] - .4) < 1e-9 and abs(r[1] - .625) < 1e-9
def test_joint_fit():
    f = load("joint_fit"); assert min(o["chi2"] for o in f) < 2.6 and max(o["chi2"] for o in f) < 6
    c = [o for o in load("joint_free") if o["q"][9] == "c"]; assert all(abs(o["extra"][0] - 3) < .04 and o["extra_err"][0] < .03 for o in c)
    b = [o["chi2"] for o in load("joint_free") if o["q"][4] in (2.5, 3.5)]; assert min(b) > 300
def test_up_arrow_harmless():
    f = {tuple(map(str, o["q"])): o["chi2"] for o in load("joint_fit")}
    for k, v in f.items():
        if k[7] == "1.0" and k[1] == "0.55": assert abs(v - f[k[:7] + ("0.0",) + k[8:]]) < .4
def test_scale(): o = [z for z in load("more_1e12")["fits"] if z["q"][9] == "c"]; assert all(abs(z["extra"][0] - 3) < .04 for z in o)
def test_minimal_neutrino_fails(): assert min(z["nu"]["chi2"] for z in load("more_1e12")["fits"] if z.get("nu")) > 1000 and min(r[2][0][0] for r in load("s4") if r[2]) > 1000
def test_control(): r = load("control"); assert len(r) == 800 and sum(c < 5 for c in r) == 1
def test_chance(): c = load("chance"); assert c["only3"] < .05 and c["any_c_s"] > .2 and c["rule"] < c["needed"] - .1
def test_symmetric_product():
    from toe_pass13014_s4 import dt
    M = dt(np.array([1., 2., 3.])); assert np.allclose(M, M.T) and M[0, 1] == 3 and M[0, 2] == 2 and M[1, 2] == 1 and np.allclose(np.diag(M), 0)
