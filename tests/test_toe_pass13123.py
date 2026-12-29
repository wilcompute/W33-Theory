"""Pass 13123: time without a grid, falling walkers, eating bodies, traffic rule, copier from parts, armour, thrift, readers."""

import json
import sys
from math import erfc
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def load(name):
    return json.loads((ROOT / "data" / f"toe_pass13123_{name}.json").read_text())


def test_equal_proper_time_equal_chain():
    d = load("space")
    for kind, dim in (("gas", 2), ("random", 2), ("random", 3)):
        m = [np.mean([r["chain"] for r in d if (r["kind"], r["d"], r["v"]) == (kind, dim, v)]) for v in (0.0, 0.3, 0.6, 0.8)]
        assert max(m) / min(m) < 1.08
    assert all(r["chains"]["diagonal"] == 0 for r in d if r["kind"] == "grid" and r["v"] == 0.8)


def test_fall_independent_of_mass():
    from toe_pass13123_fall import smooth

    f = [smooth((m, 4e-4)) for m in (0.1, 0.2)]
    assert all(abs(r["fall"] / r["predicted"] - 1) < 0.02 for r in f)


def test_dip_matches_spreading_formula():
    f = load("fall")["field"][0]
    r, dip = np.array(f["r"]), np.array(f["dip"])
    k = 2 * np.pi * np.fft.fftfreq(121)
    e = 2 * 0.15 * (1 - np.cos(k))
    e = e[:, None, None] + e[None, :, None] + e[None, None, :]
    e[0, 0, 0] = 1
    g = (1 - (1 - e) ** 2400) / e
    g[0, 0, 0] = 2400
    exact = 0.1 * np.fft.ifftn(g).real[0, 0][r]  # grid solution
    assert np.abs(dip / exact - 1).max() < 0.003
    smooth = np.array(f["one_over_r"]) * np.array([erfc(x / np.sqrt(4 * 0.15 * 2400)) for x in r])
    assert np.abs(dip / smooth - 1)[7:].max() < 0.005  # smooth formula away from the body


def test_traffic_rule():
    t = load("traffic")
    assert t["gamma_rule"] == "2/(d - 1)" and t["dimensions_where_equal_to_GR"] == [3]


def test_copier_from_parts():
    from toe_pass13123_parts import L, act, kind, sample

    p = np.zeros(L, np.int64)
    p[[2, 5, 9]] = 7, 2, 4
    p[12] = 13
    q = np.zeros(L, np.int64)
    act(p, q)
    assert (p == q).all() and kind(p) == 2
    act(p, q)
    assert not q.any()  # a second copy undoes the first
    c = sample(400_000, 7)
    assert abs(c[2] / c.sum() - 0.0235) < 0.002
    d = [r for r in load("parts") if r["kind"] == "blank" and r["wipe"] == 0.1 and r["errors"] == 1e-3]
    assert len(d) == 4 and all(r["first_family"] for r in d)


def test_thrift_readers_armour():
    d = load("recycle")
    t = [r for r in d if r["kind"] == "tidy"]
    near = [r["tidy"] for r in t if not r["mixed"] and r["cost"] < 0.7]
    far = [r["tidy"] for r in t if r["mixed"]]
    assert len(near) == 18 and min(near) > 0.9 and len(far) == 24 and max(far) < 0.1
    ok = [sum(r["right"] > 0.5 for r in d if r["kind"] == "reader" and r["ordered"] == o) for o in (True, False)]
    assert ok == [12, 0]
    a = load("armour")
    fixed = [r["last_loss_alive"] for r in a if r["kind"] == "ramp fixed"]
    assert min(r["last_loss_alive"] for r in a if r["kind"] == "ramp evolving") > 5 * fixed[0]
