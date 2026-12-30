"""Pass 13144: quick checks."""

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13144_{n}.json"))


def test_single_electron():
    from toe_pass13144_twin import bloch

    e = np.sort(abs(np.linalg.eigvalsh(bloch(np.array([1e-3, 2e-3, -1e-3]), 0)[0])))
    assert np.allclose(e[:4], np.sqrt(6) * 1e-3, rtol=1e-4) and e[4] > 1
    h = data("twin_hollow")
    x = h["levels_times_radius"]
    assert abs(x[0] - x[1]) < 1e-6 and x[2] - x[1] > 1 and abs(x[2] - x[5]) < 1e-3 and x[6] - x[5] > 0.2 and h["frame_change"] < 1e-8


def test_frames_are_free():
    from toe_pass13144_twin import torus_H

    f = lambda X: 0.5 + 0 * X[:, 0]
    a, b = (np.linalg.eigvalsh(torus_H(2, f, r)[0].toarray()) for r in (None, np.random.default_rng(4)))
    assert abs(a - b).max() < 1e-10


def test_round_levels():
    x = np.array(data("twin_round_seed")["-1"])
    assert np.allclose(x[:8], 1.5, rtol=0.02) and np.allclose(x[8:], 2.5, rtol=0.02)


def test_grown_world_fails():
    x = data("twin_round_grown")
    assert max(min(v) for v in x.values()) < 0.4


def test_seeds():
    q = {x["file"]: x for x in data("shape")}
    big = [x["spread1"] for a, x in q.items() if a.startswith("ramp") and x["n"] > 5880]
    small = [x["spread1"] for x in q.values() if x["n"] < 1000]
    assert max(big) < 0.12 and min(small) > 0.5 and max(x["n"] for x in q.values()) == 13997
    p = [x["per_new_text"] for x in data("seed") if x["file"].startswith("ramp") and x["end"] > 6500]
    assert max(p) / min(p) < 1.2


def test_clump_and_copies():
    c = [x[1] for x in data("clump_A15")["least"]]
    assert c == [0, 4, 6, 7, 8, 8, 10, 11, 12, 12]
    assert all(abs(p - 2) < 0.02 for x in data("copies").values() for p in x["power"])
