import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13010_{n}.json")))
def test_fraction_and_washout():
    import toe_pass13010_rates as R
    assert abs(R.fraction() - 15 / 26) < 1e-9
    a = R.kappa(.0106, 2.9e15, 1e17, True, False); b = R.kappa(.0106, 2.9e15, 5e15, False, False); assert abs(a / b - 1) < .05 and .025 < a < .04 and R.kappa(.0505, 6e14, 1e17, True, True) < .1 * R.kappa(.0505, 6e14, 1e17, True, False)
def test_real_mixing_gives_nothing():
    import toe_pass13010_rates as R
    U = np.linalg.qr(np.random.default_rng(1).normal(size=(3, 3)))[0].astype(complex); assert abs(R.final(U, (1, -1, 1), np.array([.005, .01, .05]), 1., 1e17)[0]) < 1e-25
def test_rates(): r = load("rates"); assert 1 < r["1.0,5e+15"]["max_a"] < 1.5 and r["0.7,5e+15"]["max_a"] < .5 and r["1.0,5e+15"]["median"] < .5
def test_dilution(): d = load("dilution"); assert all(d[k]["dilution"] > 40 and d[k]["ymin"] < d[k]["ymax"] for k in ("0.0061", "0.0106", "0.0505")) and d["five_mediators_error"] < 1e-12
def test_top_link(): d = load("dilution"); assert 172.0 < d["best masses"]["Mt45"] < d["best masses"]["Mt54"] < 172.2 and d["m1 = 6 meV"]["Mt54"] < 172
def test_mediator(): assert load("mediator")["None"][0][0] > 500
def test_direction(): assert all(.1 < v[1] < .9 for v in load("direction").values())
