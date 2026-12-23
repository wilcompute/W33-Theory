import json, math, os, sys
import numpy as np
R = os.path.join(os.path.dirname(__file__), ".."); FC = os.path.join(R, "research", "flavour_check"); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe"), FC]
import toe_pass13106_ideas as I
load = lambda n: json.load(open(os.path.join(FC, n)))
def test_standard_model_limit():
    import independent as J
    c = J.loops(True); assert c["T"] == 3 and c["u"] == {"u": .5, "d": -1.5}   # 1/2 + 1 + 3 = 9/2
def test_separate_code():
    import rebuild as B
    o = load("u_only.json")[1][1]; r = B.compare(np.array(o["p"]), o["xu"], o["sp"], 300); assert max(abs(x) for f in "ude" for x in r[f]) < 1e-3 and r["V"] < 1e-4
def test_main_fit():
    f = [o for o in load("nome_test.json") if o["L"] == 3e16]; free = next(o for o in f if not o["fixed"]); assert abs(free["step"] - 6.270) < .005 and free["chi2"] < 3
def test_r_symmetry(): assert I.symmetries(2) == [4] and I.symmetries(2, universal=False) == []
def test_vus(): t = I.theta(); assert abs(t["singlet / K_l3"]) < .5 < 1.5 < -t["singlet / K_mu2"]
def test_ledger():
    import build; assert build.check() == []
