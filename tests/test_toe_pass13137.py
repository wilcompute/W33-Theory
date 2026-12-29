"""Pass 13137: quick checks."""

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13137_{n}.json"))


def test_lots_hide_floor():
    q = data("lots")["chains"]
    f = {k: [r["floor_time"] for r in q if r["rule"] == k] for k in ("weak", "lots")}
    assert f["weak"] == sorted(f["weak"]) and f["weak"][-1] > 5 * f["weak"][0]
    assert max(f["lots"]) - min(f["lots"]) < 15
    from toe_pass13137_lots import chain

    r = np.random.default_rng(5)
    a, b = ([chain(n, m, 0.36, "lots", r)[0] for _ in range(60)] for n, m in ((64, 64), (8, 512)))
    assert abs(np.mean(a) - np.mean(b)) < 5 * np.hypot(np.std(a), np.std(b)) / np.sqrt(60)


def test_field():
    from toe_pass13137_charge import field

    for r in field(800, 3).values():
        assert r["rms_error"] < 0.02 and r["rms_from_free"] > 0.08


def test_ticks():
    for r in data("charge")["loops"]:
        assert r["worst_sum"] < 1e-10
    assert abs(r["own_moves"][0] - r["lienard_wiechert"]) < 0.002


def test_step4():
    e = np.array([r["ratio"] for r in data("step4")]) - 1
    assert (e[0] > e[1]).all() and (e[1] > e[2]).all() and e[2, 2] < 0.08
    assert data("step4")[-1]["no_arrow"][2] < 0.65


def test_letters():
    from toe_pass13137_letters import grow, table

    t = table((2, 2, 2))
    assert all(len(v) == 1 for v in t[0].values())
    x = grow(*t, 600, 0)
    assert x["off_rule"] == 0 and np.allclose(x["balls"][1:3], [13.75, 63.75], atol=1.1)


def test_sly_and_busy():
    f = lambda rule: np.mean([r["B"] for r in data("sly") if r["liar"] == "sly" and r["rule"] == rule])
    assert f("pooled") < 0.1 and f("topic") > 0.8
    q = [r for r in data("busy") if r["care"] in (0.03, 0.1)]
    assert q and all(np.argmax(r["share"]) == 1 and r["share"][1] > 0.9 for r in q)
