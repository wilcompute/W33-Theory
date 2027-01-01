import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13187_parent as P
import toe_pass13187_ratio as A
import toe_pass13187_second as S
import toe_pass13187_two as T
J = lambda n: json.loads((R / "data" / f"toe_pass13187_{n}.json").read_text())
def test_ratio(): o = A.parent(); assert o["roots"] == 240 and o["closed"] and o["mismatches"] == 0 and A.drift(1., -36) < A.drift(1., 0) < 1.1834 < A.drift(1., 12)
def test_flow_closed(): o = J("ratio"); assert o["second_derivative_check"] < 1e-5 and A.beta(np.array([.1, .2, .3]), 2)[1] < 1e-9 and all(z[2] < .1 for v in o["flow_alone"].values() for z in v)
def test_one_field_flow(): # singlet only, no cubic: 16 pi^2 beta = (2N + 8) a^2 for N = 54 real fields, V = a (phi* phi)^2 -> 4(N+8)/2
    assert abs(A.beta(np.array([1., 0, 0]), 1, g2=0.)[0].sum() - 4 * (54 + 8) / 2) < 1e-6
def test_parent():
    h = P.E8[:0]; o = J("parent"); assert all(z["forces"] == 80 and abs(z["trace"] + 4) < 1e-6 for z in o["free"]) and o["whole"][5]["forces_E6"] == 24 and o["whole"][5]["light_per_family"] == [9, 9, 9] and abs(P.A1 @ P.A2) < 1e-9
    assert set(np.round(P.CO * 9, 6)) <= set(np.round([(7 * a + 2 * b) / 2 for a in (0, 1, 2) for b in (0, 1, 2)], 6))
def test_decay(): o = J("decay"); w = o["windows"]["4"]; assert w[-1][0] < 1e-3 and o["yields"]["y_to_avoid"] < 1e-5 < w[-1][0] and o["lives"]["6"] < 1 < o["lives"]["7"]
def test_second(): e = S.C["eta"]; H = S.largest(e); assert abs(S.room(e, H) - 8) < 1e-9 and 5e9 < H < 9e9 and S.C["H_GeV"] / H > 1e4
def test_two(): o = J("two"); assert o["best"] < 1e-6 and o["without_second"] > 400 and np.allclose(T.obs(np.array(o["example"])), o["wanted"], atol=1e-5) and o["sensitivity"]["smallest"] > 50
