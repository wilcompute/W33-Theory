import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13187_parent as P
import toe_pass13192_balance as Z
import toe_pass13192_mix as X
import toe_pass13192_partner as Q
J = lambda n: json.loads((R / "data" / f"toe_pass13192_{n}.json").read_text())
def test_partner_symmetry():
    H, err, n, t, k = Q.charge(); assert err < 1e-9 and n == 8 and abs(H @ P.A1 - 1) < 1e-9 and abs(H @ P.A2 - 1) < 1e-9; a, b = Q.odd(t, k); assert a < 1e-9 and b > 1       # E8 is its own mirror; matter of one handedness alone would not cancel
def test_heights_have_no_cubic():                                          # no third root closes two equal or the two different heights to zero in E6 x labels
    assert not any(np.allclose(a * P.A1 + (3 - a) * P.A2, 0) for a in range(4)) and abs(P.A1 @ P.A2) < 1e-9
def test_count_without_twist_agrees():
    import toe_pass13191_full as A
    z = next(z for z in J("partner")["twist"] if z["d"] == 0 and z["f"] == .1); w, iR = Q.count(z, 1e17); _, _, i2 = A.count(z["t"], .4, 1e17, 1e16, 1., 1e16, 2, True); v = A.count(z["t"], .4, 1e17, 1e16, 1e-9 * i2, 1e16); assert abs(iR / i2 - 1) < 1e-9 and np.allclose(w, v, atol=1e-6)
def test_twist_and_own():
    assert all(r["miss"] > .5 for r in J("partner")["count"]); O = J("own"); g = [(r["h"], z["d"]) for z in O if z["x"] == .4 for r in z["rows"] if r["miss"] < .5 and .025 < r["neutrino"] < .1]; assert 1 <= len(g) < 8 and all(1.5e16 < h < 1.9e16 for h, d in g); assert all(z["light"] != [0, 0, 9] for z in O if z["d"] >= .08)
def test_corner():
    c = Z.corner(); assert all(z["u"] <= 0 for z in c) and [z for z in c if z["u"] == 0] and all(z["q"] == 0 for z in c if z["u"] == 0); assert abs(Z.grading()[1] - 3) < 1e-9
    assert all(s["forces"] == 24 and s["turn"] == 26 for z in J("balance")["contact"] for s in z["states"])
def test_table():
    N = X.table((1, -1, 0), 0, 5, -1., -1.); assert np.allclose(N, N.T) and N[2, 2] == 0 and N[0, 1] == 0 and N[0, 0] == -2 and N[0, 2] == -1; b = J("mix"); assert min(v[0] for v in b["best"].values()) > 1.2 and b["free"][0] < .5
