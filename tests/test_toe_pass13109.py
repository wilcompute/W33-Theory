import json, os, sys
import numpy as np
R = os.path.join(os.path.dirname(__file__), ".."); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe")]
import toe_pass13109_monads as M, toe_pass13109_candidate as C, toe_pass13109_tune as U
D = lambda n: json.load(open(os.path.join(R, "data", f"toe_pass13109_{n}.json")))
def test_points_rule(): q = M.quintic(); assert len(q) == 62 and all(x["points"] >= x["families"] for x in q) and [x["B"] for x in q if x["points"] == x["families"]] == [(1,) * 6] and any(x["points"] == 81 and x["C"] == (4,) and x["families"] == 50 for x in q)
def test_candidate_indices():
    B = np.array(C.B); c = np.array(C.C); assert (B.sum(0) - c == [2, -2, 0]).all()
    for k in range(-2, 2): assert abs(M.chi(B + k * M.M, M.g, M.T).sum() - M.chi(c + k * M.M, M.g, M.T) + 3) < 1e-9
    assert np.allclose(M.c2V(B, c), [2, 2, 20]) and not M.unstable(B, c, 5) and M.unstable(B, c, .5)
def test_sections():
    assert C.sections(C.MAP, [tuple(b) for b in C.B], C.C) == 0 and C.sections([], [(0, 0, 1)], (-1, 0, 0)) == 3   # control: sections are found when they exist
    assert C.sections(C.MAP, [tuple(int(x) for x in np.array(b) + (0, 2, -1)) for b in C.B], (2, 3, 0)) == 1
def test_formula(): K = U.const(); o = json.load(open(os.path.join(R, "data", "toe_pass13108_scan.json")))[2]; k, a = U.physical(np.array(o["coef"]), np.array(o["gram"]), K); assert np.allclose(k, o["kappa"], rtol=.1) and np.allclose(a, o["cos"], atol=1e-3)
def test_tuned(): t = D("tune"); assert min(max(b["cos"]) for b in t["tuned"]) < .1 and np.allclose(t["median"], [7.05, 2.13, 1.11], atol=.02) and len(t["ladders"]) == 9
def test_metric(): m = {o["m"]: o for o in D("metric")[:4]}; assert m[5]["hym"] < .7 * m[2]["hym"] and all(.93 < a / b < 1 for a, b in zip(m[5]["kappa"], m[2]["kappa"]))
def test_ledger():
    import build; assert build.check() == []
