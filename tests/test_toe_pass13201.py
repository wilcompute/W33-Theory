import json, os, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13200_class as C
import toe_pass13201_base as B
import toe_pass13201_charm as H
import toe_pass13201_delta as D
import toe_pass13201_exact as E
import toe_pass13201_ring as W
import toe_pass13201_shape as S
import toe_pass13201_sizes as K
import toe_pass13201_vtb as V
J = lambda n: json.loads((R / ("data/toe_pass13201_%s.json" % n)).read_text())
def test_charm_and_neutrinos_together():
    a, b = (H.point(9, (C.FIVE[4], C.FIVE[1]), C.FIVE[1], e) for e in (1e-2, 1e-3)); assert 8 < a["up"][0] / b["up"][0] < 12 and a["nu"][0] > a["up"][0]
    c = H.point(9, (C.FIVE[0], C.FIVE[1]), C.FIVE[1], 1e-2); assert c["up"][0] < 1e-10 and c["nu"][0] < 1e-10
def test_rank_trade():
    d = J("ranks"); t = {tuple(json.loads(k)[:2]) for k in d["S"]}; assert d["n"] > 3000 and (2, 1) in t and (3, 1) not in t and (2, 0) not in t and (3, 0) not in t
def test_charm_class():
    x = E.exact(51); assert x["smooth"] and x["higgs"] == [0, 1, 0, 0, 1] and x["stable"] == (5, 20) and x["tables"] == [2, 1, 1, 0] and x["QQQL_by_heavy"]["one"] == 0 < x["QQQL_by_heavy"]["two"]
def test_wrong_partner():
    for s in (90, 91, 92): assert V.vtb(s, S.Z3, {t: .004 for t in K.PAIR2})[0] < 1e-9 and V.vtb(s, C.FIVE, {C.SMALL: .03})[0] > .9
def test_coloured_partner_price():
    r = np.median([D.size(s, .1)["beta"] / D.size(s, 1)["beta"] for s in range(90, 100)]); assert 2 < r < 9; assert D.size(5, .1)["residual"] < 1e-9
def test_zeros_on_axes(): assert B.axes(C.FIVE, 52)[0] == [0, 0, 0, 4] and B.axes(S.Z3, 52)[0] == [0, 0, 3, 3] and B.axes([], 52)[0] == [0, 0, 0, 1]; assert len(J("base2")["by_zeros"]) == 9
def test_ring():
    assert np.allclose(W.walk(4, 240, turn=2), W.walk(2, 240)); assert W.walk(3, 240)[0::2].max() == 0
def test_seesaw():
    m = E.mnu(1e-2, 1e6, 1e3); assert abs(m[0] / ((1e-2 * 174) ** 2 * 1e3 / (.7 * 1e6) ** 2) - 1) < .01
