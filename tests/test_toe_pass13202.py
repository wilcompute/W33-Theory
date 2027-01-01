import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13200_class as C
import toe_pass13200_slope as Z
import toe_pass13202_fields as D
import toe_pass13202_histories as H
import toe_pass13202_joint as L
import toe_pass13202_sextic as B
import toe_pass13202_special as E
import toe_pass13202_tangent as A
J = lambda n: json.loads((R / ("data/toe_pass13202_%s.json" % n)).read_text())
def test_one_direction():
    """unused seeds; and the derivative against a true finite step along the direction that gives charm"""
    for s in (11, 12): x = A.report(*A.setup(s, C.FIVE)); assert (x["directions"], x["parameters"], x["joint"], x["charm_without_neutrino"]) == (27, 28, 1, 0)
def test_known_class_is_found():
    """the search must find the class of pass 13201 from its sextic, and class N must appear when the demand on charm is dropped"""
    T, o = B.scan(1); sup = [T.index(m) for m in ((0, 2, 4, 0), (1, 0, 0, 5), (1, 0, 5, 0))]; i = sum(1 << k for k in sup); assert o[i, 2] == 2 and o[i, (-3 + 1) % 5] == 1
    r, n = D.test(1, 4, 1, T, sup, np.random.default_rng(3)); assert D.tables(r, 1, 4) == [2, 1, 1, 0, 2]
    g = np.nonzero((o.max(1) <= 3) & (o[:, 2] == 1) & (o[:, 3] == 0))[0]; rng = np.random.default_rng(4); hit = set()
    for i in g:
        x = D.test(1, 4, 1, T, [k for k in range(len(T)) if i >> k & 1], rng)
        if not isinstance(x, str): hit.add(tuple(D.tables(x[0], 1, 4)[:4]))
    assert (1, 0, 3, 3) in hit
def test_search_results():
    f, s = J("fields"), J("special"); assert sum(v["tried"] for v in f.values()) == 3615 and [(k, x["tables"]) for k, v in f.items() for x in v["ok"]] == [("(1, 4, 1)", [2, 1, 1, 0, 2])]
    assert sum(v["seen"] for v in s.values()) == sum(v["total"] for v in s.values()) == 12104 and sum(len(v["ok"]) for v in s.values()) == 1
def test_root_solver():
    rng = np.random.default_rng(1); T, I = B.blocks(1); k = 2; v = rng.integers(1, D.P, len(T)); t = int(I[k][0, 0]); z = E.roots(v.copy(), I[k], t)
    for x in z or []: v[t] = x; assert D.F.rank(v[I[k]]) < 4
def test_joint():
    c, u, l = L.draw(np.random.default_rng(1), 2000, 0., 1.2, 1.5); assert c.max() < 1e-10; c2, _, l2 = L.draw(np.random.default_rng(1), 2000, .8, 1.2, 1.5); assert np.median(c2) > 1e-3 and np.median(l2) > 10 * np.median(l)
def test_one_scale(): o = J("onescale"); assert o["higgs"]["(172.5, 1.2)"] > 1e9 > 1e5 > o["higgs"]["(172.5, 50.0)"] and o["forces"][3]["best_miss"] > 1.5 and set(o["bottom"]["tables"]) == {"[1, 0, 3, 3]", "[1, 0, 1, 1]"}
def test_neutrinos_fail(): o = J("neutrino"); assert o["result"][1][0] < .05 < o["data"]["ratio"] and o["result"][2][2] < .05 and o["ratio_within_2"][0] < o["ratio_within_2"][1]
def test_histories():
    g = np.random.default_rng(8); f, h, n = H.walk(4, g.integers(0, 4, 240)); r, hr, n2 = H.walk(4, [t % 4 for t in range(240)]); assert max(n, n2) < 1e-4 and f[20:].max() < .5 * r[20:].max() and f[0::2].max() == 0
