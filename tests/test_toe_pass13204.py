import json, os, sys

import numpy as np
import pytest

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "analysis"))
J = lambda k: json.load(open(os.path.join(R, "data", "toe_pass13204_%s.json" % k)))


@pytest.fixture(autouse=True)
def place(monkeypatch):
    monkeypatch.chdir(os.path.join(R, "analysis"))


def test_slow_decay_tables():
    d = [x for x in J("slow") if x["support"] in (16960, 16967)]
    assert len(d) == 3
    assert all(x["QQQL_rank"] == 0 and x["QQQHd"] == 3 and x["uude_rank"] == 1 and x["uude_massless_d"] == 0 for x in d)


def test_matter_avoids_one_direction():
    fam = set(range(16960, 16968)) | set(range(16992, 17000))
    assert {x["support"] for x in J("mix") if x["all_matter"]} >= fam


def test_neutrino_rank():
    assert all(x["leptons"] == 3 for x in J("nu"))


def test_charm_power_is_one():
    import toe_pass13204_charm as C

    a, b = [C.up((1 / k, 1, 1 / k, 1, 1, 1, 1), 3)[0] for k in (300, 3000)]
    assert abs(a / b - 10) < 0.05
    x = C.up((1, 1, 1, 1, 1, 1, 1), 3)[0]
    assert abs(C.up((1, 50, 1, 50, 1, 1, 50), 3)[0] - x) < 1e-9


def test_knob_orders_masses_at_a_price():
    t = {(r["knob"], r["k"]): r for r in J("fit")["table"] if not r["flat"]}
    assert t["A", 30]["loglike"] > t["A", 1]["loglike"] + 20
    assert max(abs(z) for z in t["A", 30]["z"].values()) < 2.2
    assert t["B", 100]["median"]["mutau"] > 0.3
    low = {r["k"]: r["low"][1] for r in J("light") if r["knob"] == "all"}
    assert low[100] < 1e-3 * low[1]


def test_full_member_is_whole():
    d = {x["support"]: x for x in J("closure")}
    assert d[16999]["smooth_ok"] and all(d[16999]["free"]) and d[16999]["field_ok"]
    assert not d[39]["field_ok"]
