"""Pass 13148: quick checks."""

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13148_{n}.json"))


def test_two_waves_live(monkeypatch):
    import toe_pass13148_soft as S
    import toe_pass13148_waves as W

    monkeypatch.setattr(W, "reduce", S.clean)
    k = 0.15 * np.array([2, -1, 0.7]) / np.linalg.norm([2, -1, 0.7])
    (w2, V, tv), n, K = W.spectrum("A15", k)
    assert (n, K, len(w2)) == (54, 8, 22)
    assert np.allclose(np.sqrt(w2[:2].real) / 0.15, 1, atol=3e-4)
    assert w2.real.min() > 0 and w2[2].real > 10


def test_false_wave_needs_repair():
    q = [r for r in data("soft") if r["floor"] == "A15"]
    assert all(len(r["growing_before"]) == 1 and r["growing_after"] == 0 for r in q)


def test_entanglement_conditions():
    for w in ("1.0", "0.5"):
        r = data(f"entangle_8_{w}")["rows"]
        a = [x["per_area"] for x in r]
        assert max(a) / min(a) < 1.06
        assert all(abs(x["first_law"] / x["dS"] - 1) < 2e-3 for x in r)
        assert all(0.92 < x["local"] / x["dS"] < 1.0 for x in r[-3:])


def test_ruler():
    q = data("ruler")
    assert q["tidy_1.0"]["far"]["spread"] < 0.02 and q["tidy_0.5"]["far"]["spread"] < 0.02
    assert q["untidy_1.0"]["all"]["spread"] < 0.06


def test_dents():
    q = data("dent")
    assert [x[1] for x in q["levels"][:4]] == [10, 24, 18, 24] and min(x[0] for x in q["levels"]) > 0
    p = data("pitch")["limit"]
    assert abs(p["10"]["limit"] - 8) < 0.2 and abs(p["24"]["limit"] - 15) < 0.5
    assert all(r["growing"] > 0 for r in data("growing"))


def test_mix_has_no_single_answer():
    q = data("mix")
    B = {(r["kind"], r["par"], r["way"]): r["B"] for r in q}
    for k in {(a, b) for a, b, _ in B}:
        assert not (B[*k, "conformal"] < -1e-3 and B[*k, "shear"] > 0)


def test_ring_has_no_middle_size():
    q = data("ring_4")
    assert {b["best_ring"] for b in q["best"]} == {0, max(r["ring"] for r in q["rows"])}
