"""Pass 13183: special points, sets of 27 on the circle, size of the circle, given volume, flat height field."""
import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13183_points as P
import toe_pass13183_size as S
import toe_pass13182_unify as U
J = lambda n: json.loads((R / "data" / f"toe_pass13183_{n}.json").read_text())
def test_rotation():
    assert len(P.E8) == 240 and np.allclose(P.E8 @ P.E8.T, np.round(P.E8 @ P.E8.T)); assert np.allclose(np.linalg.matrix_power(P.w, 3), np.eye(8)) and (abs(P.E8 @ P.w.T - P.E8).max(1) < 1e-9).sum() == 6
    t = np.random.default_rng(2).normal(size=6); h = 1e-6; g = [(P.V(t + h * v)[0] - P.V(t - h * v)[0]) / 2 / h for v in np.eye(6)]; assert np.allclose(P.V(t)[1], g, rtol=1e-4, atol=1e-3)
def test_turn_classes():
    c = J("points")["commuting"]; n = {}
    for z in c["list"]: n[z["tr248"]] = n.get(z["tr248"], 0) + z["number"]
    assert n == {248: 1, 77: 240, 14: 2160, 5: 2240, -4: 1920} and c["P_forces"] == 86 and c["per_family"] == [27, 27, 27]
def test_three_su3_gives_one_family():
    z = [r for r in J("points")["commuting"]["list"] if r["E6_part"] == 24]; assert len(z) == 2 and all(sum(r["matter_per_family"]) == 27 for r in z)
def test_free_minimum(): m = J("points")["moved"]; assert (m["forces"], m["matter"]) == (22, 17) and np.allclose(m["traces"], -8) and J("points")["circle_E8"]["forces"] == 120
def test_two_sets():
    o = J("light"); e = {(r["adjoint"], r["sets"]): r["forces"] for r in o["energy"]}; assert e[3, 2] == e[4, 2] == e[4, 3] == 24 and e[2, 2] == 22 and e[3, 3] == 22
    d = np.array([.4, 2, 2]) / 2 / np.pi; L = np.log(o["meet"])
    for n, m in o["mass"].items(): assert np.ptp(U.A - U.B / 2 / np.pi * (L - np.log(U.MZ)) - int(n) * d * (L - np.log(m))) < 1e-3
    assert o["mass"]["1"] < 1 < 8e7 < o["mass"]["2"] < 8.4e7
def test_size():
    for r in J("size"): assert r["minima"] and not any(m["three_SU3"] for m in r["minima"]) and all(m["size_times_mass"] > r["turn_changes_at"][0] for m in r["minima"])
    assert all(S.c(200., 0, a, 0, 1) > 0 > S.c(200., 0, a, 0, 0) for a in (4, 12))
def test_flat(): o = J("flat"); assert abs(np.subtract(*o["exchange_check"])) < 1e-12 and max(map(abs, o["lowest"])) < 1e-12 and np.allclose(o["P_J_at_lowest"], [1 / 3, 2 / 3])
def test_start(): o = J("start"); assert 20 < o["lambda_over_seen"] < 23 and o["weight_exponent_upper_phase"] > 1e11
