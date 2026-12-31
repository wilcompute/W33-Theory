"""Pass 13157: canonical quiet births, quiet heirs, neighbours, strong gravity, small worlds, slope of the sky."""
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
D = lambda f: json.load(open(os.path.join(ROOT, "data", "toe_pass13157_" + f + ".json")))


def test_birth_step_is_canonical_for_any_numbers():
    rng = np.random.default_rng(1)
    k, f = 6, 2
    J = lambda n: np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
    l, s = rng.normal(size=(f, k)), rng.normal(size=(f, f)) + 3 * np.eye(f)
    aa, bb, ab = rng.normal(size=(f, f)), rng.normal(size=(k, k)), rng.normal(size=(f, k))
    aa, bb = aa + aa.T, bb + bb.T
    z = np.eye(2 * (k + f))  # b, y, beta, pi
    b, y, be, pi = z[:k], z[k : k + f], z[k + f : 2 * k + f], z[2 * k + f :]
    a = l @ b + s @ y
    p = np.linalg.solve(s.T, pi)
    new = np.concatenate([b, a, be - l.T @ p + ab.T @ a + bb @ b, p + aa @ a + ab @ b])
    assert np.abs(new @ J(k + f) @ new.T - J(k + f)).max() < 1e-10


def test_quiet_births_in_three_worlds():
    for s in (1, 3, 4):
        q = D(f"calm_{s}_0.01_32_6_calm")
        p = np.array(q["rows"][-1]["power"])
        assert q["births"] == 6 and q["inherited"] >= 1 and abs(p[:10].mean() - 1.09) < 0.01 and abs(np.median(p) - 1.172) < 0.01 and p.max() < 1.6
        assert max(abs(z - 1) for z in q["nu_memories"]) < 1e-8
    p = np.array(D("calm_2_0.005_64_6_calm")["rows"][-1]["power"])
    assert (p > 2).sum() == 2 and np.median(p) < 1.2


def test_witnesses_and_quiet_heirs():
    for s in (1, 3, 4):
        q = D(f"calm_{s}_0.01_24_6_calm_spy")
        assert abs(q["at_end"] - q["at_start"]) < 1e-7 and min(q["left"]) > 1 - 1e-9
        assert max(q["nu_memories"]) < 1.03 and max(max(z) for z in q["nu_newborns"] if isinstance(z, list)) < 1.12


def test_only_neighbours_count():
    a, b = D("near_120_140")["rows"], D("near_120_1")["rows"]
    assert a[0]["same_outside"] < 0.12
    for x in a:
        y = [z for z in b if z["R"] == x["R"]]
        assert not y or abs(x["total"] / y[0]["total"] - 1) < 0.01
    for n in ("120_140", "240_1", "240_2"):
        t = [z["total"] for z in D("near_" + n)["rows"] if np.isfinite(z["total"])]
        assert all(p > 2 * q for p, q in zip(t, t[1:])) and t[-1] < 0.003


def test_star():
    q = D("strong")
    for r in q["rows"]:
        if r["rule"] == "match":
            assert abs(r["surface_clock"] / r["surface_clock_einstein"] - 1) < 0.01
        if r["rule"] == "hold" and r["strength"] >= 0.1:
            assert r["surface_clock"] < 0.25
    assert all(0.7 < z[2] < 0.85 for z in q["law"])


def test_small_worlds():
    for f in ("5_1_8_any_0.1_0.01", "5_2_8_any_0.1_0.01", "5_1_8_any_0.2_0.01", "5_2_8_any_0.2_0.01"):
        q = D("small_" + f)
        assert q["rows"][-1]["texts"] >= 12 and q["rows"][-1]["middle"] < 1.2 and q["ended"] - q["inherited"] <= 1
    for s in (1, 2, 3):
        assert D(f"small_30_{s}_12_0.1_0.02")["rows"][-1]["texts"] >= 34


def test_sky():
    q = D("sky")
    assert all(r["least_in_range"] > r["limit"] for r in q["rows"] if "alone" in r["data"])
    assert q["births"][0]["power_of_pitch"] > 1
