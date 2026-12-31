"""Pass 13159: light weighs a grain, silent births, endings at the place of the pair, entanglement and the size of G"""
import glob
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
D = lambda n: json.load(open(os.path.join(ROOT, "data", f"toe_pass13159{n}.json")))


def test_light_reads_the_table():
    q = D("_probe")
    for r in q["one_walker"]:
        assert abs(r["phase"] - r["table"]) < 0.002 * (1 + 40 * r["h"]) and r["left"] > 0.999
        if r["h"] == 0.01 and r["speed"] > 0.1:
            assert abs(r["phase"] / r["table"] - 1) < 0.005
    for r in q["two_walkers"]:
        assert abs(r["turn_by_clock"] - r["mass"]) < 1e-9 and abs(r["turn_by_length"]) < 2e-7 and r["missing"] > 0.05


def test_kickback_again_from_scratch():
    """small chain, exact exponentials, other numbers than in the script"""
    import toe_pass13159_probe as P
    from scipy.sparse.linalg import expm_multiply

    N, a, m, h = 600, 0.1, 0.8, 0.01
    one = np.ones(N)
    y, E, q = P.packet(N, a, m, 0.7, 30, 4.0)
    A = expm_multiply(-3j * P.dirac(N, a, m, one, one).tocsr(), y)
    B = expm_multiply(-3j * P.dirac(N, a, m, one * (1 + h / 2), one).tocsr(), y)
    assert abs(np.angle(np.vdot(A, B)) / (-E * h / 2 * 3) - 1) < 0.01


def test_local_worlds():
    p = {s: np.array(D(f"_world_{s}_1.4_0.01_32_6")["rows"][-1]["power"]) for s in (1, 3)}
    assert p[1].max() < 3.6 and p[1][:10].mean() < 1.25 and p[3].max() < 2.2 and p[3][:10].mean() < 1.32


def test_births_are_silent():
    """the squeeze as a formula: quiet state to quiet state, random old and new lists; symplectic spectrum of a loud state unchanged"""
    rng = np.random.default_rng(5)
    k = 6
    A0, A1 = [(lambda m: m @ m.T + np.eye(k))(rng.normal(size=(k, k))) for _ in range(2)]
    C = np.linalg.inv(A0) / 2
    h = np.linalg.cholesky(A1)
    z, U = np.linalg.eigh(2 * h.T @ C @ h)
    S = np.linalg.solve(h.T, (U * z**-0.5) @ U.T @ h.T)
    assert abs(S @ C @ S.T - np.linalg.inv(A1) / 2).max() < 1e-9
    m = rng.normal(size=(2 * k, 2 * k))
    loud = lambda G, A: np.sort(np.linalg.eigvals(G @ np.block([[A, np.zeros((k, k))], [np.zeros((k, k)), np.linalg.inv(A)]])).real)
    G = m @ m.T
    M = np.block([[S, np.zeros((k, k))], [np.zeros((k, k)), np.linalg.inv(S).T]])
    assert np.allclose(loud(G, A0), loud(M @ G @ M.T, A1), rtol=1e-7)


def test_size():
    q = D("_size")
    assert 0.022 < q["s"] < 0.025 and q["table"][0]["tremble"] > 1 > q["table"][-1]["tremble"]


def test_small_worlds():
    for s, n in ((1, 31), (2, 21), (3, 20), (4, 20)):
        r = D(f"_small_5_{s}_0.1_slow")["rows"]
        q = [x for x in r if x["loudest"] < 1.5 and x["mean_all"] < 1.1]
        assert max(x["texts"] for x in q) == n and max(x["middle"] for x in q) < 1.1
