import json, os, sys

import numpy as np
import pytest

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "analysis"))
J = lambda k: json.load(open(os.path.join(R, "data", "toe_pass13205_%s.json" % k)))


@pytest.fixture(autouse=True)
def place(monkeypatch):
    monkeypatch.chdir(os.path.join(R, "analysis"))


def test_fast_engine_keeps_the_old_numbers():
    import toe_pass13205_fast as Q

    x = Q.one((1, 1, 1, 30, 30, 30, 30), 2)
    old = [x for x in json.load(open("../data/toe_pass13204_fit.json"))["samples"]]
    assert abs(x["ct"] - 0.0062310) < 1e-6 and abs(x["mutau"] - 0.28318) < 1e-4
    assert x["span"] < 1e-8 and x["res"] < 1e-12 and old


def test_two_knobs_order_masses_and_keep_partners_heavy():
    c = {(x["p"], x["q"]): x["median"] for x in J("two")["cells"]}
    a, b = c[1, 1], c[30, 100]
    assert a["mutau"] > 0.3 and b["mutau"] < 0.03 and b["ct"] < 0.01 and 0.4 < b["btau"] < 1.2
    assert b["colour"] > 0.3 * a["colour"]
    assert c[1000, 30]["colour"] > 0.3 * a["colour"]


def test_one_member_fits_all():
    import toe_pass13205_evolve as V

    b = J("evolve")[0]
    x = V.one(np.array(b["power"]), np.array(b["dice"]))
    assert abs(x["mutau"] / b["mutau"] - 1) < 1e-3 and x["bars"] == [4, 3]
    assert 10 ** V.worst(x) < 3 and x["colour"] > 5e-4


def test_limit_is_healthy_and_charm_goes():
    d = {(x["p"], x["q"]): x["median"] for x in J("limit")}
    assert d[1, 1e6]["ct"] < 1e-6
    for k in ("field", "smooth", "free", "colour"):
        assert d[1, 1e6][k] > 0.3 * d[1, 1][k]


def test_points_lie_on_the_space():
    import toe_pass13205_ruler as G

    s, r = G.Q.member((1,) * 7, 5)
    z, w, ok = G.points(s.p, 40, np.random.default_rng(1))
    assert ok == 1.0 and len(z) == 360 and (w > 0).all()


def test_forces_and_charges():
    import toe_pass13205_split as S

    assert abs(S.gap(2e3, 1e7)[1]) < 0.3
    assert S.life(10, 2e3, 1e7) > 5.9e33 > S.life(10, 2e3, 1e5)
    c = J("charges")
    assert c["p"]["rank"] == 4 and c["q: the five others small"]["rank"] == 1
