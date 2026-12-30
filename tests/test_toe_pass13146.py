"""Pass 13146: quick checks."""

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13146_{n}.json"))


def test_no_far_bend():
    q = data("bend")
    for w in ("-2", "1"):
        s = np.sqrt((np.array(q[w]["curvature_err"][:8]) ** 2).sum())
        assert abs(q[w]["total"][7]) < 2 * s and abs(q[w]["texts"][6]) < 2 * q[w]["texts_err"][6]


def test_total_curvature_counts():
    from itertools import combinations

    from toe_pass13140_cell import torus

    T, X, A = torus("Z", 4)
    c = {}
    for t in T:
        for p in combinations(map(int, t), 2):
            c[p] = c.get(p, 0) + 1
    th = np.arccos(1 / 3)
    assert abs(sum(2 * np.pi - v * th for v in c.values()) - (2 * np.pi * (len(X) + len(T)) - 6 * th * len(T))) < 1e-6


def test_atom():
    q = data("core")
    ex = [q["point"][k][i] for k, i in (("s1/2", 0), ("p1/2", 0), ("s1/2", 1), ("p3/2", 0), ("p1/2", 1), ("d3/2", 0))]
    r = np.array(q["mean"]) / ex - 1
    assert (np.diff(q["mean"]) > 0).all() and (np.diff(ex) > 0).all()
    assert abs(r[[1, 3, 4, 5]]).max() < 0.005 and r[0] > 0.03


def test_memory_fades():
    q = [x for x in data("memory") if x["seed"] == 5880]
    assert min(x["difference"] for x in q if x["rounds"] == 1000) > 2 * max(x["difference"] for x in q if x["rounds"] == 250)


def test_neutral():
    q = data("charge")
    assert [x["gaps"] for x in q] == [0, 1, 2]
    assert all(x["charge_most"] < 1e-12 for x in q) and q[1]["control_most"] > 1e-3


def test_eight():
    from toe_pass13146_far import majorana

    g = majorana(8)
    assert all(np.allclose(g[a] @ g[b] + g[b] @ g[a], 2 * (a == b) * np.eye(16)) for a in range(8) for b in range(8))
    assert dict(map(tuple, ((n, c[0]) for n, c in data("far")["toy"]))) == {2: 2, 4: 2, 6: 2, 8: 1, 10: 2}
