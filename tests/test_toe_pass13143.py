"""Pass 13143: quick checks."""

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13143_{n}.json"))


def test_no_free_birth():
    from toe_pass13140_cell import torus
    from toe_pass13140_defect import World
    from toe_pass13143_expand import part

    q = data("expand")
    assert all(x[1] >= 4 for p in q.values() for x in p["births"].values())
    for r in q["Z"]["shrink"]:
        assert r["discomfort"] == 0 and r["start"] - r["end"] == r["free_births_after"] == r["partners"]["20"]
    for pat in ("A15", "Z"):
        W = World(torus(pat, 4)[0], 0)
        for v, nb in part(W).items():
            assert sum(len(W.e[min(v, u), max(v, u)]) == 6 for u in nb) == len(nb) - 12 < 5


def test_charge():
    from toe_pass13143_charge import blocks, floor_at

    q = data("charge_12")
    assert np.allclose(q["slope"][:4], q["theory"], rtol=0.02) and np.allclose(q["dirac_slope"][1:], q["theory"], rtol=0.01)
    B, k = blocks(), np.array([0.7, 1.9, 1.1])
    a = [floor_at(k * s, B)[2] for s in ((1, 1, 1), (1, -1, 1), (1, 1, -1), (-1, 1, 1))]
    assert np.ptp(a) < 1e-9
    m = data("matter")
    assert m["once"] < 60 and 100 < m["twice"] < 130


def test_round_world_and_heat():
    q = {x["file"]: x for x in data("shape")}
    assert q["heat_0.9"]["spread1"] < 0.01 and q["heat_1.8_cooled_1"]["discomfort_per_text"] > 3
    assert min(x["spread1"] for a, x in q.items() if a.startswith("w_")) > 0.5
    assert all(x["closed"] for x in q.values())


def test_switches():
    from toe_pass13140_cell import torus
    from toe_pass13143_count import cliques, raise_op

    S = cliques(torus("A15", 4)[0])
    Q = raise_op(S)
    assert len(S) == 4 and abs(Q @ Q).max() == 0
    c = data("count")["copies"]
    assert c["wave"] == 4 and c["with_rotations"] == 1 and c["copy_spin_squared"] == [0.75]


def test_hollow():
    s = {x["n"]: x for x in data("shells")}
    for n in (4, 5, 6):
        e = data(f"hollow_{n}")["times_radius"]
        for (a, b), k in zip(((0, 4), (4, 12), (12, 16)), ("s1/2", "p3/2", "p1/2")):
            assert abs(np.mean(e[a:b]) / s[n][k] - 1) < 0.03
        assert e[4] - e[3] > 0.5


def test_gaps():
    for pat, bound in (("A15", True), ("Z", False)):
        r = next(x for x in data(f"gaps_{pat}")["two"] if x["N"] == 8 and x["t"] == 0.1)
        assert (r["alike"][0] < r["free"] - 0.5) == bound
