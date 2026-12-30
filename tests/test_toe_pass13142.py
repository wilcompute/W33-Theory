"""Pass 13142: quick checks."""

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13142_{n}.json"))


def test_census():
    q = data("census")
    assert q["total_K3up"]["fast"] > 5 * q["total_K3up"]["flat"] and q["fewest_rules"]["flat"] == 12 and q["fewest_rules"]["fast"] == 10
    assert q["radius"]["flat"][0] > q["radius"]["fast"][2]


def test_reach():
    for x in data("reach"):
        p = np.array(x["potential"])
        assert p[3] / p[1] > 0.25 if x["kind"] == "flat" else p[3] / p[1] < 0.1


def test_push():
    a, b, c = data("push")
    assert a["charges"] == [1, -1] and a["acc"][0] > 0.02 and b["acc"][0] < -0.02
    for x in (a, b):
        assert abs(sum(x["acc"])) < 2e-4 and 0.75 < x["acc"][0] / x["push"] < 0.9
        assert max(x["gauss"]) < 1e-5 and abs(np.subtract(*x["energy"])) < 1e-3
    assert max(map(abs, c["acc"])) < 3e-4


def test_chance_not_round():
    q = data("shape")
    assert all(x["closed"] and x["spread1"] > 0.4 for x in q) and max(x["n"] for x in q) == 3997


def test_free_removal():
    from toe_pass13142_flight import gap_costs

    assert {v[0]: v[1] for v in gap_costs("Z").values()} == {12: 4, 15: 4, 14: 0}
    assert {v[0]: v[1] for v in gap_costs("A15").values()} == {12: 5, 14: 4}
    s = np.array(data("flight")["Z"]["spread"])
    f = s[1:] / s[:-1]
    assert (f[:, 1] > 1.95).all() and np.allclose(f[:, 2], 2**0.5, atol=0.02)


def test_clock():
    for g in data("clock")["groups"]:
        assert (max(g["spread"]) < 1e-9) == g["abelian"]
