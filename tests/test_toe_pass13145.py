"""Pass 13145: quick checks."""

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13145_{n}.json"))


def test_sphere_levels():
    x = np.array(data("frames_seed")["balanced"]["times_radius"])
    assert np.allclose(x[:4], 1.5, atol=1e-3) and np.allclose(x[4:], 2.5, atol=5e-3)
    y = np.array(data("frames_shaken")["balanced"]["times_radius"])
    assert np.allclose(y[:4], 1.5, rtol=0.02) and np.allclose(y[4:], 2.5, rtol=0.02)


def test_untidy_world():
    x = np.array(data("frames_grown3")["balanced"]["times_radius"])
    assert np.allclose(x[:4], 1.5, rtol=0.05) and np.allclose(x[4:], 2.5, rtol=0.06)
    assert data("frames_grown")["balanced"]["times_radius"][0] < 1.3


def test_flat_from_partners():
    """recomputed: maps, handedness and spin signs on the A15 torus"""
    from toe_pass13145_frames import world

    w = world("A15", 2)["info"]
    assert w["sign_choices"] == 3 and w["sign_clash"] == 0 and w["mirror_clash"] == 0


def test_curvature_sign():
    t = data("turn")
    assert abs(t["flat"]["curvature"]) < 5e-4 and abs(t["seed"]["curvature"]) > 0.02


def test_memory():
    q = {x["seed"]: x for x in data("memory")}
    for n in (2932, 5880):
        assert max(q[n]["own"]) < 0.7 * q[n]["closest_other"]
    assert min(q[840]["own"]) > q[840]["closest_other"]


def test_drop():
    for g, k, st in data("drop")["sizes"]:
        if 20 <= g <= 27:
            assert k == 5 and max(st) == 5


def test_faces():
    from toe_pass13145_left import H

    e = np.sort(abs(np.linalg.eigvalsh(H(np.zeros(3), 6, 0.8))))
    assert e[3] < 1e-3 and e[4] > 0.5
    f = data("left")
    assert all(abs(abs(r[2]) - 1) < 1e-3 and (r[1] < 1) == (r[2] > 0) for u in f["faces"] for r in u)
