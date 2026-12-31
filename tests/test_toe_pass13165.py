import json, os, sys
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(R, "analysis"))
D = lambda n: json.load(open(os.path.join(R, "data", f"toe_pass13165_{n}.json")))


def test_other_track_number_reproduced():
    import toe_pass13165_localclock as m
    assert abs(m.bare(8.0, 1.0) - 0.026288) < 1e-6          # Life L1666


def test_good_watch_removes_the_tie():
    r = D("localclock")["resolve"]; v = [x["measured"] for x in r]
    assert all(a > b for a, b in zip(v, v[1:])) and v[0] > .2 and v[-1] < 2e-4
    assert abs(D("localclock")["horizon"]["ratio"] - 1) < 1e-3


def test_exact_clock_theorem_small():
    """any function of total energy, ideal cyclic clock using all levels of a cyclic energy: product state"""
    rng = np.random.default_rng(0); d = 16; f = rng.normal(size=d); e = np.array([0, 1, 1, 2])
    amp = np.exp(-1j * f[(e[:, None] + np.arange(d)[None]) % d]) / d ** .5
    v = np.fft.ifft(amp, axis=1)
    assert np.allclose(v[0] * v[3], v[1] * v[2])


def test_gates():
    g = D("gates"); assert g["short_system"] == "A2+A2+A2" and g["short_blocks"] == [9, 9, 9]
    assert sum(t["count"] for t in g["table"]) == 1023
    assert [t["count"] for t in g["table"] if t["system"] == "A2+A2+A2"] == [5]
    assert sum(g["cubic_by_block"].values()) == 45 and abs(g["leak_per_return"][0][1] - 1 / 9) < 1e-12
    assert sorted(c["short"] for c in g["choices"].values()) == ["A2+A2+A2", "A2+A2+A2", "A5"]


def test_noise():
    n = D("noise"); assert sum(r["histories"] for r in n["rows"]) == 112000
    assert min(r["best_chi2"] for r in n["rows"]) > 100 > 20 > n["constant"]["chi2"]


def test_star_counts_match_other_track():
    import toe_pass13165_star as s
    for r in (3, 5):
        n, E, b, snap = s.grow(r); assert snap[-1][2] == 4 * 3 ** r and n == 4 + 2 * (3 ** r - 1)
    assert D("star")["balls"][3][1:6] == [19, 94, 362, 1474, 6956]


def test_light():
    for r in D("light"):
        w = r["waves"][0]
        if r["beta"] > 1.011: assert abs(w["step2"][0] - w["massless"]) < 2 * w["step2"][1]
        else: assert w["step1"][0] - w["massless"] > 8 * w["step1"][1]
