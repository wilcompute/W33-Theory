"""Pass 13155: cured fall, shared light with matter, deaf births, information lost at endings, entanglement of a cut pair."""
import glob
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
D = lambda f: json.load(open(os.path.join(ROOT, "data", "toe_pass13155_" + f + ".json")))


def test_fall_at_the_right_speed():
    q = [json.load(open(f)) for f in glob.glob(os.path.join(ROOT, "data", "toe_pass13155_near_*_0.9.json"))]
    assert len(q) == 10
    r = np.array([[a["texts"]["time"], a["texts_clean"]["time"]] for a in q]) / np.array([[a["smooth"]["time"]] for a in q])
    assert r[:, 0].mean() < 0.86 and abs(r[:, 1].mean() - 1) < 0.04
    assert abs(np.mean([a["softness"][0] / a["softness"][1] for a in q]) - 1) < 0.03
    assert max(a["softness_error"] for a in q) < 0.01


def test_least_squares_bend_is_einstein_smooth():
    # for one wave vector: conserved table with fixed trace and least squares = (1 - kk) trace / 2
    k = np.array([0.3, -1.1, 0.7])
    k /= np.linalg.norm(k)
    S = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
    B = [(lambda e: (e + e.T) / (2 if i == j else 2**0.5))(np.outer(np.eye(3)[i], np.eye(3)[j])) for i, j in S]
    A = np.array([np.r_[b @ k, np.trace(b)] for b in B]).T
    G = sum(c * b for c, b in zip(np.linalg.lstsq(A, np.array([0, 0, 0, 1.0]), rcond=None)[0], B))
    assert np.allclose(G, (np.eye(3) - np.outer(k, k)) / 2)


def test_shared_light_with_matter():
    for f in ("matter_150_1", "matter_300_2", "matter_300_3"):
        for r in D(f)["rows"]:
            assert r["smooth"]["gap_match"] > 0.95 and r["smooth"]["random_match"] < 0.75
    assert D("matter_150_1")["rows"][0]["blind"][-1][2] > 0.998


def test_deaf_births():
    p = lambda f: np.mean(D("whole_tidy_" + f)["rows"][-1]["power"][:10])
    assert p("1_0.04_11_6_deaf10") < 1.3 < 1.7 < p("1_0.04_11_6_own")
    assert p("2_0.02_14_0_own_5.7") < p("2_0.02_14_6_deaf10") < p("2_0.02_14_6_own")


def test_long_waves_exact():
    from toe_pass13155_whole import longest

    rng = np.random.default_rng(0)
    Y = rng.normal(size=(40, 4))
    Y /= np.linalg.norm(Y, axis=1)[:, None]
    E = [(i, j) for i in range(40) for j in range(i)]
    assert np.linalg.matrix_rank(longest(Y, E)) == 10


def test_beginnings_free_endings_cost():
    for s in (1, 3, 5):
        q = D(f"lost_{s}_12")
        assert q["begin_worst"] < 1e-8 and min(q["lost_all"]) > 0
        assert min(q["left"][:8]) > 0.997 and min(q["left"][8:]) > 0.93


def test_entanglement_of_cut_pair_rises_slowly():
    v = [D("count_sky")["per_cut_pair"][k][0] for k in ("60", "100", "160", "240", "330")]
    d = np.diff(v)
    assert (d > 0).all() and v[-1] < 0.04
