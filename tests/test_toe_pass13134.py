"""Pass 13134: quick checks."""

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13134_{n}.json"))


def test_order_waves_do_not_see_the_floor():
    for s in (1, 2):
        r = data(f"frame_16000_{s}")
        for a, b in zip(r["copied"], r["exact"]):
            assert np.abs(np.array(a["wave"]) - b["wave"]).max() < 0.006


def test_loop_does_not_fade():
    r = [x["difference_per_g2"] for x in data("loop") if x["cut"] == "gauss"]
    assert abs(r[1] / r[2] - 1) < 1e-3 and abs(r[2] - 1 / (6 * np.pi**2)) < 1e-5


def test_diary():
    from toe_pass13134_diary import close, floor, sweep

    S, E, site, codes, te, T, P, d, c = floor("line", 600, 200, 1)
    out = []
    for m in (100, 16):
        F, step = sweep(codes, E[:, 0], E[:, 1], site, 200, S, m)
        R = np.zeros((200, 200), bool)
        b, q = np.nonzero(F >= 0)
        R[F[b, q], b] = True
        np.fill_diagonal(R, False)
        out.append(close(R, np.argsort(step)))
    assert not (out[1] & ~out[0]).any() and out[1].sum() > 0.85 * out[0].sum()


def test_family():
    from toe_pass13134_family import grow

    A, rim, closed = grow(lambda r: 5, 100, 0)
    assert closed and len(A) == 12 and all(len(a) == 5 for a in A)
    A, rim, closed = grow(lambda r: 6, 800, 0, True)
    assert not closed and max(len(a) for a in A) == 6


def test_choice_of_partner():
    q = data("sex2")
    m = lambda f: [np.mean(r["mixers"][-10:]) for r in q if r["fair"] == f and r["name"] in ("G40 k0.3 P5", "G200 k0.3 P40")]
    assert min(m(2)) > 0.95 and max(m(1)) < 0.1
    assert all(1.9 < r["map"]["dim"] < 2.3 for r in q if r["fair"] == 2)
    assert max(np.mean(r["mixers"][-10:]) for r in data("sex3") if r["fair"] == 3) < 0.02


def test_exceptions():
    q = data("except")
    k = lambda f: [r["known"] for r in q if (r["P"], r["u"], r["focus"]) == (16, 1e-4, f)]
    assert max(k(0)) < 0.2 and min(k(1) + k(2)) > 0.95
