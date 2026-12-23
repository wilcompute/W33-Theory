import json, os, sys
import numpy as np
R = os.path.join(os.path.dirname(__file__), ".."); FC = os.path.join(R, "research", "flavour_check"); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe"), FC]
import toe_pass13108_points as P, toe_pass13108_quintic as Q, toe_pass13108_onegeometry as G, two_loop_yukawa as T
D = lambda n: json.load(open(os.path.join(R, "data", f"toe_pass13108_{n}.json")))
def test_orbits_exact_tensor():
    c = P.residue(Q.COEF); y = np.array([sum(w * l[i] * l[j] * l[k] for w, l, _ in c) for i in range(3) for j in range(3) for k in range(3)]); x = Q.tensor(Q.EXACT).ravel(); t = np.vdot(x, y) / (x @ x); assert np.linalg.norm(y - t * x) < 1e-9 * np.linalg.norm(y)
def test_orbits_random(): n, e, _ = P.compare(np.random.default_rng(3).normal(size=(3, 6))); assert n == 3 and e < 1e-9
def test_all(): assert len(D("points")["points"]) == 21 and all(p["orbits"] == 3 and p["error"] < 1e-12 for p in D("points")["points"])
def test_integrals():
    q = D("quintic"); assert all(abs(abs(complex(*r)) - 1) < .02 for r, e in zip(q["ratios"], q["ratio_err"]) if e < .1) and sum(e < .1 for e in q["ratio_err"]) == 7
    for o in q["runs"]: assert 17 < o["kappa"][0] < 26 and .55 < o["kappa"][1] < .75 and .28 < o["kappa"][2] < .4
def test_sm(): s = T.sm; assert abs(s(1, 0) + 12) < 1e-9 and abs(s(1, 0, 1) - s(1, 0) - 36) < 1e-9 and abs(s(1, 0, 0, 1) - s(1, 0) - 225 / 16) < 1e-9
def test_fit(): o = {f["name"]: f for f in json.load(open(os.path.join(FC, "two_loop_yukawa.json")))["fits"]}; assert abs(o["two loops + Yukawa"]["step"] - 6.2755) < .002 and o["2pi"]["chi2"] < 3.2
def test_koszul_and_slope():
    assert G.koszul(1) == [0] * 4 and G.koszul(2) == [0, 3, 3, 0]; g = G.GEO["P2"]; t = G.slope(np.array([[1, -1, 0]]), G.tens(g), 3); assert abs(t[0] / t[1] - 1) < 1e-3 and G.slope(np.array([[1, 0, 0]]), G.tens(g), 3) is None
def test_ledger():
    import build; assert build.check() == []
