import json, math, os, sys
import numpy as np
R = os.path.join(os.path.dirname(__file__), ".."); FC = os.path.join(R, "research", "flavour_check"); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe"), FC]
import toe_pass13107_ideas as I, rebuild_two as B
O = {o["name"]: o for o in json.load(open(os.path.join(FC, "rebuild_two.json")))}
def test_step(): assert abs(O["one loop"]["step"] - 6.270) < .003 and abs(O["two loops"]["step"] - 2 * math.pi) < O["two loops"]["step_err"] and O["two loops 2pi"]["chi2"] - O["two loops"]["chi2"] < .5
def test_converged():
    p = O["two loops"]["p"]; a, b = B.observables(p, 1, True, 60), B.observables(p, 1, True, 240); assert np.abs(B.pulls(a[0]) - B.pulls(b[0])).max() < .15 and abs(a[1] - b[1]) < .01
def test_coefficients():
    import independent as J
    c = J.loops(); assert abs(c["higgs"]["u"] - (3 + 6 + 2.25)) < 1e-9 and c["higgs"]["d"] == 5 and c["u_U"] == {"u": 1.5, "d": -1.5} and c["u_Q"] == {"u": 1.5, "d": .5} and c["d"] == {"u": -.5, "d": .5} and c["e"] == {"u": -.375, "d": 1.}
def test_vus(): v, e = O["no theta12"]["pred"]; assert abs(math.sin(v) - .2236) < 3e-4 and .0009 < e < .0013
def test_fermat(): s = I.scan(1., .5, trials=4000); assert .01 < s["both_steps"] < .04 and s["equal"] < .05
def test_ledger():
    import build; assert build.check() == []
