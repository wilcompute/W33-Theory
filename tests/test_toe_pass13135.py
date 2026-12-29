"""Pass 13135: quick checks."""

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13135_{n}.json"))


def test_turn():
    from toe_pass13135_turn import counts, matrices

    assert max(abs(a - b) for a, b in matrices(3)) < 1e-6
    r = counts(300, 1.0, 1000, 2)
    assert abs(r["mean"] - r["true"]) < 0.003 and r["spread"] < 0.02


def test_copied_spin():
    r = data("spin_500_7000_1")["copied"]
    v = [x[1] for x in r["by_speed"] if x[3] > 100]
    assert r["corr"] > 0.6 and len(v) == 2 and abs(v[0] - v[1]) < 0.01


def test_solids():
    from toe_pass13135_three import grow

    assert [(len(L), op) for L, op, _ in (grow(0, 500, 0, n) for n in (3, 4, 5))] == [(5, 0), (8, 0), (120, 0)]
    L, _, _ = grow(0, 500, 0, 5)
    assert all(len(a) == 12 for a in L)


def test_price():
    q = data("price")
    m = lambda c, b: [r["share"][1] for r in q if (r["cost"], r["care"]) == (c, b)]
    assert min(m(0.2, 0)) > 0.85 and max(m(1, 0)) < 0.02 and min(m(1, 1.0)) > 0.98
    lead = [int(np.argmax(r["share"])) + 1 for r in data("parents")]
    assert 1 not in lead and sum(k > 2 for k in lead) >= 8


def test_memory():
    q = [r for r in data("memory")["runs"] if r["kind"] == "zipf"]
    for c in (0.02, 0.01, 0.005):
        e = [np.mean(r["m"][-15:]) for r in q if r["cost"] == c]
        assert max(e) - min(e) < 5


def test_judge():
    from toe_pass13135_judge import run

    a, b = run(1, 1, 0.2, 0.001, 1600, 3), run(2, 21, 0.2, 0.001, 1600, 3)
    assert a[600:800].mean() > 0.95 and a[-200:].mean() < 0.05 and b[600:800].mean() > 0.95 and b[-200:].mean() > 0.95
