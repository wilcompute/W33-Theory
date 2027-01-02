import json, os, sys

import numpy as np
import pytest

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "analysis"))
J = lambda k: json.load(open(os.path.join(R, "data", "toe_pass13206_%s.json" % k)))


@pytest.fixture(autouse=True)
def place(monkeypatch):
    monkeypatch.chdir(os.path.join(R, "analysis"))


def test_complex_engine_keeps_the_real_numbers_and_ignores_a_common_phase():
    import toe_pass13206_complex as C

    b = json.load(open("../data/toe_pass13205_evolve.json"))[0]
    u, g = np.array(b["power"]), np.concatenate([b["dice"], np.zeros(400)])
    x = C.one(u, g)
    assert all(abs(x[k] / b[k] - 1) < 1e-6 for k in ("ct", "sb", "mutau", "Vus")) and x["J"] == 0
    assert x["Vtd"] < 1e-5  # the number that 13205 did not test
    c = g[:400] * np.exp(0.7j)
    y = C.one(u, np.concatenate([c.real, c.imag]))
    assert abs(y["J"]) < 1e-12 and abs(y["ct"] / x["ct"] - 1) < 1e-6


def test_second_knob_kills_vtd_twice_as_fast_as_charm():
    r = {(x["p"], x["q"]): x for x in J("vtd")["rows"]}
    a, b = r[1, 10], r[1, 1000]
    f = lambda k: np.log10(a[k] / b[k]) / 2
    assert abs(f("ct") - 1) < 0.05 and abs(f("Vtd") - 2) < 0.05 and abs(f("J") - 2) < 0.1


def test_member_with_complex_numbers():
    import toe_pass13206_complex as C

    b = J("evolve")[0]
    x = C.one(np.array(b["power"]), np.array(b["dice"]))
    assert abs(x["Vtd"] / b["x"]["Vtd"] - 1) < 1e-3 and x["bars"] == [4, 3]
    assert abs(x["J"]) > 1e-5 and x["Vtd"] > 1e-3 and x["colour"] > 5e-4


def test_small_source_and_its_price():
    import toe_pass13206_price as P
    import toe_pass13206_source as S

    t = {(x["rank"], x["ed"]): x for x in J("source") if "rank" in x}
    assert t[3, 0.002]["all9"] > 0.4 and t[3, 0.0001]["all9"] < 0.01 and t[3, 0]["all9"] == 0
    assert P.charge(5, 0, 1) == 0 and P.charge(4, 1, 0) == 0 and P.charge(5, 0, 0) == 5
    assert P.scalar(2e-3, 0.01) > 1e10
    assert S.TG["db"] == 9e-4


def test_no_small_term_gives_first_family_masses():
    r = J("first")
    assert len(r) == 17 and not [x for x in r if x["verdict"] == "mass"]


def test_two_loops():
    import toe_pass13206_twoloop as T

    assert abs(T.meet(2e3, 2e3)[2]) < 0.15 and -0.5 < T.meet(1e7, 2e3)[2] < -0.2
    assert 1.3 < T.tanb(1e7, 2e3) < 2.2 and T.tanb(1e9, 2e3) is None


def test_shape_gets_flatter_and_numbers_settle():
    s = [J("shape_%d" % k) for k in (1, 2, 3)]
    assert s[0]["sigma_start"] > 0.6 > s[0]["sigma"] > s[1]["sigma"] > s[2]["sigma"]
    assert all(abs(s[2][k] / s[1][k] - 1) < 0.05 for k in ("ct", "sb", "mutau", "Vus", "Vcb"))


def test_neutrinos():
    d = J("nu")
    assert all(x["changes"] == 33 for x in d["rows"]) and d["control"][0] > 0.2
    assert d["rows"][0]["median"]["m2m3"] < 0.17
