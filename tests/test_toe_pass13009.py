import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(n, p=13009): return json.load(open(os.path.join(ROOT, "data", f"toe_pass{p}_{n}.json")))
def test_three_vector_identity():
    rng = np.random.default_rng(0); V = rng.normal(size=(3, 3)) * np.array([1, .04, .003])[:, None]; S = V @ V.T; w, E = np.linalg.eigh(S); c = np.cross(V[:, 0], V[:, 1]); O = E @ np.diag(w**-.5) @ E.T @ V
    assert np.allclose(O @ O.T, np.eye(3)) and np.allclose(abs(c @ (E @ np.diag(w**-.5) @ E.T @ O[:, 2])) , math.sqrt(w.prod()) * np.linalg.norm(E @ np.diag(w**-.5) @ E.T @ O[:, 2])**2)
def test_spread():
    v = load("vectors")[0]; assert v["cross product"]["spread"] < 2.3 and v["A itself"]["spread"] > 240 and 10 < v["alpha"] < 12 and abs(v["alpha_rebuilt"] - v["alpha"]) < 1e-6
def test_typical():
    t = load("typical"); p = t["three vectors"]; assert all(.3 < q < .6 for q in p["percentile"]) and p["hit13"] > 15 * t["independent log-uniform A"]["hit13"] and t["spread"]["p_exponent_half"] < .01
def test_leptogenesis():
    L = {r["x"]: r for r in load("lepto")}; assert L[1.0]["generic"][0] > 1 > L[.6]["generic"][0]
    import toe_pass13009_lepto as P
    U = np.linalg.qr(np.random.default_rng(1).normal(size=(3, 3)))[0].astype(complex); assert abs(P.eta(U, np.ones(3), np.array([.005, .01, .05]), 1.)[0]) < 1e-25   # real mixing: no asymmetry
def test_two_zero():
    r = load("nu0"); b = min((q for q in r if q[1] == 2), key=lambda q: q[0]); assert b[0] < .5 and 65 < b[8] < 69 and b[4] == "NO" and min(q[0] for q in r if q[1] == 3) > 300; c = load("nu0_control"); assert len(c) == 12 and sum(x[1] < .4 for x in c) == 4
def test_scale(): s = load("scale"); assert s["9e+10"][1][0] < 1.3254 < s["9e+10"][1][1] and s["3e+16"][1][1] < 1.1
def test_charges(): e = load("e6charges"); assert e["16: u^c, d^c, e^c Y"][0] == "3" and e["10: -, D^c, L Y"][0] == "-3/2"
