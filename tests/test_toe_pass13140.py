"""Pass 13140: quick checks."""

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13140_{n}.json"))


def test_closed():
    q = [x for x in data("closed") if x["how"] == "closed"]
    assert {x["n"] for x in q} == {5880, 6600, 12360}
    for x in q:
        assert x["euler"] == 0 and x["sphere"] and x["symmetry"] == x["symmetry_candidates"] == 14400
        c = x["centres"]
        assert (c["pairs"], c["trios"], c["families"], c["per_pair"]) == (720, 1200, 600, [5])


def test_sphere_checker_control():
    from itertools import combinations

    from toe_pass13140_cell import torus
    from toe_pass13140_closed import sphere

    assert sphere(list(combinations(range(5), 4)))  # smallest three-sphere
    assert not sphere(torus("A15", 3)[0])  # a torus must fail


def test_defects():
    R = data("defect")
    f = lambda k: [x["least"] for x in R if x["kind"] == k]
    assert f("flips") == [0] * 8 and f("extra") == [11] * 8 and max(f("gap")) <= 6
    m = data("meet")
    assert min(x["least"] for x in m if x["kind"] == "extra+gap") == 9
    assert min(x["least"] for x in m if x["kind"] == "two extras") == 10


def test_spin():
    from toe_pass13140_spin import speeds

    a, b, b2, c = speeds("A15", u=(1, 2, 3))
    assert abs(a - 3**0.5 / 2) < 1e-4 and abs(b - 0.31839) < 1e-4 and abs(b - b2) < 1e-4 and abs(c - 0.18905) < 1e-4
    for r in data("spin")["field"]:
        e = np.array(r["spin"])
        if r["weights"] == "tuned":
            assert (e[: 4 * r["flux"]] < 0.0025).all() and (e[4 * r["flux"] :] > 0.85).all() and r["no_spin"][0] > 0.98
    err = []
    for r in data("spin_atom")["atom"]:
        e = np.array(r["levels"]).reshape(-1, 4)[:5]
        err.append(np.abs(e - np.array(r["dirac"])[:5, None]).max())
    assert err[0] < 0.004 and err[2] < 0.002 and err[0] > err[1] > err[2]


def test_speed_and_portions():
    from toe_pass13140_portions import glow, ladder

    assert all(x["even"] < 1e-6 < x["random"] for x in data("speed"))
    assert np.allclose(ladder(6), [(n + 1) * (1 - n / 6) for n in range(6)])
    assert abs(glow(0.5) - 1 / (np.exp(0.5) - 1)) < 1e-6
