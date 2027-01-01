import json, os, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13193_curved as C
import toe_pass13193_mirror as M
import toe_pass13193_third as T
J = lambda n: json.loads((R / "data" / f"toe_pass13193_{n}.json").read_text())
def test_clifford():
    for i in range(10):
        for j in range(10): assert np.allclose(M.G[i] @ M.G[j] + M.G[j] @ M.G[i], 2 * (i == j) * M.ETA[i] * np.eye(32))
    f = M.forms(); assert not [k for k, v in f.items() if len(k[1]) == 1 and v[0] > 1e-9 and v[1]] and [k for k, v in f.items() if k[1] == (4, 8, 9) and v[0] > 1e-9 and v[1]]
def test_mirror_does_not_forbid():                                        # explicit: the reflection of 4 and 9 maps the form 489 to itself, and J' commutes with it
    S = M.G[4] @ M.G[9]; X = M.G[4] @ M.G[8] @ M.G[9]; Si = np.linalg.inv(S); assert np.allclose(S @ X @ Si, X); Rt = M.G[8] @ M.G[9]; assert np.allclose(Rt @ X, X @ Rt); assert [4, 8, 9] in J("mirror")["left"]
def test_sizes():
    k = [max(z["loop_number"]) for z in J("mirror")["size"]]; assert 0 < min(k) and max(k) < 2e-3; d = J("door"); assert min(r["miss"] for r in d["loop"] if r["scale"] <= 1) > 5 and min(r["miss"] for r in d["flux"]) > 1.5
def test_points_and_orbits():
    S = C.points(); assert len(S) == 15 and max(np.linalg.norm(y @ C.f(z)) for z, y in S) < 1e-9; c = J("curved"); assert c["ranks"] == [3] * 5 and c["residues"] == 1 and set(c["orbit_sizes"]) == {5}; assert any(t[1] == 12 and t[2] for t in c["turns"]) and min(t[0] for t in c["turns"]) == 16
def test_two_heights_one_pair():
    assert T.light(1., 1.) == [1, 1] and T.light(1., 0.) == [2, 2] and all(T.light(*x)[0] == T.light(*x)[1] for x in ((.3, 2.), (0., 1.), (1., 1., .5, 0.))); a, b, c = T.tables(); assert a < 1e-12 and b < 1e-12 and abs(c - 1) < 1e-12
def test_strengths():
    S = J("third")["strengths"]; assert all((s["working"] > 0) == (s["susy"] == "True" and s["twin"].startswith("twin above")) for s in S); v = T.miss(2e16, 1e3, 2e16, 1e17); assert np.ptp(v) < 2        # usual supersymmetric meeting
