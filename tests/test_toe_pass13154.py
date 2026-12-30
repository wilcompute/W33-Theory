"""Pass 13154: free spiral, ending partnerships, a count without exceptions, shared light, ripples of density."""
import glob
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
D = lambda f: json.load(open(os.path.join(ROOT, "data", "toe_pass13154_" + f + ".json")))


def test_bodies_spiral_inward():
    for f in glob.glob(os.path.join(ROOT, "data", "toe_pass13154_spiral_*.json")):
        q = json.load(open(f))
        assert q["texts_end"][2] > 1.8 and q["smooth_end"][2] > 1.8  # bound twice as deeply as at the start
        assert 0.8 < q["loss_ratio"] < 1.25
    m = D("times")["mean"]
    assert 0.65 < m[0] < 0.85 and 0.75 < m[1] < 1.0


def test_energy_is_conserved_small_model():
    from toe_pass13154_spiral import dance
    import toe_pass13154_spiral as S

    S.N1, S.N2 = np.eye(3)[:2]
    k = np.linspace(0.5, 3, 40)
    F = np.random.default_rng(0).normal(size=(40, 6)) * 0.01
    r = dance(lambda x: -k * k * x, F, 1.0, 0.01, 60, np.array([1.2, 0, 0]), np.array([0, 0.42, 0]), 1.3, 0.21, 9)
    late = r[:, 0] > 9
    assert np.ptp(r[late, 3]) < 0.03 * abs(r[0, 2])


def test_count_without_exceptions():
    rows = [r for f in glob.glob(os.path.join(ROOT, "data", "toe_pass13154_count_*.json")) for r in json.load(open(f))]
    assert len(rows) >= 45
    assert all(r[2] + r[3] == 2 for r in rows)
    assert sorted(r[0] for r in rows if r[2] == 0 and r[3] == 2)[:3] == [2, 13, 26]


def test_partnerships_end():
    for f in ("2_0.02_12_6_16.0", "3_0.02_12_6_4.0", "2_0.05_8_6_1.0"):
        q = D("ending_" + f)
        assert q["unfinished"] == 0 and q["ended"] >= 2
        for r in q["rows"]:
            assert r[5] == r[6] == 250 + r[7] - r[8] and r[9] > 0.99 and r[10] < 1e-8


def test_shared_light():
    for s in (1, 2):
        q = D(f"shared_120_{s}_0.05_0_shared")
        assert q["polarised"] < 1e-14 and q["end"] < 0.02 * q["start"]


def test_density_ripples():
    q = D("density")
    for k in ("steady_0.05", "steady_0.02", "late_0.05", "late_0.02"):
        assert all(abs(r[2] - 1) < 0.07 for r in q[k]["rows"])
    assert abs(q["late_0.05"]["slope"][0] + 0.0364) < 0.002
    assert abs(q["sky"]["gain"] / 9.52e8 - 1) < 0.01
