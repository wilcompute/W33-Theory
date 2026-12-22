import json, math, os, sys
import numpy as np
R = os.path.join(os.path.dirname(__file__), ".."); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe")]
import toe_pass13100_vacuum as V, toe_pass13100_ideas as I
J = lambda *p: json.load(open(os.path.join(R, *p)))
def test_quintic_coupling(): assert abs(np.mean([V.quintic(s, 2000) for s in range(3)]) - 1.5553) < .06
def test_couplings():
    Z = np.load(V.D("toe_pass13100_couplings.npz")); assert all(.7 < abs(Z[k]).max() < .95 for k in ("kq", "kl", "k3"))
    G = np.array(J("data", "toe_pass13100_norm.json")["GL"]) @ [1, 1j]; assert np.linalg.eigvalsh(G).min() > 0
def test_universal_cascade():
    import toe_pass13100_scan as S
    o = S.run(0); l = [x for x, _ in o][:3]; assert abs(l[0] - 10.8) < .3 and max(np.diff(l)) < 1.5 and [h for _, h in o][:3] == [5, 2, 0]; assert S.run(0, .5) == []
def test_scan(): d = J("data", "toe_pass13100_scan.json"); assert d["vev_total_above_12"] > .08 and d["partner_match_20pct"] == 0 and d["partner_two_steps"] < .03
def test_slopes(): s = I.slopes(6); assert s["points"] > 50 and s["max_distance_to_integer"] < 1e-3
def test_fibre(): f = I.fibre(); assert f["2P = O, y_P = 0"]["1/2"] == dict(D=1, Dc=1, doublets=0) and f["generic"]["1/2"] == dict(D=0, Dc=0, doublets=0)
def test_ledger():
    import build; assert build.check() == []
