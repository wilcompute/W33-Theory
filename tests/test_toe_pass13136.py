"""Pass 13136: quick checks."""

import glob
import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13136_{n}.json"))


def test_double_step():
    R = sorted((json.load(open(p)) for p in glob.glob(str(ROOT / "data/toe_pass13136_wave_*.json"))), key=lambda r: r["M"])
    for k in ("copied", "exact"):
        e = [r[k]["slope"] - 1 for r in R]
        assert [r["M"] for r in R] == [1200, 2500, 5000] and e[0] > e[1] > e[2] > 0 and e[2] < 0.02


def test_double_step_smooth():
    # smooth space, mass 0: F = sigma/8, dF = 1/8; 2 int F'F'(s-s1-s2) over the diamond = sigma^2/64 = G*F
    r = np.random.default_rng(1)
    u, v = r.random((2, 400000))  # light coordinates of z in units of the diamond, sigma = 1
    left = 2 * np.mean((1 - u * v - (1 - u) * (1 - v)) / 64) / 2  # area = sigma/2
    right = np.mean(0.5 * (1 - u) * (1 - v) / 8) / 2
    assert abs(left / right - 1) < 0.01


def test_turn4():
    from toe_pass13136_turn4 import angles, from_gram, point_set

    p = point_set(1.1)
    g = p @ np.diag([1, -1, -1, -1]) @ p.T
    assert np.allclose(angles(from_gram(g)), angles(p), atol=1e-6)


def test_flat():
    assert set(data("alloy")["families_per_pair"]) == {"5", "6"} and set(data("alloy")["sixes_per_text"]) == {"0", "2"}
    assert all(r["texts"] == 120 or r["balls"][3] > 230 for r in data("flat"))


def test_two_parents():
    q = data("parents")
    lead = lambda a: {int(np.argmax(r["share"])) + 1 for r in q if r["care"] == a}
    assert lead(0.05) == lead(0.1) == lead(0.2) == {2} and lead(0.5) == {1} and 2 not in lead(0.0)


def test_liars():
    from toe_pass13136_liars import run

    a, b = run(1, 0.8, 1500, 3), run(2, 0.8, 1500, 3)
    assert a[-5:].mean() < 0.1 and b[-5:].mean() > 0.9
