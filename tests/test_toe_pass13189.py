import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13189_label as B
import toe_pass13189_merge as M
import toe_pass13189_orbit as O
import toe_pass13189_proof as P
J = lambda n: json.loads((R / "data" / f"toe_pass13189_{n}.json").read_text())
def test_cell():
    C, m = P.corners(); assert sorted(m) == [1, 1, 2, 2, 2, 3] and all((P.R @ c >= -1e-9).sum() >= 36 and (P.R @ c).max() < 2 * np.pi + 1e-9 for c in C)
    vol = abs(np.linalg.det(C[1:])) / 720; assert abs(vol * 51840 / ((2 * np.pi) ** 6 * np.sqrt(3)) - 1) < 1e-9   # cell x symmetries = torus of all turns
def test_bound_is_below():                                                # the certificate must fail where the rule fails: q = 1.1 u has a lower turn
    c = P.coef(1., 1.1); C, m = P.corners(); t0 = C[1 + int(np.argmax(m))]; assert P.best(c, 25).fun < P.V(t0, c) - .05; s = P.part((C, 1., 1.1, 20000)); assert not s[1]
def test_certificates(): o = J("proof"); assert {z["q"] for z in o["certificates"] if z["proved"]} >= {0., .5, .9, 1.} and 1.019 < o["threshold_q_over_u"] < 1.021
def test_curvature(): o = J("proof"); assert np.allclose(o["curvature_q"][:4], -5 / 6, atol=1e-4) and np.allclose(o["curvature_q"][4:], 4 / 3, atol=1e-4) and np.allclose(o["curvature_u"], 1, atol=1e-4)
def test_index(): un = B.HH & (abs(np.exp(1j * B.F.ROOT @ np.array([z for z in J("orbit") if z["x"] == .4][0]["best"][0]["t"])) - 1) < .05); f, r = B.index(un); assert un.sum() == 8 and np.allclose(f.sum(0), 3) and np.allclose(r.sum(0), 12)
def test_orbit(): o = J("orbit"); g = [z["best"][0] for z in o if .385 < z["x"] < .425]; assert len(g) == 12 and all(c["forces"] == 12 and c["light"] == [0, 0, 9] and c["touched"][2] == 3 for c in g); assert all(z["best"][0]["forces"] == 8 for z in o if z["x"] < .385)
def test_merge(): x = np.random.default_rng(3).normal(size=324); e = np.random.default_rng(4).normal(size=324); assert abs((M.total(x + 1e-5 * e, 2, .3, True) - M.total(x - 1e-5 * e, 2, .3, True)) / 2e-5 - M.grad(x, 2, .3, True) @ e) < 1e-6; o = J("merge"); assert o[0]["energy"] < 1e-6 and o[0]["merging"] > .33
def test_strength_miss(): o = J("rescue")["scan"]; assert min(z["miss"] for z in o if z["miss"]) > 2
