import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13188_fold as F
import toe_pass13188_turns as T
J = lambda n: json.loads((R / "data" / f"toe_pass13188_{n}.json").read_text())
def test_all_turns():
    t, ph = T.turns(); assert len(t) == 6560 and np.allclose(np.cos(T.E8 @ t[7]), np.cos(2 * np.pi * ph[7] / 3)); f = J("fold")["turns_of_E8"]; assert {k: v["number"] for k, v in f.items()} == {"-4.0": 1920, "5.0": 2240, "14.0": 2160, "77.0": 240}
def test_whole_ten(): o = [z for z in J("turns") if z["rule"] == "whole"]; assert len(o) == 4 and all(z["forces"] == 10 and z["energy"] <= z["best_random"] + 1e-12 for z in o)
def test_no_rule_gives_quarks_only(): assert not any(z["forces"] == 12 and sorted(zip(z["light"], z["touched"]))[-1] == (9, 3) and sum(z["light"]) == 9 for z in J("turns"))
def test_better_than_before(): # 13187 found 8 forces in the whole E8; the same point has higher energy than the exact scan
    o = J("turns")[0]; assert o["order3"] or o["energy"] <= o["best_random"]
def test_rule(): o = J("rule"); assert o["agree_table"] == o["table"] == 18 and all(z["right"] == z["predicted"] for z in o["new"]) and len(o["new"]) == 10
def test_spins():
    assert np.allclose(F.spins((0, 0, 0)), (8, 8)) and np.allclose(F.spins((1 / 3, 1 / 3, -2 / 3)), (-1, -1)) and np.allclose(F.spins((2 / 3, 0, 0)), (5, -4)); c = J("fold")["folds"]["one plane"]; assert c["P trace 5"]["coefficient"] < 0 < c["P trace -4"]["coefficient"]
    L = 1.; s = np.logspace(0, 6, 200001); I = np.trapezoid(1 / s / (4 * np.pi * s) ** 2, s); assert abs(c["P trace 5"]["coefficient"] + .5 * 2 / 9 * 45 * I) < 1e-5
def test_low(): o = J("low"); assert o["M5_from_that_size"] < 3.12e17 and .5 < o["largest_second_rate"]["0.01"] < 3
