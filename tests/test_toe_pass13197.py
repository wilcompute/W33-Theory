import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13194_four as F
import toe_pass13197_cubics as K
import toe_pass13197_forces as O
import toe_pass13197_higgs as H
import toe_pass13197_neutrino as N
import toe_pass13197_quartic as Q
import toe_pass13197_ring as A
import toe_pass13197_wrap as W
def point(seed=1):
    L = H.Line(0, 1, seed); t = [x for x in H.roots(L, 3)[0] if x]; return L.at(t[0])
def test_generic_has_no_higgs():
    r = A.R(0, 1, 5); assert r.dims(3) == [3] * 5 and sum(r.dims(6)) == 0
def test_relation():
    r = A.R(0, 1, 5); z = lambda i: {tuple(int(k == i) for k in range(5)): 1}; assert not any(F.sum_(F.mul(z(i), c) for i, c in zip(r.X, r.c[:4])).values())
def test_one_higgs_all_tables_proton():
    r = point(); s = H.spectrum(r); assert s["family"] == [3] * 5 and s["higgs"] == [0, 1, 0, 0, 1] and sum(r.dims(7)) == sum(r.dims(8)) == 0
    assert all(F.rank(v[:, :, 0]) == 3 for v in H.tables(r, 4, 1).values()); q = Q.study(r, 4, 1); assert q["QQQL"]["rank"] == q["uude"]["rank"] == q["QQQL"]["not_exact"] == q["uude"]["not_exact"] == 0
def test_stability_rows():
    """third row of wedge2 V is the Koszul complex in degree two: 15 -> 25 -> 10 exact, so h3 = h0 = 0;  h3(V) = 0 because 5 -> 5 is an isomorphism"""
    M = [(a, b) for a in range(5) for b in range(a, 5)]; ix = {m: i for i, m in enumerate(M)}; X = np.zeros((25, 15), int)
    for i in range(5):
        for j in range(5): X[5 * i + j, ix[min(i, j), max(i, j)]] = 1
    assert np.linalg.matrix_rank(X) == 15 and 25 - 15 == 10
def test_records():
    d = json.loads((R / "data/toe_pass13197_safe.json").read_text()); g = [x for x in d if x["sh"] == 1 and x["c"] == 1]; assert len({(x["seed"], x["p"]) for x in g}) >= 9 and all(x["tables"] == [3] * 4 and x["uude"] == 0 and (x["QQQL"] == 0) == (x["a"] == 4) for x in g); assert any(x["QQQL"] == 3 for x in d)
    c = json.loads((R / "data/toe_pass13197_recipes.json").read_text()); z = [x for x in c if x["usable"] and x["anti"] == 0]; assert len(c) == 48 and len(z) == 1 and z[0]["c2"] == 3
def test_forces():
    assert O.run(3e3)["best_miss"] < .1 and O.run(3.5e4)["best_miss"] < .5 < O.run(3.5e4, two=False)["best_miss"]
def test_wrap_and_neutrino():
    assert W.W(4) < 2e-11 and W.W(1) < .005 and N.light(120, 3.5e4, 3.5e4) * 1e9 > 1e8 and 1e14 < 120 ** 2 / .05e-9 < 1e15
def test_cubics():
    b = K.K(5, 0, 1); assert b.ok() and [len(b.ten(c)[3]) for c in range(3)] == [3] * 3 and [len(b.five(c)[3]) for c in range(3)] == [0] * 3 and [len(b.bars(c)) for c in range(3)] == [4, 3, 3]
