"""Pass 13139: quick checks."""

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13139_{n}.json"))


def test_round():
    from toe_pass13139_round import band, bonds

    B = bonds()
    assert np.bincount([b[0] for b in B]).tolist() == [12, 12] + [14] * 6
    f = lambda k: np.ptp([np.sqrt(band(k * np.array(v) / np.linalg.norm(v), B)) / k for v in ((1, 0, 0), (1, 1, 0), (1, 1, 1))])
    assert 3.5 < f(0.4) / f(0.2) < 4.5


def test_atom():
    q = [r for r in data("atom") if r["a0"] > 1]
    e = np.array([np.abs(np.subtract(r["s"], r["s_smooth"])) for r in q])
    assert (np.diff(e, axis=0) < 0).all() and e[-1, 0] < 0.06 and e[-1, 1] < 0.012
    assert all(abs(r["tick_law"] - 1) < 1e-3 and abs(r["p"][0] - r["p_smooth"][0]) < 0.005 for r in q)


def test_shine():
    f = lambda d, k: np.mean([r[k] for r in data("shine") if r["depth"] == d])
    assert f(0.03, "pairs") < 0.03 and 0.9 < f(4.0, "pairs") < 1.12 and f(0.03, "received") > 0.99


def test_invented_space():
    from toe_pass13139_invent import grow

    a = [(w["K"], y) for n in ("invent", "invent2") for w in data(n) for y in w["found"] if y["goes_on"][1] == "flat?"]
    three = [y for k, y in a if k == 3]
    assert len(three) == 30 and all(y["rules"] == 12 for y in three)
    x = three[0]
    rule = {(tuple(p), b): c for p, b, c in x["table"]}
    n, how, used, W = grow(rule, {(p, b): c for p, b, c in x["pairs"]}, 3, 900, np.random.default_rng(1), x["start"])
    assert how == "flat?" and len(rule) == 12
    assert sorted({len(W[1][v]) for v in range(20)}) == [12, 14, 15]
    assert data("real")["same"] == data("real")["of"] == 11
