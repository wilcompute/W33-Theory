import json, os, sys

import numpy as np
import pytest

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "analysis"))
J = lambda k: json.load(open(os.path.join(R, "data", "toe_pass13207_%s.json" % k)))


@pytest.fixture(autouse=True)
def place(monkeypatch):
    monkeypatch.chdir(os.path.join(R, "analysis"))


def test_only_the_higgs_does_not_lift():
    import toe_pass13207_who as W

    x = W.run(np.zeros(7), np.random.default_rng(11).normal(size=800))  # a member not used in the pass
    assert x["lifted"] == 3 and x["leptons_in_lifted"] > 1 - 1e-9 and x["higgs_in_lifted"] < 1e-9
    assert max(x["udd"], x["QdL"], x["LLe"]) < 1e-9


def test_points_or_line_decides():
    o = J("whole")
    assert len(o) == 61
    assert not [x for x in o if x["tear"] == "points" and x["coupled"]]
    assert all(x["coupled"] for x in o if x["tear"] == "line") and sum(x["tear"] == "line" for x in o) == 5
    assert all(x["lifts"] and x["tear"] == "points" for x in o if x["group"] == "safe")
    assert sum(not x["lifts"] for x in o if x["group"] == "others") == 32


def test_tear_recomputed():
    import toe_pass13207_whole as W

    d = {x["support"]: x["F"] for x in json.load(open("../data/toe_pass13203_down.json"))["rows"]}
    s = lambda k: ["".join(map(str, m)) for m in d[k]]
    assert [W.missing(s(16960), 5, k) for k in (4, 5, 6)] == [9, 9, 9]
    assert [W.missing(s(73841), 5, k) for k in (4, 5, 6)] == [11, 12, 13]


def test_sum_over_lines():
    for k in (1, 2):
        x = J("lines_%d" % k)
        assert 1040 <= x["lines"] <= 1053
        assert max(x["deg"][str(n)] for n in range(7)) < 1e-3 and min(x["deg"]["7"], x["deg"]["8"]) > 1e-2


def test_line_equations():
    import toe_pass13206_complex as C
    import toe_pass13207_lines as L

    s = C.member(np.zeros(7), np.random.default_rng(1).normal(size=800))
    c = np.stack([L.coef(f) for f in s.p])
    r = np.random.default_rng(0)
    B = r.normal(size=(1, 2, 4)) + 1j * r.normal(size=(1, 2, 4))
    F, D = L.system(c, B)
    h = 1e-6 * r.normal(size=(1, 2, 4))
    G, _ = L.system(c, B + h)
    assert np.abs(G - F - np.einsum("nij,nj->ni", D, h.reshape(1, 8))).max() < 1e-8


def test_one_source_and_fit():
    o = J("onesource")
    a = {(x["tb"], x["e"]): x for x in o}
    assert a[1.3, 2e-5]["new4"] > 0.15 and a[1.3, 0]["new4"] == 0 and a[1.3, 2e-4]["new4"] < 0.01
    import toe_pass13207_fit as F

    b = J("fit")[0]
    t = [np.array(a) + 1j * np.array(c) for a, c in b["tables"]]  # stored: the lepton basis is a free choice
    q, _ = F.one(t, np.array(b["x"][:54]), b["e"], b["tanb"])
    assert np.abs(np.log10(q)).max() < np.log10(1.5) and 0.7 < b["meansquare"] < 1.3


def test_lengths_along_the_field():
    for k in (3, 4):
        x = J("fibre_%d" % k)
        assert max(x["zero"]) < 0.06
        r = x["rows"][2]
        assert 0.001 < r["ct"] < 0.01 and 0.02 < r["Vcb"] < 0.08 and 0.7 < r["btau"] < 1.3


def test_force_gap_closes():
    import toe_pass13207_gap as G

    assert abs(G.gap(1e7, 2e3, 1.0)[2] + 0.332) < 0.01
    p = G.predicted(1e7, 2e3)
    assert 2.7 < p < 3.3 and abs(G.gap(1e7, 2e3, p)[2]) < 0.1


def test_even_flux():
    r = J("even_3_4")
    assert sum(x["exact"] for x in r) == 35 and not [x for x in r if x["exact"] and (x["string_danger"] or x["tree_danger"])]
    for x in r[:20]:
        k, t = np.array(x["k"]), x["t"]
        s = [sum(t[a] * t[b] for a in range(4) for b in range(a) if i not in (a, b)) for i in range(4)]
        assert np.abs(k @ s).max() < 1e-5 and (k.sum(0) == 0).all()
