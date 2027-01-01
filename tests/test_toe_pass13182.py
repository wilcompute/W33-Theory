"""Pass 13182: one small circle chooses three SU(3), one family charge, strengths with heavy partners, given volume, curved walls."""
import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13182_twist as T
import toe_pass13182_unify as U
J = lambda n: json.loads((R / "data" / f"toe_pass13182_{n}.json").read_text())
def test_weights_and_slope():
    assert len(T.W27) == 27 and len(T.ROOT) == 72; t = np.random.default_rng(3).normal(size=6); c, a = np.exp(1j * T.W27 @ t).sum(), 6 + np.cos(T.ROOT @ t).sum(); assert abs(6 + np.cos(0 * T.ROOT @ t).sum() - 78) < 1e-12
    G = 2 * (T.ROOT @ T.ROOT.T) / (T.ROOT ** 2).sum(1); assert abs(G - np.round(G)).max() < 1e-9 and set(np.round(G).astype(int).ravel()) == {-2, -1, 0, 1, 2}
    Q = T.ROOT @ T.W27.T * 2 / (T.ROOT ** 2).sum(1)[:, None]; assert set(np.round(Q).astype(int).ravel()) == {-1, 0, 1}
    e, g = T.V(t, 8., 4., 1, -1); h = 1e-6; n = [(T.V(t + h * v, 8., 4., 1, -1)[0] - T.V(t - h * v, 8., 4., 1, -1)[0]) / 2 / h for v in np.eye(6)]; assert np.allclose(g, n, rtol=1e-5)
def test_order_three_turn():
    f = [r for r in J("twist")["scan"] if r["forces"] == 24]; assert f and all(r["tr27"] < 1e-5 and abs(r["tr78"] + 3) < 1e-6 for r in f)
def test_bound(): o = J("twist"); assert abs(o["smallest_tr78_search"] + 3) < 1e-9 and o["smallest_tr78_random"] > -3
def test_threshold():
    for r in J("twist")["scan"]:
        if r["fund"] == 0 and r["sA"] == 1: assert r["forces"] == (24 if r["adj"] > r["dim"] - 2 else 78), r
        if r["fund"] == 0 and r["sA"] == -1: assert r["forces"] == 78
def test_few_27s():
    f = lambda a: max(r["fund"] for r in J("twist")["scan"] if r["dim"] == 5 and r["adj"] == a and r["forces"] == 24); assert (f(4), f(8), f(16)) == (1, 4, 12)
def test_charge():
    o = J("charge"); assert all(np.allclose(v["with_charge"], v["staircase_put_in"], atol=1e-4) for v in o["shares"].values()); assert np.allclose(o["charge_two"], [7 / 9, 2 / 9, 0], atol=1e-4); assert o["mass_step"]["4"]["0.5"] < 1 / 16 < o["mass_step"]["3"]["0.5"]
def test_strengths():
    o = J("unify"); assert o["allowed"] == [] and 1e17 < o["left_colour_meet_GeV"] < 1.1e17 and o["at_first_height"]["right_needed"] < 36; r = next(x for x in o["copies"] if x["copies"] == {"Q": 2, "D": 2})
    L, m = np.log(r["meet"]), np.log(r["mass"]); v = U.inv(L, {}) - (2 * np.array([2 / 15, 2, 4 / 3]) + 2 * np.array([4 / 15, 0, 2 / 3])) / 2 / np.pi * (L - m); assert np.ptp(v) < 1e-6 and all(x["proton_years"] > 2.4e34 for x in o["copies"])
def test_volume(): o = J("volume"); assert all(v < 0 for v in o["residual_over_critical_if_world_ends_at"].values()) and o["0.5"]["eta"] > 1e4 and 1e15 < o["0.5"]["step_scale_GeV"] < 1e16
def test_walls():
    o = J("ball"); assert abs(o["slope_check"][0] / o["slope_check"][1] - 1) < 1e-5; assert all(z["end"]["mirror"] == 0 and z["end"]["total"] < .1 for z in o["runs"] if z["shape"] == "ball") and all(12 < z["end"]["total"] < 12.5 for z in o["runs"] if z["shape"] == "slab")
    b = [z for z in J("barrier") if z["turned"] == 0]; w = lambda l, g: [z["end"] for z in b if z["length"] == l and z["links"] == g]
    assert max(w(8, "E6") + w(8, "SU3")) < .006 and len(w(16, "SU3")) == 2 and all(abs(e / 8 - .1064) < 5e-4 for e in w(16, "SU3")) and max(w(16, "E6")) < .31
