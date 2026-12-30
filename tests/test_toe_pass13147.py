"""Pass 13147: quick checks."""

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13147_{n}.json"))


def test_law_of_clocks_live():
    from toe_pass13147_clock import random_floor, solve

    T, P = random_floor(700, 1.0, 5)
    r = solve(T, P, 1.0)
    assert r["flat"] < 1e-10 and r["law_of_lengths"] < 1e-8
    assert abs(r["weight_ratio"] + 2) < 1e-10 and r["weight_misfit"] < 1e-9
    assert abs(r["slope"] + 1) < 0.1


def test_newton_recorded():
    q = {r["box"]: r for r in data("clock") if r["floor"] == "A15"}
    e = [abs(q[n]["slope"] + 1) for n in (4, 6, 10)]
    assert e[0] > e[1] > e[2] and e[2] < 5e-4
    assert all(abs(r["gamma"] - 1) < 1e-5 for r in data("light"))


def test_sea_has_wrong_sign():
    for w in (1.0, 0.5):
        r = [x for x in data("sea") if x["wilson"] == w]
        assert np.polyfit([x["q"] ** 2 for x in r], [x["E2"] for x in r], 1)[0] > 0


def test_second_wish_does_not_help():
    q = {r["file"]: r["spread1"] for r in data("shape")}
    assert min(q["p_0.5_1"], q["p_0.5_2"]) > max(q["p_0_1"], q["p_0_2"])


def test_sphere():
    q = {r["file"]: r for r in data("sphere")}
    assert q["round.txt"]["folded"] == 0
    for k in ("t_0_1", "t_0_2", "t_0.1_1", "t_0.1_2"):
        assert 0 < q[k]["folded"] < 0.02 * q[k]["families"]


def test_molecule():
    for f in ("molecule_20_2.0", "molecule_24_2.6"):
        r = np.array(data(f)["rows"])
        i, j = r[:, 1].argmin(), r[:, 2].argmin()
        assert abs(r[i, 0] - 2) < 0.1 and abs(r[i, 1] + 0.1026) < 0.006
        assert abs(r[j, 0] - 1.4) < 0.05 and -0.1745 < r[j, 2] < -0.15


def test_rings_shrink():
    e = [r["energy"] for r in data("twist")["rows"]]
    assert e == sorted(e) and e[0] > 0
