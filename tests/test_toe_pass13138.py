"""Pass 13138: quick checks."""

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13138_{n}.json"))


def test_floor():
    q = data("floor4")["odometer"]
    a = [r for r in q if r["lots"]]
    assert all(abs(r["mean"] - 1) < 0.02 and 0.8 < r["var_over_mean"] < 1.25 for r in a)
    assert max(r["var_over_mean"] for r in q if not r["lots"]) > 5


def test_unbiased_and_series():
    from scipy.special import jv
    from toe_pass13138_electron4 import ev, series, table

    h, dh, q = series(5.0, 1)
    t = np.array([0.3, 0.6, 0.9])
    assert np.allclose(ev(h, t * t), -5 * jv(1, 5 * t) / (4 * np.pi * t) + 25 / (8 * np.pi))
    r = np.random.default_rng(0)
    c = 0.05
    for V in (4.0, 60.0):
        n = r.poisson(V, 400000)
        x = table(h, c, n.max())[n]
        assert abs(x.mean() - ev(h, c * np.sqrt(V))) < 5 * x.std() / np.sqrt(len(n)) + 1e-9


def test_two_steps():
    e = np.abs(np.array([r["two_steps"] for r in data("electron4")]) - 1)
    assert e[2].max() < 0.05 and (e[0] > e[2]).all()


def test_reaction():
    for r in data("reaction"):
        assert np.abs(r["sum_pairs"]).max() < 1e-5
    assert np.abs(r["sum_received"]).max() > 1e-3


def test_five_letters():
    from toe_pass13137_letters import grow
    from toe_pass13138_five import reduced

    d = data("five")
    assert d["ways"] == 4140 and len(d["good"]) == 1 and max(d["best"]) == 4 and len(d["rules"]) == 32
    tab = {(tuple(a), b): {c: 1} for a, b, c in d["rules"]}
    pair = {(a, b): {n: 1} for a, b, n in d["pairs"]}
    assert callable(reduced)
    a, b = next(iter(tab))
    x = grow(tab, pair, [*a, b], 5, 800, 0)
    assert x["off_rule"] == 0 and x["unclosable"] <= 6 and set(x["sixes_per_text"]) <= {"0", "2"}


def test_deeds():
    f = lambda rule, q: np.mean([r["end"] for r in data("unseen") if (r["rule"], r["liars"], r["danger"], r["period"]) == (rule, q, 0.01, 500)])
    assert f("deeds", 0.6) > 0.95 and f("words", 0.1) < 0.2 and 0.7 < f("none", 0.0) < 0.9
